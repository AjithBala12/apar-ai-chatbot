from app.core.config import SYSTEM_PROMPT
from app.llm.ollama_client import generate_response
from app.rag.vector_store import search

# How much further than the best match a section may be and still be used
MAX_GAP = 0.15

OFF_TOPIC_REPLY = "I can only help with questions about APAR INNOSYS."


def answer_question(question: str, history: list | None = None) -> str:
    """
    Answer a question using the most relevant company information.
    """

    # Follow-ups like "and the other one?" need the previous question to make sense
    previous = [m["content"] for m in history or [] if m["role"] == "user"]
    search_query = " ".join(previous[-1:] + [question])

    results = search(search_query)
    best = results[0]["distance"]
    results = [r for r in results if r["distance"] <= best + MAX_GAP]

    context = "\n\n".join(result["text"] for result in results)

    print("[Sources:", ", ".join(result["title"] for result in results), "]")

    system_prompt = (
        f"{SYSTEM_PROMPT}\n\n"
        "VERIFIED COMPANY INFORMATION:\n"
        f"{context}\n\n"
        "Rules:\n"
        "1. Use the verified information above to answer. "
        "Copy addresses, emails and names exactly.\n"
        "2. If the question is about APAR INNOSYS but the answer is not above, "
        "say you don't have that information and suggest emailing "
        "info@aparinnosys.com.\n"
        "3. If the question is about anything else, such as sport, poems or "
        f"general knowledge, reply only with: {OFF_TOPIC_REPLY} "
        "Never offer to help with other topics.\n"
        "4. When you can answer, do not add disclaimers."
    )

    return generate_response(question, system_prompt=system_prompt, history=history)
