import cv2

from src.config import MAX_IMAGE_DIMENSION
from src.detection.row_plant_counter import count_plants_along_rows
from src.preprocessing.row_detector import detect_rows
from src.preprocessing.vegetation_mask import create_vegetation_mask


def resize_for_processing(image, max_dimension: int = MAX_IMAGE_DIMENSION):
    """Downscale large images while preserving aspect ratio."""
    if image is None or image.size == 0:
        raise ValueError("Cannot process an empty image.")

    height, width = image.shape[:2]
    if max(height, width) <= max_dimension:
        return image

    scale = max_dimension / max(height, width)
    size = (max(1, round(width * scale)), max(1, round(height * scale)))
    return cv2.resize(image, size, interpolation=cv2.INTER_AREA)


def process_image(image):
    """Run the project's vegetation mask, row detection, and counting pipeline."""
    image = resize_for_processing(image)
    mask = create_vegetation_mask(image)
    rows = detect_rows(image)
    result, plant_count = count_plants_along_rows(mask, rows)
    return result, plant_count, rows, image.shape[:2]
