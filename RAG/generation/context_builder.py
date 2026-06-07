def build_context(
    retrieved_docs
):

    context = ""

    for doc in retrieved_docs:

        context += (
            f"Source: {doc['source']}\n"
        )

        context += (
            f"Page: {doc['page']}\n\n"
        )

        context += (
            doc["content"]
        )

        context += "\n\n"

        context += (
            "-" * 80
        )

        context += "\n\n"

    return context