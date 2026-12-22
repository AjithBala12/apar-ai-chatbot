from app.core.config import SYSTEM_PROMPT
from app.llm.ollama_client import generate_response
from app.rag.vector_store import search

# How much further than the best match a section may be and still be used
MAX_GAP = 0.15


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
        "The information above is verified and you should use it to answer. "
        "Use only the parts that answer the question. "
        "Copy addresses, emails and names exactly. "
        "Only if the answer is not there, say you don't have that information "
        "and suggest emailing info@aparinnosys.com."
    )

    return generate_response(question, system_prompt=system_prompt, history=history)