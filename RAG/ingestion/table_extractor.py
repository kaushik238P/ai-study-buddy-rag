import pdfplumber


def extract_tables(pdf_path):

    extracted_tables = []

    with pdfplumber.open(pdf_path) as pdf:

        for page_num, page in enumerate(pdf.pages):

            tables = page.extract_tables()

            if not tables:
                continue

            for table_index, table in enumerate(tables):

                if not table:
                    continue

                # Remove empty rows
                cleaned_table = []

                for row in table:

                    if row and any(cell and str(cell).strip() for cell in row):
                        cleaned_table.append(row)

                # Ignore empty tables
                if len(cleaned_table) ==0 :
                    continue

                extracted_tables.append({
                    "page": page_num + 1,
                    "table_index": table_index + 1,
                    "table_data": cleaned_table
                })

    return extracted_tables


def table_to_text(table):

    rows = []

    for row in table:

        cleaned_row = []

        for cell in row:

            if cell is None:
                cleaned_row.append("")
            else:
                cleaned_row.append(str(cell).strip())

        rows.append(
            " | ".join(cleaned_row)
        )

    return "\n".join(rows)


def extract_table_text(pdf_path):

    tables = extract_tables(pdf_path)

    documents = []

    for table in tables:

        documents.append({
            "source": pdf_path,
            "page": table["page"],
            "content_type": "table",
            "content": table_to_text(
                table["table_data"]
            )
        })

    return documents