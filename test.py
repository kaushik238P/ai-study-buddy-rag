from RAG.generation.rag_chain import (
    ask_question
)

while True:

    question = input(
        "\nAsk a question: "
    )

    if question.lower() == "exit":
        break

    result = ask_question(
        question
    )

    print("\n")
    print("=" * 80)
    print("ANSWER")
    print("=" * 80)

    print(
        result["answer"]
    )