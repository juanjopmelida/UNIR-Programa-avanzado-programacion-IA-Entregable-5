from fastapi import FastAPI
from pydantic import BaseModel

from agent import ask_agent
from ai_provider import create_embedding
from db import count_knowledge_chunks, get_connection, get_knowledge_chunks, insert_knowledge_chunk
from settings import settings


app = FastAPI(title=settings.app_name)


class AskRequest(BaseModel):
    question: str


class IngestRequest(BaseModel):
    title: str
    source: str
    content: str


@app.get("/")
def root():
    return {
        "app": settings.app_name,
        "environment": settings.app_env,
        "routes": ["/health", "/knowledge", "/ask", "/ingest", "/docs"],
    }


@app.get("/health")
def health():
    try:
        conn = get_connection()
        conn.close()

        return {
            "status": "ok",
            "database": "connected",
            "knowledge_chunks": count_knowledge_chunks(),
        }

    except Exception as error:
        return {
            "status": "error",
            "database": "not connected",
            "detail": str(error),
        }


@app.get("/knowledge")
def knowledge():
    chunks = get_knowledge_chunks()

    return [
        {
            "id": chunk["id"],
            "title": chunk["title"],
            "source": chunk["source"],
            "created_at": chunk["created_at"],
        }
        for chunk in chunks
    ]


@app.post("/ask")
def ask(request: AskRequest):
    return ask_agent(request.question)


@app.post("/ingest")
def ingest(request: IngestRequest):
    embedding = create_embedding(request.content)

    insert_knowledge_chunk(
        title=request.title,
        source=request.source,
        content=request.content,
        embedding=embedding,
        embedding_model=settings.embedding_model,
    )

    return {
        "status": "inserted",
        "title": request.title,
        "source": request.source,
    }