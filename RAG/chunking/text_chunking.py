from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)


MIN_CHUNK_SIZE = 100


def chunk_table_content(doc):

    content = doc.get(
        "content",
        ""
    ).strip()

    if len(content) < MIN_CHUNK_SIZE:
        return []

    source = doc.get(
        "source",
        "unknown"
    )

    page = doc.get(
        "page",
        -1
    )

    return [
        {
            "source": source,
            "page": page,
            "heading": doc.get(
                "heading",
                ""
            ),
            "content_type": "table",
            "chunk_id":
                f"{source}_page{page}_table_0",
            "chunk_index": 0,
            "content_length":
                len(content),
            "content": content
        }
    ]


def chunk_text_content(
    doc,
    splitter
):

    content = doc.get(
        "content",
        ""
    ).strip()

    source = doc.get(
        "source",
        "unknown"
    )

    page = doc.get(
        "page",
        -1
    )

    heading = doc.get(
        "heading",
        ""
    )

    content_type = doc.get(
        "content_type",
        "text"
    )

    split_texts = splitter.split_text(
        content
    )

    chunks = []

    for i, chunk in enumerate(
        split_texts
    ):

        chunk = chunk.strip()

        if len(chunk) < MIN_CHUNK_SIZE:
            continue

        chunks.append(
            {
                "source": source,
                "page": page,
                "heading": heading,
                "content_type":
                    content_type,

                "chunk_id":
                    (
                        f"{source}"
                        f"_page{page}"
                        f"_{content_type}"
                        f"_{i}"
                    ),

                "chunk_index": i,

                "content_length":
                    len(chunk),

                "content": chunk
            }
        )

    return chunks


def chunk_documents(
    documents,
    chunk_size=1200,
    chunk_overlap=250
):

    splitter = (
        RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,

            chunk_overlap=
            chunk_overlap,

            separators=[
                "\n\n",
                "\n",
                ". ",
                " ",
                ""
            ],

            length_function=len
        )
    )

    chunks = []

    for doc in documents:

        content = doc.get(
            "content",
            ""
        ).strip()

        if not content:
            continue

        content_type = doc.get(
            "content_type",
            "text"
        )

        if content_type == "table":

            new_chunks = (
                chunk_table_content(
                    doc
                )
            )

        else:

            new_chunks = (
                chunk_text_content(
                    doc,
                    splitter
                )
            )

        chunks.extend(
            new_chunks
        )

    return chunks


from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)


MIN_CHUNK_SIZE = 100


def chunk_table_content(doc):

    content = doc.get(
        "content",
        ""
    ).strip()

    if len(content) < MIN_CHUNK_SIZE:
        return []

    source = doc.get(
        "source",
        "unknown"
    )

    page = doc.get(
        "page",
        -1
    )

    return [
        {
            "source": source,
            "page": page,
            "heading": doc.get(
                "heading",
                ""
            ),
            "content_type": "table",
            "chunk_id":
                f"{source}_page{page}_table_0",
            "chunk_index": 0,
            "content_length":
                len(content),
            "content": content
        }
    ]


def chunk_text_content(
    doc,
    splitter
):

    content = doc.get(
        "content",
        ""
    ).strip()

    source = doc.get(
        "source",
        "unknown"
    )

    page = doc.get(
        "page",
        -1
    )

    heading = doc.get(
        "heading",
        ""
    )

    content_type = doc.get(
        "content_type",
        "text"
    )

    split_texts = splitter.split_text(
        content
    )

    chunks = []

    for i, chunk in enumerate(
        split_texts
    ):

        chunk = chunk.strip()

        if len(chunk) < MIN_CHUNK_SIZE:
            continue

        chunks.append(
            {
                "source": source,
                "page": page,
                "heading": heading,
                "content_type":
                    content_type,

                "chunk_id":
                    (
                        f"{source}"
                        f"_page{page}"
                        f"_{content_type}"
                        f"_{i}"
                    ),

                "chunk_index": i,

                "content_length":
                    len(chunk),

                "content": chunk
            }
        )

    return chunks


def chunk_documents(
    documents,
    chunk_size=1200,
    chunk_overlap=250
):

    splitter = (
        RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,

            chunk_overlap=
            chunk_overlap,

            separators=[
                "\n\n",
                "\n",
                ". ",
                " ",
                ""
            ],

            length_function=len
        )
    )

    chunks = []

    for doc in documents:

        content = doc.get(
            "content",
            ""
        ).strip()

        if not content:
            continue

        content_type = doc.get(
            "content_type",
            "text"
        )

        if content_type == "table":

            new_chunks = (
                chunk_table_content(
                    doc
                )
            )

        else:

            new_chunks = (
                chunk_text_content(
                    doc,
                    splitter
                )
            )

        chunks.extend(
            new_chunks
        )

    return chunks