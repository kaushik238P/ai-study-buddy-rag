from RAG.ingestion.pdf_loader import load_pdf
from RAG.ingestion.ocr_extractor import ocr_pdf_page
from RAG.ingestion.image_extractor import extract_images
from RAG.ingestion.page_router import route_page
from RAG.ingestion.table_extractor import extract_table_text


ENABLE_GEMINI = False
ENABLE_IMAGE_EXTRACTION = False


def ingest_pdf(pdf_path):

    document = load_pdf(pdf_path)

    documents = []

    image_lookup = {}

    # -------------------------
    # IMAGE EXTRACTION (OPTIONAL)
    # -------------------------

    if ENABLE_IMAGE_EXTRACTION:

        extracted_images = extract_images(
            document
        )

        for image in extracted_images:

            page = image["page"]

            if page not in image_lookup:

                image_lookup[page] = []

            image_lookup[page].append(
                image
            )

    # -------------------------
    # PROCESS PAGES
    # -------------------------

    for page_num, page in enumerate(document):

        current_page = page_num + 1

        route = route_page(page)

        # Skip blank pages
        if route == "unknown":
            continue

        # -------------------------
        # TEXT PAGE
        # -------------------------

        if route == "text":

            text = page.get_text().strip()

            if text:

                documents.append(
                    {
                        "source": pdf_path,
                        "page": current_page,
                        "content_type": "text",
                        "content": text
                    }
                )

        # -------------------------
        # OCR PAGE
        # -------------------------

        elif route == "ocr":

            text = ocr_pdf_page(page)

            if text:

                documents.append(
                    {
                        "source": pdf_path,
                        "page": current_page,
                        "content_type": "ocr",
                        "content": text
                    }
                )

        # -------------------------
        # MIXED PAGE
        # -------------------------

        elif route == "mixed":

            text = page.get_text().strip()

            if text:

                documents.append(
                    {
                        "source": pdf_path,
                        "page": current_page,
                        "content_type": "text",
                        "content": text
                    }
                )

            # Only process images if enabled

            if ENABLE_IMAGE_EXTRACTION:

                page_images = image_lookup.get(
                    current_page,
                    []
                )

                for image in page_images:

                    description = (
                        f"Image extracted from page "
                        f"{current_page}"
                    )

                    documents.append(
                        {
                            "source": pdf_path,
                            "page": current_page,
                            "content_type": "image",
                            "content": description,
                            "image_path": image[
                                "image_path"
                            ]
                        }
                    )

    # -------------------------
    # TABLE EXTRACTION
    # -------------------------

    table_documents = extract_table_text(
        pdf_path
    )

    documents.extend(
        table_documents
    )

    return documents