"""
Optional YOLO training entry point.
Requires: pip install -r requirements-ai.txt
Requires a properly labelled dataset configured in dataset/data.yaml.
This script does not create labels or guarantee model quality.
"""
from ultralytics import YOLO

def main():
    model = YOLO("yolov8n.pt")  # downloads a pretrained starting checkpoint
    model.train(
        data="dataset/data.yaml",
        epochs=50,
        imgsz=640,
        batch=8,
        project="runs/railguard",
        name="track_defect_detector"
    )

if __name__ == "__main__":
    main()
