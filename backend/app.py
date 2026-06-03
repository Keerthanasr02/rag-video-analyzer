from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

from services.rag_service import (
    answer_question
)

from services.ingest_service import (
    ingest_video
)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    question: str


class IngestRequest(BaseModel):
    video_id: str
    url: str


@app.get("/")
def root():

    return {
        "message":
            "RAG Video Analyzer API"
    }


@app.post("/chat")
def chat(
    req: ChatRequest
):

    answer = answer_question(
        req.question
    )

    return {
        "answer": answer
    }


@app.post("/ingest")
def ingest(
    req: IngestRequest
):

    result = ingest_video(
        req.video_id,
        req.url
    )

    return {
        "message":
            "Video ingested successfully",

        "chunks":
            result["chunks"],

        "metadata":
            result["metadata"]
    }