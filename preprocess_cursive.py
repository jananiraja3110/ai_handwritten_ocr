import cv2
import numpy as np

def remove_lines(gray):
    """
    Removes notebook horizontal lines
    """
    # Detect horizontal lines
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (40,1))
    detected_lines = cv2.morphologyEx(gray, cv2.MORPH_OPEN, kernel, iterations=1)

    # Subtract lines from image
    no_lines = cv2.subtract(gray, detected_lines)
    return no_lines


def preprocess_cursive(image_path):
    img = cv2.imread(image_path)

    # 1️⃣ Grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # 2️⃣ Light denoising (DO NOT overdo)
    denoise = cv2.fastNlMeansDenoising(gray, None, 15, 7, 21)

    # 3️⃣ Contrast enhancement
    clahe = cv2.createCLAHE(clipLimit=1.8, tileGridSize=(8,8))
    contrast = clahe.apply(denoise)

    # 4️⃣ Remove notebook lines
    no_lines = remove_lines(contrast)

    # 5️⃣ Gentle smoothing (preserve strokes)
    smooth = cv2.GaussianBlur(no_lines, (3,3), 0)

    return smooth
