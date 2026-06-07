import os

from RAG.ingestion.ingestion_pipeline import (
    ingest_pdf
)


def ingest_folder(folder_path):

    all_documents = []

    pdf_files = [
        file
        for file in os.listdir(folder_path)
        if file.lower().endswith(".pdf")
    ]

    print(
        f"Found {len(pdf_files)} PDF files"
    )

    for pdf_file in pdf_files:

        pdf_path = os.path.join(
            folder_path,
            pdf_file
        )

        print(
            f"\nProcessing: {pdf_file}"
        )

        try:

            documents = ingest_pdf(
                pdf_path
            )

            all_documents.extend(
                documents
            )

            print(
                f"Documents Added: "
                f"{len(documents)}"
            )

        except Exception as error:

            print(
                f"Failed: {pdf_file}"
            )

            print(error)

    return all_documents