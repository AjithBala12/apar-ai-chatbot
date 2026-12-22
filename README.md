# APAR INNOSYS Assistant (prototype)

A local chatbot that answers from public company information. No paid APIs.

## Setup
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    ollama pull llama3.2:3b
    python -m app.rag.vector_store

## Run
    uvicorn app.api.main:app
Then open http://127.0.0.1:8000

## How it works
Question -> search company information (ChromaDB) -> Llama 3.2 answers from it.

## Update the information
Edit data/documents/company_info.txt, then run python -m app.rag.vector_store

## Limitations
Small local model, so answers can be wrong. Information comes from the public website.
Built with Llama.
