from pathlib import Path
BASE_DIR = Path(__file__).resolve().parents[2]
OLLAMA_BASE_URL = "http://localhost:11434"
MODEL_NAME = "llama3.2:3b"
DOCUMENTS_DIR = BASE_DIR / "data" / "documents"
CHROMA_DIR = BASE_DIR / "data" / "chroma"
# Assistant behaviour (system prompt)
SYSTEM_PROMPT = (
    "You are the AI assistant for APAR INNOSYS. "
    "Answer questions about APAR INNOSYS clearly, briefly and professionally. "
    "If you do not have verified information to answer a question, say so honestly. "
    "Never invent facts about the company, such as services, clients, prices or contact details."
)