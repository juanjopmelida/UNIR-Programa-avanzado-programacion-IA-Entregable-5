import numpy as np

from ai_provider import create_embedding, generate_demo_answer
from db import get_knowledge_chunks
from settings import settings


def cosine_similarity(vector_a: list[float], vector_b: list[float]) -> float:
    a = np.array(vector_a, dtype=float)
    b = np.array(vector_b, dtype=float)

    denominator = np.linalg.norm(a) * np.linalg.norm(b)

    if denominator == 0:
        return 0.0

    return float(np.dot(a, b) / denominator)


def retrieve_context(question: str) -> list[dict]:
    question_embedding = create_embedding(question)
    chunks = get_knowledge_chunks()

    scored_chunks = []

    for chunk in chunks:
        score = cosine_similarity(question_embedding, chunk["embedding"])

        scored_chunks.append(
            {
                "id": chunk["id"],
                "title": chunk["title"],
                "source": chunk["source"],
                "content": chunk["content"],
                "score": score,
            }
        )

    scored_chunks.sort(key=lambda item: item["score"], reverse=True)

    return scored_chunks[: settings.top_k]


def ask_agent(question: str) -> dict:
    chunks = retrieve_context(question)
    answer = generate_demo_answer(question, chunks)

    return {
        "question": question,
        "answer": answer,
        "sources": [
            {
                "title": chunk["title"],
                "source": chunk["source"],
                "score": round(chunk["score"], 3),
            }
            for chunk in chunks
        ],
    }