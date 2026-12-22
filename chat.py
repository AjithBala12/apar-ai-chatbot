from app.rag.pipeline import answer_question

history = []

print("APAR INNOSYS Assistant (type 'exit' to quit)")

while True:
    question = input("\nYou: ").strip()

    if not question:
        continue

    if question.lower() == "exit":
        break

    try:
        answer = answer_question(question, history=history[-6:])
    except RuntimeError as error:
        print(f"\nError: {error}")
        continue

    print(f"\nAssistant: {answer}")

    history.append({"role": "user", "content": question})
    history.append({"role": "assistant", "content": answer})