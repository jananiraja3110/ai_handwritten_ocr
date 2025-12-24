import cv2
import numpy as np

def remove_table_lines(gray):
    horizontal = cv2.morphologyEx(
        gray,
        cv2.MORPH_OPEN,
        cv2.getStructuringElement(cv2.MORPH_RECT, (40, 1)),
        iterations=2
    )

    vertical = cv2.morphologyEx(
        gray,
        cv2.MORPH_OPEN,
        cv2.getStructuringElement(cv2.MORPH_RECT, (1, 40)),
        iterations=2
    )

    table_lines = cv2.add(horizontal, vertical)
    return cv2.subtract(gray, table_lines)


def preprocess_form(image_path):
    img = cv2.imread(image_path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

 
    gray = cv2.resize(gray, None, fx=1.8, fy=1.8, interpolation=cv2.INTER_CUBIC)

    denoise = cv2.fastNlMeansDenoising(gray, None, 20, 7, 21)
    no_lines = remove_table_lines(denoise)

    thresh = cv2.threshold(
        no_lines, 0, 255,
        cv2.THRESH_BINARY + cv2.THRESH_OTSU
    )[1]

    return thresh
