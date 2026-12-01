# SMART RAILGUARD
## AI-assisted Railway Track Defect Detection and Safety Monitoring Prototype

SMART RAILGUARD is a student research prototype for screening railway-track images for
possible visible anomalies. It provides:
- Image upload through a Streamlit web interface.
- An immediately runnable OpenCV image-processing baseline.
- Annotated output and downloadable CSV report.
- Optional YOLO inference when you supply your own trained weights.
- An optional YOLO training entry point for a correctly labelled dataset.

> **Safety notice:** This is an educational prototype, not a railway-grade inspection system.
> It does not determine whether a track is safe or unsafe, and it must never replace approved
> inspection procedures or qualified railway personnel. Do not test on operational railway
> tracks. Use prepared images, a tabletop model, or authorised safe test environments only.

## 1. Repository structure

```text
SMART_RAILGUARD/
├── app.py
├── src/
│   ├── __init__.py
│   └── detector.py
├── models/
│   └── README.md
├── dataset/
│   ├── data.yaml
│   └── README.md
├── tests/
│   └── test_detector.py
├── train_yolo.py
├── requirements.txt
├── requirements-ai.txt
└── .gitignore
```

## 2. Requirements

- Python 3.10 or 3.11 recommended
- Laptop / desktop
- Internet connection for installing packages
- A railway-track image in JPG, JPEG, PNG, BMP or WEBP format

## 3. Run locally

### Windows (PowerShell)

```powershell
git clone https://github.com/YOUR-USERNAME/SMART_RAILGUARD.git
cd SMART_RAILGUARD
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

### macOS / Linux

```bash
git clone https://github.com/YOUR-USERNAME/SMART_RAILGUARD.git
cd SMART_RAILGUARD
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

Streamlit will show a local URL, usually `http://localhost:8501`. Open it in your browser
and upload an image.

## 4. Detection modes

### OpenCV baseline (works without model weights)

The baseline performs contrast normalisation, black-hat morphological filtering, thresholding,
and contour filtering to highlight dark, elongated image patterns. It is intentionally
explainable and runs immediately after installing `requirements.txt`.

**Limitations:** It does not understand railway geometry and is not a trained crack detector.
Shadows, rust, joints, dirt, scratches and lighting variation may be flagged. Real cracks may
also be missed. The highlighted regions are only candidates for human review.

### Optional YOLO model

YOLO mode requires the optional package and your own trained weights:

```bash
pip install -r requirements-ai.txt
```

Place a compatible trained model at `models/best.pt`, then choose YOLO mode in the app.
Weights are not included in this repository.

## 5. Train an optional YOLO model

1. Collect permitted, representative track images.
2. Label the selected defect classes with a bounding-box annotation tool.
3. Export labels in YOLO format.
4. Arrange files under `dataset/images/{train,val}` and `dataset/labels/{train,val}`.
5. Update `dataset/data.yaml` with correct paths and class names.
6. Install the optional dependencies and run:

```bash
pip install -r requirements-ai.txt
python train_yolo.py
```

Review training and validation metrics. Test on a separate set of images that were not used
for training or model selection. Do not report accuracy without a defined dataset and evaluation
method. Do not place private or unlicensed images in the public repository.

## 6. Evaluation plan

Report at least:
- Precision, recall and F1-score per defect class.
- Confusion matrix.
- False-positive and false-negative examples.
- Inference time and hardware used.
- Performance under different lighting, angles, blur and surface conditions.

A model prediction is not proof of a defect, and no detection is not proof of a defect-free track.

## 7. Roadmap

### Current prototype
- [x] Image upload
- [x] OpenCV baseline processing
- [x] Candidate-region annotation
- [x] CSV report download
- [x] Optional YOLO inference interface

### Future work (not implemented yet)
- [ ] Live camera input
- [ ] GPS / location tagging
- [ ] GSM or internet-based review notifications
- [ ] Vibration sensor integration and sensor-fusion experiments
- [ ] Inspection history database and maintenance dashboard
- [ ] Edge-device deployment after validation
- [ ] Expert review, permissions and safety assessment for any field trial

## 8. Project status

This repository contains a working image-processing demonstrator. It does **not** currently
include a trained railway-defect model, GPS, GSM, IoT hardware integration, a live camera
pipeline, a cloud database, or railway-authority certification. These are future development
items, not completed features.

## 9. Suggested hackathon demo

1. Start the Streamlit app.
2. Upload a prepared railway-track image.
3. Run OpenCV baseline.
4. Show the annotated candidate regions.
5. Download the CSV report.
6. Explain limitations and show the staged roadmap for a validated AI model.

## 10. Licence

Choose and add a licence only after your team agrees how the code may be reused. Also verify
the licences of any dataset, pretrained weights, and external assets you add.
