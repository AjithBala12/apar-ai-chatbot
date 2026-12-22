import chromadb

from app.core.config import CHROMA_DIR, DOCUMENTS_DIR
from app.rag.chunker import load_chunks
from app.rag.embedder import embed

client = chromadb.PersistentClient(path=str(CHROMA_DIR))


def get_collection():
    return client.get_or_create_collection(
        name="apar_company",
        metadata={"hnsw:space": "cosine"}
    )


def build_index() -> int:
    """
    Store every chunk and its embedding in ChromaDB.
    """

    chunks = load_chunks(DOCUMENTS_DIR / "company_info.txt")
    collection = get_collection()

    old_ids = collection.get()["ids"]
    if old_ids:
        collection.delete(ids=old_ids)

    texts = [chunk["text"] for chunk in chunks]

    collection.add(
        ids=[f"chunk-{i}" for i in range(len(chunks))],
        documents=texts,
        embeddings=embed(texts),
        metadatas=[
            {"title": chunk["title"], "source": chunk["source"]}
            for chunk in chunks
        ]
    )

    return len(chunks)


def search(question: str, top_k: int = 3) -> list:
    """
    Return the chunks closest in meaning to the question.
    """

    results = get_collection().query(
        query_embeddings=embed([question]),
        n_results=top_k
    )

    return [
        {"title": meta["title"], "text": text, "distance": distance}
        for meta, text, distance in zip(
            results["metadatas"][0],
            results["documents"][0],
            results["distances"][0]
        )
    ]


if __name__ == "__main__":
    print(f"Stored {build_index()} chunks\n")

    for result in search("Do you offer cyber security?"):
        print(f"{result['distance']:.3f}  {result['title']}")