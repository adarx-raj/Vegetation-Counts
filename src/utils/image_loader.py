import cv2
import os


def load_image(image_path: str):
    """
    Loads an image from disk using OpenCV.
    """

    if not os.path.exists(image_path):
        raise FileNotFoundError(f"Image not found: {image_path}")

    image = cv2.imread(image_path)

    if image is None:
        raise ValueError(f"Failed to load image: {image_path}")

    return image


def show_image(window_name: str, image):
    """
    Displays an image using OpenCV window.
    """

    cv2.imshow(window_name, image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
