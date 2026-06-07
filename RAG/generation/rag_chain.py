from RAG.retrieval.retriever import (
    retrieve
)

from RAG.retrieval.context_expansion import (
    expand_context
)

from RAG.generation.context_builder import (
    build_context
)

from RAG.generation.groq_client import (
    generate_answer
)

DEBUG = False


def ask_question(question):

    retrieved_docs = retrieve(
        question,
        top_k=3
    )

    expanded_docs = expand_context(
        retrieved_docs[:2],
        window=1
    )

    if DEBUG:

        for doc in expanded_docs:

            print("\n")
            print("=" * 80)

            print(
                doc["source"],
                doc["page"]
            )

            print()

            print(
                doc["content"][:1000]
            )

    context = build_context(
        expanded_docs
    )

    answer = generate_answer(
        question,
        context
    )

    return {
        "answer": answer,
        "sources": expanded_docs
    }