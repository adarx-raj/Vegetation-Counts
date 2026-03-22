import streamlit as st
import cv2
import numpy as np

from src.preprocessing.vegetation_mask import create_vegetation_mask
from src.preprocessing.row_detector import detect_rows
from src.detection.row_plant_counter import count_plants_along_rows


st.set_page_config(page_title="Plant Counter", layout="wide")

st.title("🌱 Drone Vegetation Counter")
st.write("Upload drone images to detect plants automatically.")

uploaded_files = st.file_uploader(
    "Upload Images",
    type=["jpg", "jpeg", "png"],
    accept_multiple_files=True
)

if uploaded_files:

    results = []
    progress_bar = st.progress(0)

    for i, uploaded_file in enumerate(uploaded_files):

        file_bytes = np.asarray(
            bytearray(uploaded_file.read()), dtype=np.uint8)
        image = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)

        # resize safety
        h, w = image.shape[:2]

        max_size = 3000
        if max(h, w) > max_size:
            scale = max_size / max(h, w)
            new_size = (int(w * scale), int(h * scale))
            image = cv2.resize(image, new_size, interpolation=cv2.INTER_AREA)

        with st.spinner(f"Processing {uploaded_file.name}..."):

            mask = create_vegetation_mask(image)
            rows = detect_rows(image)
            result, plant_count = count_plants_along_rows(mask, rows)

        results.append((uploaded_file.name, plant_count))

        progress_bar.progress((i + 1) / len(uploaded_files))

        st.image(
            result, caption=f"{uploaded_file.name} → {plant_count} plants", width="stretch")

    st.success("Processing Complete")

    st.subheader("Results")

    for name, count in results:
        st.write(f"{name} → {count} plants")
