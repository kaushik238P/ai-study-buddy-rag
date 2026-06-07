from RAG.ingestion.ingest_folder import (
    ingest_folder
)

from RAG.chunking.text_chunking import (
    chunk_documents
)

from RAG.embeddings.embedding_model import (
    create_embeddings
)

from RAG.vectorstore.qdrant_store import (
    create_collection
)

from RAG.vectorstore.upload_vectors import (
    upload_vectors
)


documents = ingest_folder(
    "data"
)

chunks = chunk_documents(
    documents
)

embeddings = create_embeddings(
    chunks
)

create_collection()

upload_vectors(
    chunks,
    embeddings
)