from typing import Literal

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from app.core.config import BASE_DIR
from app.rag.pipeline import answer_question

app = FastAPI(title="APAR INNOSYS Assistant")


class Message(BaseModel):
    role: Literal["user", "assistant"]
    content: str


class ChatRequest(BaseModel):
    question: str
    history: list[Message] = []


@app.post("/chat")
def chat(request: ChatRequest):
    question = request.question.strip()

    if not question:
        raise HTTPException(status_code=400, detail="Question is empty.")

    history = [message.model_dump() for message in request.history[-6:]]

    try:
        answer = answer_question(question, history=history)
    except RuntimeError as error:
        raise HTTPException(status_code=503, detail=str(error))

    return {"answer": answer}


# Keep this last, so it does not take over the /chat address
app.mount("/", StaticFiles(directory=BASE_DIR / "frontend", html=True))