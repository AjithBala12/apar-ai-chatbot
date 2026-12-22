from app.core.config import DOCUMENTS_DIR


def load_chunks(path) -> list:
    """
    Split a text file into one chunk per '## ' section.
    """

    text = path.read_text(encoding="utf-8")

    header, *sections = text.split("\n## ")
    source = header.replace("Source:", "").strip()

    chunks = []

    for section in sections:
        title, _, body = section.partition("\n")

        chunks.append({
            "title": title.strip(),
            "text": f"{title.strip()}\n{body.strip()}",
            "source": source
        })

    return chunks


if __name__ == "__main__":
    chunks = load_chunks(DOCUMENTS_DIR / "company_info.txt")

    print(f"{len(chunks)} chunks")

    for chunk in chunks:
        print(f"- {chunk['title']} ({len(chunk['text'].split())} words)")