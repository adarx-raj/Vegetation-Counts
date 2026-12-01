# Vegetation Counts

Local OpenCV & SciPy application for estimating vegetation counts in aerial drone images. The pipeline segments green vegetation in HSV color space, detects crop-row peaks via vertical projection smoothing, and counts deduplicated connected components along those rows.

## Project Structure

- `app.py` — Redesigned Streamlit browser application (Forest & Sage editorial UI)
- `main.py` — Terminal batch-processing script (`data/raw` -> `data/results`)
- `src/pipeline.py` — Image resizing, vegetation masking, row detection, and counting pipeline
- `src/preprocessing/` — HSV vegetation masking (`vegetation_mask.py`) and row peak detection (`row_detector.py`)
- `src/detection/` — Row-corridor connected-component plant counting (`row_plant_counter.py`)
- `src/ui/` — Modular Forest & Sage CSS design system (`styles.py`) and editorial HTML/motion components (`components.py`)

## Setup & Installation

```powershell
cd Vegetation-Counts-main
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Running the Application

### 1. Browser UI (Streamlit)

Start the interactive web application on `http://localhost:8501`:

```powershell
streamlit run app.py
```

In the browser workspace you can:
- Drag and drop or browse `.jpg`, `.jpeg`, and `.png` drone images (or load the bundled sample frame)
- Preview uploaded frames with file size and pixel dimensions
- Run the plant detection pipeline and inspect side-by-side original vs. annotated masks
- Download annotated PNG results and a `plant_counts.csv` summary report

### 2. Terminal Batch Pipeline

Run batch inference on all images in `data/raw/`:

```powershell
python main.py
```

The batch command automatically limits the largest image dimension to 3000 pixels, writes annotated images to `data/results/`, and generates `data/results/plant_counts.csv`.

## Deployment Note

The Streamlit application is not directly deployable to Vercel's serverless runtime. Deploy its UI to a Streamlit-compatible host, or split it into a web frontend and an inference API hosted on a persistent Python service.
