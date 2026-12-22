from pypdf import PdfReader

from app.core.config import DOCUMENTS_DIR


def extract_pdf_text(path) -> str:
    """
    Return the text of every page in a PDF.
    """

    reader = PdfReader(path)

    return "\n\n".join(page.extract_text() for page in reader.pages)


if __name__ == "__main__":
    text = extract_pdf_text(DOCUMENTS_DIR / "brochure.pdf")

    output_file = DOCUMENTS_DIR / "brochure_raw.txt"
    output_file.write_text(text, encoding="utf-8")

    print(f"Saved {len(text)} characters to {output_file}")
    