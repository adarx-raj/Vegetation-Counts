import cv2
import os
import csv

from src.utils.image_loader import load_image
from src.preprocessing.vegetation_mask import create_vegetation_mask
from src.preprocessing.row_detector import detect_rows
from src.detection.row_plant_counter import count_plants_along_rows


def main():

    input_folder = "data/raw"
    output_folder = "data/results"

    # create results folder if it doesn't exist
    os.makedirs(output_folder, exist_ok=True)

    results_summary = []

    # loop through every file in raw folder
    for filename in os.listdir(input_folder):

        if not filename.lower().endswith((".jpg", ".jpeg", ".png")):
            continue

        image_path = os.path.join(input_folder, filename)

        print(f"\nProcessing: {filename}")

        # load image
        image = load_image(image_path)

        # vegetation segmentation
        mask = create_vegetation_mask(image)

        # row detection
        rows = detect_rows(image)

        # plant counting
        result, vegetation_count = count_plants_along_rows(mask, rows)

        print(f"Plants detected: {vegetation_count}")

        results_summary.append((filename, vegetation_count))

        # save result image
        save_path = os.path.join(output_folder, filename)
        cv2.imwrite(save_path, result)

    print("\n=== FINAL SUMMARY ===")

    for name, count in results_summary:
        print(f"{name} → {count} plants")

    # save CSV report
    csv_path = os.path.join(output_folder, "plant_counts.csv")

    with open(csv_path, "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["image_name", "plant_count"])

        for name, count in results_summary:
            writer.writerow([name, count])

    print(f"\nCSV report saved to: {csv_path}")


if __name__ == "__main__":
    main()
