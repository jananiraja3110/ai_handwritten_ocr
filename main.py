import cv2
import pytesseract
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from docx import Document

# ---------------- CONFIG ----------------
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

IMAGE_PATH = "sample.jpg"
PDF_OUTPUT = "cursive_output.pdf"
DOCX_OUTPUT = "cursive_output.docx"
# --------------------------------------


def preprocess(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Resize BIG (critical for cursive)
    gray = cv2.resize(gray, None, fx=3, fy=3, interpolation=cv2.INTER_CUBIC)

    # Light blur to connect strokes
    gray = cv2.GaussianBlur(gray, (5, 5), 0)

    # Contrast enhancement
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
    gray = clahe.apply(gray)

    return gray


def ocr_cursive(gray):
    return pytesseract.image_to_string(
        gray,
        lang="eng",
        config="--oem 1 --psm 6"
    )


def save_pdf(lines):
    c = canvas.Canvas(PDF_OUTPUT, pagesize=A4)
    width, height = A4
    y = height - 50

    c.setFont("Helvetica", 11)

    for line in lines:
        if y < 50:
            c.showPage()
            c.setFont("Helvetica", 11)
            y = height - 50
        c.drawString(40, y, line)
        y -= 16

    c.save()


def save_docx(lines):
    doc = Document()
    doc.add_heading("Cursive Handwriting OCR Output", level=1)
    for line in lines:
        doc.add_paragraph(line)
    doc.save(DOCX_OUTPUT)


def main():
    img = cv2.imread(IMAGE_PATH)
    processed = preprocess(img)

    raw = ocr_cursive(processed)

    lines = [l.strip() for l in raw.splitlines() if l.strip()]

    print("\n===== OCR OUTPUT (BEST EFFORT) =====\n")
    for l in lines:
        print(l)

    save_pdf(lines)
    save_docx(lines)

    print("\nSaved:")
    print("✔", PDF_OUTPUT)
    print("✔", DOCX_OUTPUT)


if __name__ == "__main__":
    main()
