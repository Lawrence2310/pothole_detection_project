# pothole_detection_project

A scaffold for a pothole detection system using machine learning / computer vision.

## Structure

- `data/` — datasets, raw video feeds, images
- `models/` — saved models and checkpoints
- `notebooks/` — Jupyter notebooks for EDA and prototyping
- `scripts/` — training and detection logic
- `config/` — YAML config files for training and model settings
- `output/` — logs, detection results, and artifacts

## Setup

1. Create a Python virtual environment
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Add your data to `data/raw/` and annotations to `data/annotations/`.

## Usage

- `run.py` — main entry point
- `scripts/train_model.py` — model training pipeline
- `scripts/detect_from_video.py` — run detection on video / webcam
- `scripts/utils.py` — helper functions
- `scripts/gps_stub.py` — GPS stub or reader
