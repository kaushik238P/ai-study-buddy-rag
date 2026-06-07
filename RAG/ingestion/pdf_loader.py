import fitz


def load_pdf(pdf_path):
    try:
        return fitz.open(pdf_path)

    except Exception as e:
        print(f"Error loading PDF: {e}")
        return None


def extract_text(document, source_file=None):

    pages = []

    for page_num, page in enumerate(document):

        text = page.get_text().strip()

        if not text:
            continue

        pages.append({
            "source": source_file,
            "page": page_num + 1,
            "content_type": "text",
            "content": text
        })

    return pages


def detect_images(document):

    image_pages = []

    for page_num, page in enumerate(document):

        images = page.get_images(full=True)

        if images:

            image_pages.append({
                "page": page_num + 1,
                "image_count": len(images)
            })

    return image_pages