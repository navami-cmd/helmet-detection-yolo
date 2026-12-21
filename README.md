# Helmet Detection using YOLO26

Detects whether a rider is wearing a helmet (**Helmet**) or not (**No Helmet**) in images and webcam video. Built with **YOLO26 (Small)** and **Roboflow**.

![Detection example](photos/detection1.png)

## Overview
Not wearing a helmet is a major cause of fatal two-wheeler accidents. This project trains an object detection model that finds heads in an image and labels each one as `Helmet` or `No Helmet`. It could be used for road-safety monitoring.

## Links
- Roboflow project: https://app.roboflow.com/navamis-workspace-9wlb7/helmet-detection-yolo-1awqn/models/navamis-workspace-9wlb7/bikers-with-and-without-helmet-thekk-1-yolo26s-t1
- Trained model and test page: [PASTE MODEL URL]
- Original dataset: [PASTE UNIVERSE DATASET LINK]

## Dataset
| Item | Details |
|---|---|
| Source | "Bikers with and without helmet" from Roboflow Universe (forked, credit to the original author) |
| Total images | 839 |
| Split | 611 train / 151 validation / 77 test |
| Classes | `Helmet`, `No Helmet` |
| Preprocessing / augmentation | None for v1 |

## Model and Training
- Architecture: YOLO26 Object Detection (Small)
- Trained with Roboflow Custom Training, starting from a pretrained COCO checkpoint
- About 170 epochs

![Training graphs](photos/training_graphs.png)

## Results

**Test set (77 images, never seen during training)**

| mAP@50 | Precision | Recall | F1 |
|---|---|---|---|
| 91.4% | 89.1% | 90.7% | 89.6% |

**Average precision per class (validation set, mAP@50)**

| Helmet | No Helmet |
|---|---|
| 97.0% | 96.0% |

### Confusion matrix (test set, 18% confidence)
![Confusion matrix](photos/confusion_matrix.png)

| Ground truth \ Predicted | Helmet | No Helmet | Missed |
|---|---|---|---|
| **Helmet** | 56 | 1 | 1 |
| **No Helmet** | 2 | 28 | 3 |
| **Background (false alarm)** | 8 | 1 | - |

What this shows:
- Helmets are detected very reliably (56 of 58 found correctly).
- `No Helmet` is the harder class: 3 bare heads were missed and 2 were mistaken for helmets.
- The most common error is **false alarms**: 8 background objects were predicted as helmets.

## Demo
**Option 1: Roboflow test page.** Open the model link above, then upload an image or use the webcam.

**Option 2: Gradio app** (`app.py`) with image upload, webcam and a confidence slider.

## How to Run Locally
```bash
git clone https://github.com/[YOUR-USERNAME]/helmet-detection-yolo.git
cd helmet-detection-yolo
pip install -r requirements.txt
python app.py
```
The trained weights (`best.pt`) can be downloaded from the Roboflow model page ("Download Weights").

## Observations and Limitations
- **Confidence threshold matters.** At the default 50% the model returned no detections on a close-up photo that looked different from the training data. Lowering it to about 20-25% made it detect the helmets. This is the precision vs recall trade-off: a lower threshold finds more objects but adds more false alarms.
- **Limited diversity.** The dataset is small and mostly street scenes of motorbike riders, so the model may not generalize to other angles, lighting or settings.
- **Box tightness.** mAP@50:95 is around 50%, so boxes are correct but not always perfectly tight.

## Future Work
- Add more diverse images (close-ups, night, rain, different angles)
- Train a version with augmentation and compare it with v1
- Add object tracking so each rider is counted once
- Add license plate detection for violations

## Tech Stack
YOLO26 (Ultralytics), Roboflow, Gradio, Python

## License
The YOLO26 model weights are under AGPL-3.0. The dataset belongs to its original author on Roboflow Universe.
