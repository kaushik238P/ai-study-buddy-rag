from qdrant_client.models import (
    PointStruct
)

from RAG.vectorstore.qdrant_store import (
    client,
    COLLECTION_NAME
)


def upload_vectors(
    chunks,
    embeddings
):

    points = []

    for idx, (
        chunk,
        embedding
    ) in enumerate(
        zip(
            chunks,
            embeddings
        )
    ):

        points.append(

            PointStruct(

                id=idx,

                vector=
                    embedding.tolist(),

                payload={

                    "source":
                        chunk["source"],

                    "page":
                        chunk["page"],

                    "content_type":
                        chunk[
                            "content_type"
                        ],

                    "chunk_id":
                        chunk[
                            "chunk_id"
                        ],

                    "chunk_index":
                        chunk[
                            "chunk_index"
                        ],

                    "content":
                        chunk[
                            "content"
                        ]
                }
            )
        )

    client.upsert(
        collection_name=
            COLLECTION_NAME,

        points=points
    )

    print(
        f"Stored "
        f"{len(points)} vectors"
    )