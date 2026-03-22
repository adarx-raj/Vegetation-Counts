import cv2
import numpy as np
from scipy.signal import find_peaks


def detect_rows(image):

    # convert to HSV
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    # detect vegetation
    lower = np.array([35, 40, 40])
    upper = np.array([90, 255, 255])

    mask = cv2.inRange(hsv, lower, upper)

    # remove noise
    kernel = np.ones((7, 7), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)

    # project vegetation vertically
    projection = np.sum(mask / 255, axis=0)

    # smooth projection
    projection = cv2.GaussianBlur(
        projection.reshape(1, -1), (101, 1), 0).flatten()

    # detect peaks = rows
    peaks, _ = find_peaks(projection, distance=400,
                          height=np.max(projection)*0.2)

    height = image.shape[0]

    rows = []

    for x in peaks:
        rows.append((int(x), 0, int(x), height))

    return rows
