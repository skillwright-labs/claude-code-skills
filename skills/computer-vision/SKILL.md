---
name: computer-vision
description: Build computer vision projects with Python covering image classification, object detection, segmentation, OCR, and video analysis, using OpenCV, PyTorch/torchvision, Ultralytics YOLO, Hugging Face and pretrained models. Covers dataset collection and labeling, augmentation, fine-tuning, evaluation (mAP, IoU), and deployment to ONNX, edge devices or an API. Use when someone wants to detect, classify, segment, track or read things in images or video, or train or debug a vision model.
---

# Computer Vision

## 1. Define the task precisely

- Which task? **Classification** (what is in the image), **detection** (where, as boxes), **segmentation** (pixel masks: semantic or instance), **keypoints/pose**, **OCR**, **tracking** in video.
- Constraints: accuracy needed, latency (real-time fps?), hardware (GPU, CPU, phone, Raspberry Pi/Jetson), privacy (faces, people, license plates: check local laws and consent before collecting or processing).
- Can a non-ML approach solve it? Classical OpenCV (thresholding, contours, color masks, template matching, feature matching) works well in controlled lighting and is faster to ship.

## 2. Start from pretrained models

- Try zero-shot first: open-vocabulary detectors (e.g. Grounding DINO, OWL-ViT), CLIP for classification, SAM-family models for promptable segmentation, and vision-language models for describing images. Check how well they work on the user's images before collecting data.
- For custom classes, fine-tune: a pretrained backbone (torchvision or timm) for classification, Ultralytics YOLO or similar for detection/segmentation.
- **Check model licenses** before commercial use. Some popular detector packages and weights (e.g. Ultralytics YOLO) are AGPL-3.0 unless an enterprise license is bought; Apache/MIT alternatives exist.

## 3. Data

- Collect images that match deployment conditions: camera, angles, lighting, backgrounds, occlusion, and the "nothing there" case.
- Labeling tools: CVAT, Label Studio, Roboflow. Write a labeling guide (what counts, how tight boxes are, edge cases) and spot-check labels; label noise caps accuracy.
- Split by scene/session/camera, not random frames from the same video (near-duplicate frames leak between train and test).
- Augmentation matching real variation: flips (only if orientation doesn't matter), scale/crop, color/brightness, blur, noise.
- Class balance: count instances per class; collect more of rare classes rather than only reweighting.

## 4. Train (example: Ultralytics YOLO detection)

```python
from ultralytics import YOLO
model = YOLO("yolo11n.pt")                 # small pretrained model; choose a size for your hardware
model.train(data="data.yaml", epochs=100, imgsz=640, batch=16)
metrics = model.val()                      # mAP50, mAP50-95, precision, recall
results = model.predict("test.jpg", conf=0.25)
```
`data.yaml` lists the train/val image folders and class names; labels are one `.txt` per image with `class x_center y_center width height` normalized to 0–1. Put labels in a `labels/` folder mirroring `images/` (`images/train/a.jpg` → `labels/train/a.txt`); images with no objects get an empty or missing `.txt`. `data.yaml` keys: `path`, `train`, `val`, `names`. Segmentation labels use polygons (`class x1 y1 x2 y2 ...`) instead of boxes. Check the current Ultralytics docs for the latest model names.

## 5. Evaluate and debug

- Detection: mAP@0.5 and mAP@0.5:0.95, per-class precision/recall, confusion matrix. Segmentation: IoU/Dice. Classification: per-class precision/recall, not just accuracy.
- Look at failures visually: missed small objects (raise image size, add tiled inference), false positives on backgrounds (add negative images), confusion between similar classes (better labels/guidelines, more examples).
- Choose the confidence threshold from the cost of misses vs. false alarms.
- Test on footage from a different day/camera before claiming it works.

## 6. Deploy

Export to ONNX/TensorRT/OpenVINO/CoreML/TFLite for the target device; measure real fps on that device; batch or skip frames for video; resize consistently with training. For an API, wrap inference in FastAPI with input size limits. Log low-confidence cases to label later (active learning).

## OpenCV reminders

OpenCV loads images as **BGR**; convert to RGB for most models (`cv2.cvtColor(img, cv2.COLOR_BGR2RGB)`). Image arrays are `(height, width, channels)`; points/sizes in OpenCV functions are `(x, y)` / `(width, height)`.
