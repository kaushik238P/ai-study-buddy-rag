def build_prompt(
    question,
    context_chunks
):

    context_parts = []

    for chunk in context_chunks:

        context_parts.append(
            f"""
SOURCE: {chunk['source']}
PAGE: {chunk['page']}

{chunk['content']}
"""
        )

    context = "\n\n".join(
        context_parts
    )

    prompt = f"""
You are AI Study Buddy.

Answer ONLY using the provided context.

If the answer cannot be found in the context,
reply:

I could not find the answer in the provided documents.

When possible:
- Give a complete answer
- Use bullet points
- Mention source pages when relevant

CONTEXT:
{context}

QUESTION:
{question}

ANSWER:
"""

    return prompt.strip()