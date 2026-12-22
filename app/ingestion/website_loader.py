import requests
from bs4 import BeautifulSoup

from app.core.config import DOCUMENTS_DIR

WEBSITE_URL = "https://www.aparinnosys.com/"


def extract_website_text(url: str) -> str:
    """
    Download a web page and return its readable text.
    """

    response = requests.get(url, timeout=30)
    response.raise_for_status()

    soup = BeautifulSoup(response.content, "html.parser")

    for tag in soup(["script", "style", "noscript"]):
        tag.decompose()

    return soup.get_text(separator="\n", strip=True)


if __name__ == "__main__":
    text = extract_website_text(WEBSITE_URL)

    DOCUMENTS_DIR.mkdir(parents=True, exist_ok=True)
    output_file = DOCUMENTS_DIR / "website_raw.txt"
    output_file.write_text(f"Source: {WEBSITE_URL}\n\n{text}", encoding="utf-8")

    print(f"Saved {len(text)} characters to {output_file}")