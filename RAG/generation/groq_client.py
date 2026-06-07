import os

from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv(
        "GROQ_API_KEY"
    )
)

MODEL_NAME = (
    "llama-3.3-70b-versatile"
)


def generate_answer(
    question,
    context
):

    prompt = f"""
You are an AI Study Assistant.

Use ONLY the provided context.

Instructions:

- Extract ALL relevant information.
- Do not summarize unless asked.
- Preserve bullet points.
- Preserve company names.
- If the answer contains a list, return the complete list.
- If information spans multiple chunks, combine them.

Context:
{context}

Question:
{question}
"""

    response = client.chat.completions.create(
        model=MODEL_NAME,

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],

        temperature=0.2
    )

    return (
        response
        .choices[0]
        .message
        .content
    )