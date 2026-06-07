from qdrant_client.models import (
    Filter,
    FieldCondition,
    MatchValue
)

from RAG.vectorstore.qdrant_store import (
    client,
    COLLECTION_NAME
)


def expand_context(
    retrieved_chunks,
    window=1
):

    expanded_context = []

    seen_chunks = set()

    for result in retrieved_chunks:

        payload = result.payload

        source = payload["source"]
        page = payload["page"]
        chunk_index = payload["chunk_index"]

        start_index = max(
            0,
            chunk_index - window
        )

        end_index = (
            chunk_index + window
        )

        for idx in range(
            start_index,
            end_index + 1
        ):

            points, _ = client.scroll(
                collection_name=COLLECTION_NAME,

                scroll_filter=Filter(
                    must=[

                        FieldCondition(
                            key="source",
                            match=MatchValue(
                                value=source
                            )
                        ),

                        FieldCondition(
                            key="page",
                            match=MatchValue(
                                value=page
                            )
                        ),

                        FieldCondition(
                            key="chunk_index",
                            match=MatchValue(
                                value=idx
                            )
                        )

                    ]
                ),

                limit=1
            )

            if not points:
                continue

            point = points[0]

            chunk_id = point.payload[
                "chunk_id"
            ]

            if chunk_id in seen_chunks:
                continue

            seen_chunks.add(
                chunk_id
            )

            expanded_context.append(
                point.payload
            )

    expanded_context.sort(
        key=lambda x: (
            x["source"],
            x["page"],
            x["chunk_index"]
        )
    )

    return expanded_context