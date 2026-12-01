import cv2
import numpy as np


def count_plants_along_rows(mask, rows):

    height, width = mask.shape
    result = cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR)

    detected_plants = []

    strip_width = 30

    for x1, y1, x2, y2 in rows:

        left = max(0, x1 - strip_width // 2)
        right = min(width, x1 + strip_width // 2)

        strip = mask[:, left:right]

        num_labels, labels, stats, centroids = cv2.connectedComponentsWithStats(
            strip)

        for i in range(1, num_labels):

            area = stats[i, cv2.CC_STAT_AREA]

            # ignore tiny weeds
            if area < 200:
                continue

            # ignore extremely large blobs
            if area > 8000:
                continue

            cx, cy = centroids[i]

            # avoid border detections
            if cx < 5 or cx > (right - left - 5):
                continue

            cx = int(cx + left)
            cy = int(cy)

            # remove duplicate detections
            duplicate = False
            for px, py in detected_plants:
                dist = np.sqrt((cx - px)**2 + (cy - py)**2)
                if dist < 60:
                    duplicate = True
                    break

            if duplicate:
                continue

            detected_plants.append((cx, cy))

            cv2.circle(result, (cx, cy), 6, (0, 0, 255), -1)

    plant_count = len(detected_plants)

    return result, plant_count
