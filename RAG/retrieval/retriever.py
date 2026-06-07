from RAG.embeddings.embedding_model import model

from RAG.vectorstore.qdrant_store import (
    client,
    COLLECTION_NAME
)


def retrieve(question, top_k=5):

    retrieval_query = (
        f"Represent this sentence for searching relevant passages: "
        f"{question}"
    )

    query_embedding = model.encode(
        retrieval_query,
        normalize_embeddings=True
    )

    results = client.query_points(
        collection_name=COLLECTION_NAME,
        query=query_embedding.tolist(),
        limit=top_k
    )

    return results.points