from sentence_transformers import SentenceTransformer

from app.core.config import DOCUMENTS_DIR
from app.rag.chunker import load_chunks

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")


def embed(texts: list) -> list:
    """
    Turn a list of texts into a list of embeddings.
    """

    return model.encode(texts, normalize_embeddings=True).tolist()


if __name__ == "__main__":
    chunks = load_chunks(DOCUMENTS_DIR / "company_info.txt")
    vectors = embed([chunk["text"] for chunk in chunks])

    question = "Where is your India office?"
    question_vector = embed([question])[0]

    print(f"Each embedding has {len(question_vector)} numbers\n")

    results = []

    for chunk, vector in zip(chunks, vectors):
        score = sum(a * b for a, b in zip(question_vector, vector))
        results.append((score, chunk["title"]))

    for score, title in sorted(results, reverse=True):
        print(f"{score:.3f}  {title}")