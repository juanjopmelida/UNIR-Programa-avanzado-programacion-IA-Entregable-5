import hashlib

import numpy as np

from settings import settings


def demo_embedding(text: str, dimensions: int = 128) -> list[float]:
    """Create a deterministic vector to test RAG without external cost."""
    digest = hashlib.sha256(text.encode("utf-8")).digest()
    values: list[float] = []

    while len(values) < dimensions:
        for byte in digest:
            values.append((byte / 255.0) - 0.5)

            if len(values) == dimensions:
                break

        digest = hashlib.sha256(digest).digest()

    vector = np.array(values, dtype=float)
    norm = np.linalg.norm(vector)

    return (vector / norm).tolist() if norm else vector.tolist()


def create_embedding(text: str) -> list[float]:
    if settings.llm_provider == "openai":
        from openai import OpenAI

        client = OpenAI(api_key=settings.openai_api_key)
        response = client.embeddings.create(
            model=settings.embedding_model,
            input=text,
        )

        return response.data[0].embedding

    return demo_embedding(text)


def generate_demo_answer(question: str, contexts: list[dict]) -> str:
    if not contexts:
        return (
            "No se ha encontrado conocimiento suficiente en la base de datos "
            "para responder con fuentes."
        )

    titles = ", ".join(context["title"] for context in contexts)

    return (
        f"Respuesta generada en modo demo para la pregunta: '{question}'. "
        f"La respuesta se basa en los fragmentos recuperados desde Azure SQL: {titles}. "
        "En una configuración productiva, estos fragmentos se enviarían como contexto "
        "a un modelo LLM real."
    )