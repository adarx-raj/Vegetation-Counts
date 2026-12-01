from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"
RESULTS_DIR = PROJECT_ROOT / "data" / "results"
SUPPORTED_IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png"}

# Keeps processing responsive for the bundled drone images while retaining
# enough detail for the row and vegetation analysis.
MAX_IMAGE_DIMENSION = 3000
