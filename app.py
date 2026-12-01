"""Drone Vegetation Counter — Forest & Sage Editorial Streamlit Application."""

import csv
import io
import time
from typing import Dict, List, Optional, Tuple

import cv2
import numpy as np
import streamlit as st
import streamlit.components.v1 as components

from src.config import RAW_DATA_DIR
from src.pipeline import process_image
from src.ui.components import (
    get_motion_script,
    render_about_section,
    render_features_section,
    render_footer,
    render_hero_section,
    render_noise_and_navbar,
)
from src.ui.styles import get_global_css

st.set_page_config(
    page_title="VEGETATION COUNTER — Aerial Plant Detection",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed",
)


def _format_bytes(num_bytes: int) -> str:
    """Format byte count as human-readable KB or MB."""
    if num_bytes < 1024 * 1024:
        return f"{num_bytes / 1024:.1f} KB"
    return f"{num_bytes / (1024 * 1024):.2f} MB"


def _decode_image_bytes(raw_bytes: bytes) -> Optional[np.ndarray]:
    """Decode raw image bytes into a BGR OpenCV array, returning None if invalid."""
    if not raw_bytes:
        return None
    file_bytes = np.frombuffer(raw_bytes, dtype=np.uint8)
    image = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)
    if image is None or image.size == 0:
        return None
    return image


def _encode_png_bytes(image_bgr: np.ndarray) -> bytes:
    """Encode a BGR OpenCV image to PNG bytes in memory."""
    ok, buf = cv2.imencode(".png", image_bgr)
    if not ok:
        raise ValueError("Failed to encode annotated image as PNG.")
    return buf.tobytes()


def _build_csv_bytes(results: List[Dict]) -> bytes:
    """Serialize analysis results to CSV bytes."""
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["image_name", "plant_count", "rows_detected", "resolution", "processing_seconds"])
    for item in results:
        h, w = item["processed_shape"]
        writer.writerow([
            item["name"],
            item["plant_count"],
            item["rows_count"],
            f"{w}x{h}",
            f"{item['duration_s']:.3f}",
        ])
    return output.getvalue().encode("utf-8")


def _init_state() -> None:
    """Initialize required Streamlit session state keys."""
    st.session_state.setdefault("uploader_key", 0)
    st.session_state.setdefault("sample_payload", None)
    st.session_state.setdefault("analysis_results", [])
    st.session_state.setdefault("upload_errors", [])


def _clear_workspace() -> None:
    """Reset uploaded files, sample payload, and stored results."""
    st.session_state["uploader_key"] += 1
    st.session_state["sample_payload"] = None
    st.session_state["analysis_results"] = []
    st.session_state["upload_errors"] = []


def main() -> None:
    _init_state()

    # Global Forest & Sage CSS
    st.markdown(get_global_css(), unsafe_allow_html=True)

    # Dynamic status for navbar pill
    stored_results: List[Dict] = st.session_state["analysis_results"]
    if stored_results:
        total_detected = sum(r["plant_count"] for r in stored_results)
        status_text = f"{total_detected} Plants Detected"
    else:
        status_text = "Pipeline Ready"

    # Fixed Noise Overlay + Navbar + Hero
    st.markdown(render_noise_and_navbar(status_text), unsafe_allow_html=True)
    st.markdown(render_hero_section(), unsafe_allow_html=True)

    # ------------------------------------------------------------------
    # Image Analysis Workspace (#analyze)
    # ------------------------------------------------------------------
    st.markdown(
        """
        <div id="analyze" class="vc-section-header vc-reveal">
          <div class="vc-label">Image Analysis Workspace</div>
          <h2 class="vc-section-title">ANALYZE</h2>
          <p class="vc-section-desc">
            Upload one or more aerial drone frames (JPG, JPEG, PNG). Preview your imagery,
            run the automated HSV + crop-row detection pipeline, and export annotated results.
          </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    uploaded_files = st.file_uploader(
        "Drop aerial drone images here or browse files",
        type=["jpg", "jpeg", "png"],
        accept_multiple_files=True,
        key=f"vc_uploader_{st.session_state['uploader_key']}",
    )

    # Prepare active input list from uploaded files or sample button
    active_inputs: List[Tuple[str, int, np.ndarray]] = []
    invalid_files: List[str] = []

    if uploaded_files:
        # Clear any previously loaded sample if user uploaded their own files
        st.session_state["sample_payload"] = None
        for uf in uploaded_files:
            raw_bytes = uf.getvalue()
            decoded = _decode_image_bytes(raw_bytes)
            if decoded is None:
                invalid_files.append(uf.name)
            else:
                active_inputs.append((uf.name, len(raw_bytes), decoded))
    elif st.session_state["sample_payload"] is not None:
        sample = st.session_state["sample_payload"]
        active_inputs.append((sample["name"], sample["size"], sample["image"]))

    if invalid_files:
        for bad_name in invalid_files:
            st.error(f"'{bad_name}' could not be decoded as a valid JPG or PNG image.")

    # Quick action row: Sample Image (when idle) + Analyze + Clear
    sample_path = RAW_DATA_DIR / "Copy of DJI_20260309172518_0076_D.JPG"

    if not active_inputs:
        col_sample, col_info = st.columns([1, 2])
        with col_sample:
            if sample_path.is_file():
                if st.button("Load Sample Drone Image", type="secondary", use_container_width=True):
                    raw_bytes = sample_path.read_bytes()
                    decoded = _decode_image_bytes(raw_bytes)
                    if decoded is not None:
                        st.session_state["sample_payload"] = {
                            "name": sample_path.name,
                            "size": len(raw_bytes),
                            "image": decoded,
                        }
                        st.session_state["analysis_results"] = []
                        st.rerun()
        with col_info:
            st.info("Supported formats: JPG, JPEG, PNG • Automatic downscaling up to 3000 px max dimension.")
    else:
        # Show file metadata & preview before analysis
        meta_items = []
        for name, size_bytes, img in active_inputs:
            h, w = img.shape[:2]
            meta_items.append(
                f'<div class="vc-meta-item">'
                f'<span class="vc-label">{name}</span>'
                f'<span class="vc-meta-value">{_format_bytes(size_bytes)} • {w} × {h} px</span>'
                f"</div>"
            )
        st.markdown(
            f'<div class="vc-meta-strip"><div class="vc-meta-card">{"".join(meta_items)}</div></div>',
            unsafe_allow_html=True,
        )

        # Preview uploaded images in a clean responsive grid
        preview_cols = st.columns(min(len(active_inputs), 3))
        for idx, (name, _, img) in enumerate(active_inputs):
            with preview_cols[idx % len(preview_cols)]:
                st.image(
                    img,
                    caption=f"Input Preview — {name}",
                    channels="BGR",
                    use_container_width=True,
                )

        # Analysis Controls
        ctrl_analyze, ctrl_clear, _ = st.columns([1.2, 0.9, 1.9])
        with ctrl_analyze:
            run_clicked = st.button("Analyze Image", type="primary", use_container_width=True)
        with ctrl_clear:
            clear_clicked = st.button("Clear Image", type="secondary", use_container_width=True)

        if clear_clicked:
            _clear_workspace()
            st.rerun()

        if run_clicked:
            new_results: List[Dict] = []
            progress_bar = st.progress(0, text="Initializing vegetation detection pipeline...")
            total = len(active_inputs)

            for i, (name, size_bytes, original_bgr) in enumerate(active_inputs):
                progress_bar.progress(
                    i / total,
                    text=f"Analyzing {name} ({i + 1}/{total})...",
                )
                t0 = time.perf_counter()
                try:
                    annotated_bgr, plant_count, rows, processed_shape = process_image(original_bgr)
                except Exception as exc:
                    st.error(f"Failed to process '{name}': {exc}")
                    continue
                elapsed = time.perf_counter() - t0

                new_results.append(
                    {
                        "name": name,
                        "size_bytes": size_bytes,
                        "original_bgr": original_bgr,
                        "annotated_bgr": annotated_bgr,
                        "annotated_png": _encode_png_bytes(annotated_bgr),
                        "plant_count": int(plant_count),
                        "rows_count": len(rows),
                        "processed_shape": processed_shape,
                        "duration_s": elapsed,
                    }
                )
                progress_bar.progress(
                    (i + 1) / total,
                    text=f"Completed {name} ({i + 1}/{total})",
                )

            st.session_state["analysis_results"] = new_results
            stored_results = new_results
            st.rerun()

    # ------------------------------------------------------------------
    # Results Display (#results)
    # ------------------------------------------------------------------
    st.markdown('<div id="results"></div>', unsafe_allow_html=True)

    if stored_results:
        total_plants = sum(r["plant_count"] for r in stored_results)
        total_rows = sum(r["rows_count"] for r in stored_results)
        total_time = sum(r["duration_s"] for r in stored_results)
        noun = "PLANT" if total_plants == 1 else "PLANTS"

        st.markdown(
            f"""
            <div class="vc-result-banner vc-reveal">
              <div class="vc-result-banner-inner">
                <div>
                  <div class="vc-label">Detection Summary ({len(stored_results)} Frame{"s" if len(stored_results) > 1 else ""})</div>
                  <div class="vc-count-display">{total_plants} {noun} DETECTED</div>
                </div>
                <div class="vc-metrics-row">
                  <div class="vc-metric-pill">
                    <div class="vc-label">Rows Found</div>
                    <div class="vc-metric-num">{total_rows}</div>
                  </div>
                  <div class="vc-metric-pill">
                    <div class="vc-label">Duration</div>
                    <div class="vc-metric-num">{total_time:.2f}s</div>
                  </div>
                </div>
              </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        for idx, item in enumerate(stored_results):
            ph, pw = item["processed_shape"]
            item_noun = "PLANT" if item["plant_count"] == 1 else "PLANTS"

            st.markdown(
                f"""
                <div class="vc-meta-strip">
                  <div class="vc-meta-card">
                    <div class="vc-meta-item">
                      <span class="vc-label">Frame</span>
                      <span class="vc-meta-value">{item["name"]}</span>
                    </div>
                    <div class="vc-meta-item">
                      <span class="vc-label">Detected</span>
                      <span class="vc-meta-value">{item["plant_count"]} {item_noun}</span>
                    </div>
                    <div class="vc-meta-item">
                      <span class="vc-label">Crop Rows</span>
                      <span class="vc-meta-value">{item["rows_count"]}</span>
                    </div>
                    <div class="vc-meta-item">
                      <span class="vc-label">Processed Size</span>
                      <span class="vc-meta-value">{pw} × {ph} px</span>
                    </div>
                    <div class="vc-meta-item">
                      <span class="vc-label">Time</span>
                      <span class="vc-meta-value">{item["duration_s"]:.2f} s</span>
                    </div>
                  </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            col_orig, col_ann = st.columns(2)
            with col_orig:
                st.image(
                    item["original_bgr"],
                    caption=f"Original Frame — {item['name']}",
                    channels="BGR",
                    use_container_width=True,
                )
            with col_ann:
                st.image(
                    item["annotated_bgr"],
                    caption=f"Annotated Mask — {item['plant_count']} {item_noun}",
                    channels="BGR",
                    use_container_width=True,
                )

            dl_col1, dl_col2, _ = st.columns([1.2, 1.2, 1.6])
            with dl_col1:
                stem = item["name"].rsplit(".", 1)[0]
                st.download_button(
                    label="Download Annotated PNG",
                    data=item["annotated_png"],
                    file_name=f"{stem}_annotated.png",
                    mime="image/png",
                    key=f"dl_img_{idx}_{item['name']}",
                    use_container_width=True,
                )
            if idx == len(stored_results) - 1:
                with dl_col2:
                    st.download_button(
                        label="Download CSV Report",
                        data=_build_csv_bytes(stored_results),
                        file_name="plant_counts.csv",
                        mime="text/csv",
                        key="dl_csv_report",
                        use_container_width=True,
                    )

    # ------------------------------------------------------------------
    # Feature Grid (Olive), Pipeline / About, Forest Footer
    # ------------------------------------------------------------------
    st.markdown(render_features_section(), unsafe_allow_html=True)
    st.markdown(render_about_section(), unsafe_allow_html=True)
    st.markdown(render_footer(), unsafe_allow_html=True)

    # Lightweight IntersectionObserver + Smooth Anchor + Mobile Menu JS
    components.html(get_motion_script(), height=0, width=0)


if __name__ == "__main__":
    main()
