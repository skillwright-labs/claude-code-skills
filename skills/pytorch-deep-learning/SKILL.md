---
name: pytorch-deep-learning
description: Write, train, debug and speed up PyTorch models, covering tensors and devices (CPU, CUDA, Apple MPS), Dataset and DataLoader, nn.Module design, the training loop (zero_grad, backward, step, train vs. eval mode, torch.no_grad/inference_mode), loss functions and their expected inputs, optimizers and learning-rate schedulers, mixed precision with torch.autocast and GradScaler, torch.compile, checkpointing and resuming, reproducibility (seeds, determinism), fine-tuning pretrained models (torchvision, Hugging Face), metrics and validation, overfitting fixes, distributed training basics (DDP), profiling, and common errors (shape mismatches, device mismatches, CUDA out of memory, NaN loss). Use when someone is building or training a neural network in PyTorch, debugging a training loop or error, fine-tuning a model, or making training faster or more memory-efficient.
---

# PyTorch Deep Learning

## 1. Context

PyTorch version (`torch.__version__`), hardware (GPU model and VRAM, CUDA version, Apple Silicon), task (classification, regression, segmentation, NLP, time series), data size and format, model architecture or pretrained base, current results (train/val curves), and the full error traceback with tensor shapes.

## 2. Devices and tensors

```python
import torch
device = (
    "cuda" if torch.cuda.is_available()
    else "mps" if torch.backends.mps.is_available()
    else "cpu"
)
x = torch.randn(32, 3, 224, 224, device=device)
```
Model and every input tensor must be on the same device (`model.to(device)`, `batch.to(device)`). Check shapes with `.shape` and dtypes with `.dtype` constantly while debugging.

## 3. Data

```python
from torch.utils.data import Dataset, DataLoader

class CsvDataset(Dataset):
    def __init__(self, features, labels):
        self.x = torch.tensor(features, dtype=torch.float32)
        self.y = torch.tensor(labels, dtype=torch.long)
    def __len__(self):
        return len(self.y)
    def __getitem__(self, i):
        return self.x[i], self.y[i]

train_ds = CsvDataset(X_train, y_train)
val_ds = CsvDataset(X_val, y_val)
train_loader = DataLoader(train_ds, batch_size=64, shuffle=True, num_workers=4, pin_memory=True)
val_loader = DataLoader(val_ds, batch_size=128, shuffle=False, num_workers=4)
```
Split train/validation/test before any preprocessing that learns from data (normalization stats from train only). On Windows/macOS with `num_workers>0`, guard the entry point with `if __name__ == "__main__":`.

## 4. Model

```python
import torch.nn as nn

class MLP(nn.Module):
    def __init__(self, in_dim, hidden, n_classes, p=0.2):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(in_dim, hidden), nn.ReLU(), nn.Dropout(p),
            nn.Linear(hidden, n_classes),            # raw logits: no softmax here
        )
    def forward(self, x):
        return self.net(x)
```

## 5. Training loop

```python
model = MLP(in_dim, 256, n_classes).to(device)
loss_fn = nn.CrossEntropyLoss()
optimizer = torch.optim.AdamW(model.parameters(), lr=3e-4, weight_decay=0.01)
scheduler = torch.optim.lr_scheduler.OneCycleLR(optimizer, max_lr=3e-3,
                                                total_steps=epochs * len(train_loader))
use_amp = device == "cuda"
scaler = torch.amp.GradScaler("cuda", enabled=use_amp)

for epoch in range(epochs):
    model.train()
    for xb, yb in train_loader:
        xb, yb = xb.to(device, non_blocking=True), yb.to(device, non_blocking=True)
        optimizer.zero_grad(set_to_none=True)
        with torch.autocast(device_type=device, dtype=torch.float16, enabled=use_amp):
            loss = loss_fn(model(xb), yb)
        scaler.scale(loss).backward()
        scaler.unscale_(optimizer)
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        scaler.step(optimizer)
        scaler.update()
        scheduler.step()

    model.eval()
    correct = total = 0
    with torch.inference_mode():
        for xb, yb in val_loader:
            xb, yb = xb.to(device), yb.to(device)
            preds = model(xb).argmax(dim=1)
            correct += (preds == yb).sum().item()
            total += yb.numel()
    print(f"epoch {epoch}: val acc {correct / total:.3f}")
```
On GPUs that support it, `torch.bfloat16` autocast needs no GradScaler. `model.eval()` matters (dropout, batch norm); `inference_mode`/`no_grad` saves memory during validation.

## 6. Loss function inputs (frequent bugs)

- `CrossEntropyLoss`: raw logits of shape (N, C) and class indices (N,) as `long` (or class probabilities of shape (N, C)); don't apply softmax first.
- `BCEWithLogitsLoss`: raw logits and float targets of the same shape (binary/multi-label); use `pos_weight` for imbalance.
- `MSELoss`: same shapes; watch for (N, 1) vs. (N,) silently broadcasting.

## 7. Fine-tuning pretrained models

```python
import torchvision
weights = torchvision.models.ResNet50_Weights.DEFAULT
model = torchvision.models.resnet50(weights=weights)
model.requires_grad_(False)                # freeze the backbone first
model.fc = nn.Linear(model.fc.in_features, n_classes)   # new head is trainable
optimizer = torch.optim.AdamW((p for p in model.parameters() if p.requires_grad), lr=1e-3)
preprocess = weights.transforms()          # use the matching preprocessing
```
Train the head first, then unfreeze with a lower learning rate. For text/vision transformers, Hugging Face `transformers` (`AutoModelFor...`) with its Trainer or a custom loop; check model licenses.

## 8. Checkpoints and reproducibility

```python
torch.save({"model": model.state_dict(), "optimizer": optimizer.state_dict(),
            "scheduler": scheduler.state_dict(), "epoch": epoch}, "ckpt.pt")
ckpt = torch.load("ckpt.pt", map_location=device)   # weights_only=True is the default in recent versions
model.load_state_dict(ckpt["model"])
optimizer.load_state_dict(ckpt["optimizer"])
scheduler.load_state_dict(ckpt["scheduler"])
start_epoch = ckpt["epoch"] + 1          # then: for epoch in range(start_epoch, epochs)
```
Save the best model by validation metric. Seeds: `torch.manual_seed`, `random.seed`, `numpy.random.seed`; full determinism needs `torch.use_deterministic_algorithms(True)` and can be slower. Only load checkpoints from trusted sources (pickle-based files can execute code; prefer `weights_only=True` or safetensors).

## 9. Speed and memory

`torch.compile(model)` (PyTorch 2.x) for speedups after it works eagerly; mixed precision; larger batches until memory limits; `pin_memory` and `num_workers`; channels_last for CNNs on GPU. **CUDA out of memory**: smaller batch, gradient accumulation, mixed precision, gradient checkpointing, free references (`del`, avoid storing tensors with grad in lists: use `.item()` or `.detach()`), and check `torch.cuda.memory_summary()`. Profile with `torch.profiler`. Multi-GPU: DistributedDataParallel via `torchrun`, not DataParallel.

## 10. Diagnosing training

- Can't overfit a single small batch → bug in model, loss or data.
- Train loss falls, val loss rises → overfitting: more data/augmentation, regularization (weight decay, dropout), early stopping, smaller model.
- Loss NaN/inf → learning rate too high, bad inputs (NaNs, unnormalized), log of zero, fp16 overflow (use bf16 or GradScaler), exploding gradients (clip).
- Loss flat → learning rate too low/high, forgot `optimizer.step()` or `zero_grad`, labels misaligned, frozen parameters.
- Always compare to a simple baseline and check a few predictions by eye.

## 11. Common errors

- `mat1 and mat2 shapes cannot be multiplied (64x512 and 256x10)`: the `Linear` input size doesn't match the flattened features: print shapes before the layer.
- `Expected all tensors to be on the same device`: move model and data to the same device.
- `expected scalar type Long but found Float`: targets for CrossEntropyLoss must be `long` class indices.
- `element 0 of tensors does not require grad`: computing loss from detached tensors or under no_grad.
- `Trying to backward through the graph a second time`: reusing a graph; recompute or detach hidden states (RNNs).

## Output

Complete runnable code (dataset, model, training and evaluation loops), correct loss/target setup, fine-tuning recipes, checkpointing, speed and memory optimizations, diagnosis of training curves, and fixes for tracebacks with shape reasoning.
