from pathlib import Path
import io
import pandas as pd
import streamlit as st
from PIL import Image
from src.detector import detect_opencv, detect_yolo, image_to_rgb

st.set_page_config(page_title="SMART RAILGUARD", page_icon="🚆", layout="wide")
st.title("🚆 SMART RAILGUARD")
st.subheader("AI-assisted railway track defect screening prototype")
st.warning(
    "Research prototype only. This tool does not certify track safety, replace railway "
    "inspection, or provide an operational warning. Every result requires qualified human review."
)

with st.sidebar:
    st.header("Detection settings")
    method = st.selectbox("Detection method", ["OpenCV baseline", "YOLO model (optional)"])
    confidence = st.slider("YOLO confidence threshold", 0.05, 0.95, 0.35, 0.05)
    min_area = st.slider("Minimum candidate area (pixels)", 5, 2000, 35, 5)
    max_candidates = st.slider("Maximum candidates to display", 1, 30, 10)
    st.caption("OpenCV mode highlights dark, elongated image patterns. It is a baseline, not a trained AI model.")

uploaded = st.file_uploader("Upload a railway-track image", type=["jpg", "jpeg", "png", "bmp", "webp"])
model_path = None
if method.startswith("YOLO"):
    model_path = st.text_input("Path to trained YOLO weights", "models/best.pt")
    st.caption("YOLO mode requires the optional ultralytics package and your own trained weights.")

if uploaded:
    try:
        pil_image = Image.open(uploaded).convert("RGB")
        image = image_to_rgb(pil_image)
        with st.spinner("Analysing image..."):
            if method == "OpenCV baseline":
                result = detect_opencv(image, min_area=min_area, max_candidates=max_candidates)
            else:
                result = detect_yolo(image, model_path=model_path, confidence=confidence)
        left, right = st.columns(2)
        with left:
            st.markdown("#### Input image")
            st.image(image, use_container_width=True)
        with right:
            st.markdown("#### Analysis result")
            st.image(result["annotated"], use_container_width=True)
        st.metric("Suspected regions", len(result["detections"]))
        if result["detections"]:
            st.dataframe(pd.DataFrame(result["detections"]), use_container_width=True, hide_index=True)
        else:
            st.info("No candidate region was flagged by this run. This does NOT prove the track is defect-free.")
        st.caption(result["message"])

        csv = pd.DataFrame(result["detections"]).to_csv(index=False).encode("utf-8")
        st.download_button("Download detection report (CSV)", csv, "railguard_report.csv", "text/csv")
        out = io.BytesIO()
        Image.fromarray(result["annotated"]).save(out, format="PNG")
        st.download_button("Download annotated image", out.getvalue(), "railguard_result.png", "image/png")
    except Exception as exc:
        st.error(f"Could not process this image: {exc}")
else:
    st.info("Upload a track image to run the prototype.")
    st.markdown("""
    **Prototype workflow:** image upload → image processing / model inference → candidate regions →
    evidence image and CSV report.

    **Planned extensions:** camera stream, GPS tagging, authorised notification workflow,
    sensor fusion, and a maintenance-review dashboard. These are not implemented in this version.
    """)
