import pytesseract
import cv2
from preprocess_handwriting import preprocess_handwriting

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def extract_handwritten_field(image_path, crop_coords):
    img = cv2.imread(image_path)

    y1, y2, x1, x2 = crop_coords

    # ✅ SAFETY CHECK
    if y2 <= y1 or x2 <= x1:
        return ""

    crop = img[y1:y2, x1:x2]

    # ✅ CHECK IF CROP IS EMPTY
    if crop is None or crop.size == 0:
        return ""

    processed = preprocess_handwriting(crop)

    text = pytesseract.image_to_string(
        processed,
        lang="eng",
        config="--oem 1 --psm 7"
    )

    return text.strip()
