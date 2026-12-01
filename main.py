import csv
import cv2

from src.config import RAW_DATA_DIR, RESULTS_DIR, SUPPORTED_IMAGE_EXTENSIONS
from src.utils.image_loader import load_image
from src.pipeline import process_image


def main():

    if not RAW_DATA_DIR.is_dir():
        raise FileNotFoundError(f"Input directory not found: {RAW_DATA_DIR}")

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    results_summary = []

    # loop through every file in raw folder
    for image_path in sorted(RAW_DATA_DIR.iterdir()):
        if not image_path.is_file() or image_path.suffix.lower() not in SUPPORTED_IMAGE_EXTENSIONS:
            continue

        filename = image_path.name

        print(f"\nProcessing: {filename}")

        # load image
        image = load_image(str(image_path))
        result, vegetation_count, rows, processed_shape = process_image(image)

        print(f"Processed at {processed_shape[1]}x{processed_shape[0]} with {len(rows)} rows")
        print(f"Plants detected: {vegetation_count}")

        results_summary.append((filename, vegetation_count))

        # save result image
        save_path = RESULTS_DIR / filename
        if not cv2.imwrite(str(save_path), result):
            raise OSError(f"Failed to write result image: {save_path}")

    print("\n=== FINAL SUMMARY ===")

    for name, count in results_summary:
        print(f"{name} -> {count} plants")

    # save CSV report
    csv_path = RESULTS_DIR / "plant_counts.csv"

    with csv_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow(["image_name", "plant_count"])

        for name, count in results_summary:
            writer.writerow([name, count])

    print(f"\nCSV report saved to: {csv_path}")


if __name__ == "__main__":
    main()
