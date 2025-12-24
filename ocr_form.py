import pytesseract
from preprocess_form import preprocess_form

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def extract_form_text(image_path):
    processed = preprocess_form(image_path)

    text = pytesseract.image_to_string(
        processed,
        lang="eng+hin",
        config="--oem 3 --psm 4"
    )

    return text
