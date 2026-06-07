import fitz
import pytesseract
from PIL import Image
import io

# Tesseract Path (Windows)
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)


def ocr_pdf_page(page):
    """
    Extract text from a single PDF page using OCR.
    """

    # Render page at high resolution
    pix = page.get_pixmap(
        matrix=fitz.Matrix(3, 3)
    )

    image_bytes = pix.tobytes("png")

    image = Image.open(
        io.BytesIO(image_bytes)
    )

  
    image = image.convert("L")
    # OCR
    text = pytesseract.image_to_string(
        image,
        config="--oem 3 --psm 4"
    )

    return text.strip()


def ocr_pdf(document, pdf_path):
    """
    OCR entire PDF and return
    RAG-friendly documents.
    """

    documents = []

    for page_num, page in enumerate(document):

        text = ocr_pdf_page(page)

        documents.append({
            "source": pdf_path,
            "page": page_num + 1,
            "content_type": "ocr",
            "content": text
        })

    return documents