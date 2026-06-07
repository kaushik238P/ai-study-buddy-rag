from qdrant_client import (
    QdrantClient
)

from qdrant_client.models import (
    Distance,
    VectorParams
)


COLLECTION_NAME = "study_buddy"


client = QdrantClient(
    path="qdrant_db"
)


def create_collection():

    collections = (
        client.get_collections()
    )

    existing = [
        collection.name
        for collection
        in collections.collections
    ]

    if COLLECTION_NAME in existing:

        print(
            "Collection already exists"
        )

        return

    client.create_collection(
        collection_name=
            COLLECTION_NAME,

        vectors_config=
            VectorParams(
                size=768,
                distance=
                Distance.COSINE
            )
    )

    print(
        "Collection Created"
    )