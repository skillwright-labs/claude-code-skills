---
name: llm-fine-tuning
description: Decide whether and how to fine-tune large language models, covering when fine-tuning beats prompting, RAG or few-shot examples (style, format, narrow tasks, latency and cost reduction) and when it doesn't (adding fresh knowledge), dataset creation (formats, chat templates, quality over quantity, synthetic data with review, train/validation/test splits, avoiding leakage), methods (full fine-tuning, LoRA and QLoRA, preference tuning with DPO, distillation from a larger model), tooling (Hugging Face TRL and PEFT, Unsloth, Axolotl, torchtune, hosted fine-tuning APIs from model providers and cloud platforms), hyperparameters (learning rate, epochs, LoRA rank, sequence length), compute and cost estimates, evaluation against a baseline, overfitting and catastrophic forgetting, merging and serving adapters, licenses and data privacy. Use when someone asks whether they should fine-tune, how to prepare training data, how to run LoRA/QLoRA, or why their fine-tuned model got worse.
---

# LLM Fine-Tuning

## 1. Should you fine-tune?

Try in this order: **better prompts** (clear instructions, examples), **few-shot examples**, **RAG** for knowledge (see rag-llm-apps), **tool use** for live data, then **fine-tuning**.

Fine-tuning is good for: consistent style/voice or output format, narrow classification/extraction tasks at scale, following a complex house format, distilling a large model's behavior into a smaller cheaper/faster one, domain jargon, and reducing prompt length.
It's poor for: teaching new or frequently changing facts (models learn facts unreliably via fine-tuning; use retrieval), fixing reasoning gaps of a too-small model, and tasks without a clear quality measure.

**Before starting**, build an evaluation set (see llm-evaluation) and measure the prompted baseline; fine-tuning must beat it.

## 2. Context

Task and examples, base model options (open-weight vs. a provider's hosted fine-tuning), data available and its license/privacy status, compute (GPU type/VRAM or budget for cloud), deployment target, and success metric.

## 3. Data

- **Format**: chat-style records `{"messages": [{"role": "system", ...}, {"role": "user", ...}, {"role": "assistant", ...}]}` (JSONL) matching how the model will be used; apply the base model's chat template correctly (tokenizer `apply_chat_template`).
- **Quality over quantity**: a few hundred to a few thousand high-quality, diverse examples often suffice for style/format tasks; noisy data teaches noise.
- Cover edge cases and refusals you want; balance classes; consistent formatting.
- **Synthetic data** from a stronger model is common: review samples, filter with checks, and confirm the generating model's terms allow training other models.
- Split train/validation/test with no near-duplicates across splits (leakage inflates scores).
- Remove personal data or secrets unless you have rights and safeguards; trained models can memorize and reproduce training text.

## 4. Methods

- **LoRA**: trains small adapter matrices; far less memory; adapters are small files and swappable.
- **QLoRA**: LoRA on a 4-bit quantized base model; fine-tune 7–8B models on a single consumer GPU (roughly 10–16 GB VRAM; under 10 GB with Unsloth-style optimizations) and larger ones on bigger GPUs.
- **Full fine-tuning**: all weights; most memory and risk of forgetting; rarely needed.
- **Preference tuning (DPO, ORPO, KTO)**: learn from chosen vs. rejected responses after supervised fine-tuning (SFT); good for tone and quality preferences.
- **Distillation**: train a small model on a larger model's outputs for a specific task.
- **Hosted fine-tuning**: several model providers and cloud platforms (e.g. Amazon Bedrock, Google Vertex AI, Azure) offer fine-tuning for certain models without managing GPUs; check which models and methods are supported.

## 5. Tooling (open models)

Hugging Face **TRL** (`SFTTrainer`, `DPOTrainer`) with **PEFT** (LoRA config), **Unsloth** (faster, lower memory single-GPU training), **Axolotl** (YAML configs, multi-GPU), **torchtune**, MLX-LM for Apple Silicon. Track runs with Weights & Biases or MLflow.

Minimal TRL sketch (check current API docs for exact arguments):
```python
from datasets import load_dataset
from peft import LoraConfig
from trl import SFTConfig, SFTTrainer

ds = load_dataset("json", data_files={"train": "train.jsonl", "validation": "val.jsonl"})
trainer = SFTTrainer(
    model="Qwen/Qwen2.5-7B-Instruct",
    train_dataset=ds["train"],
    eval_dataset=ds["validation"],
    peft_config=LoraConfig(r=16, lora_alpha=32, lora_dropout=0.05, target_modules="all-linear", task_type="CAUSAL_LM"),
    args=SFTConfig(output_dir="out", num_train_epochs=2, learning_rate=2e-4,
                   per_device_train_batch_size=4, gradient_accumulation_steps=4,
                   eval_strategy="epoch", logging_steps=10, bf16=True),
)
trainer.train()
trainer.save_model("out/adapter")
```

## 6. Hyperparameters (starting points)

LoRA learning rate around 1e-4 to 2e-4 (full fine-tuning much lower, ~1e-5); 1–3 epochs (more risks overfitting small datasets); LoRA rank 8–64 (alpha often 2× rank); sequence length covering your longest examples; effective batch size via gradient accumulation; train on completions only (mask prompt tokens) when appropriate. Watch validation loss: rising validation loss while training loss falls = overfitting.

## 7. Evaluation

Compare base+prompt vs. fine-tuned on the held-out test set with task metrics (exact match, F1, rubric-based LLM judging calibrated to humans), plus regression checks on general abilities and safety (fine-tuning can weaken safety behavior). Inspect failures manually. Check that outputs aren't memorized training examples.

## 8. Common failure modes

Worse than baseline (low-quality data, wrong chat template, learning rate too high), repetitive or truncated outputs (EOS token handling, template issues), catastrophic forgetting (too many epochs, too narrow data; mix in general data, lower LR, use LoRA), format drift (inconsistent training examples), and evaluation leakage.

## 9. Deployment

Serve adapters with vLLM (multi-LoRA support), merge adapters into the base for simpler serving, quantize for local use (GGUF via llama.cpp conversion; see local-llms), version models and datasets, and monitor real-world quality. Hosted fine-tunes are called by their model ID.

## 10. Licensing and compliance

Base model license terms (commercial use, attribution, acceptable-use policies), training data rights, terms of models used to generate synthetic data, and privacy laws for personal data.

## Output

A go/no-go recommendation versus prompting/RAG, an evaluation plan with baseline, dataset spec and examples, method and tool choice for their hardware/budget, a training config, expected costs, evaluation results interpretation, and deployment steps.
