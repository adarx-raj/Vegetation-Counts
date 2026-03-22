import cv2
import numpy as np


def create_vegetation_mask(image):

    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    # broader green detection range
    lower_green = np.array([25, 30, 30])
    upper_green = np.array([95, 255, 255])

    mask = cv2.inRange(hsv, lower_green, upper_green)

    # remove noise
    kernel = np.ones((5, 5), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)

    # fill plant regions
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)

    return mask
