import cv2

def preprocess_handwriting(crop):
    gray = cv2.cvtColor(crop, cv2.COLOR_BGR2GRAY)

    denoise = cv2.fastNlMeansDenoising(gray, None, 15, 7, 21)

    clahe = cv2.createCLAHE(clipLimit=1.8, tileGridSize=(8,8))
    contrast = clahe.apply(denoise)

    smooth = cv2.GaussianBlur(contrast, (3,3), 0)

    return smooth
