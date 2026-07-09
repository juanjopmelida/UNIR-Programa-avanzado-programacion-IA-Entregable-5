from ai_provider import create_embedding
from db import count_knowledge_chunks, create_table_if_not_exists, insert_knowledge_chunk
from settings import settings


INITIAL_KNOWLEDGE = [
    {
        "title": "Qué es RAG",
        "source": "material-docente-rag",
        "content": (
            "RAG significa Retrieval-Augmented Generation. Es una arquitectura en la que "
            "una aplicación recupera fragmentos relevantes desde una base de conocimiento "
            "externa y los usa como contexto para generar una respuesta trazable."
        ),
    },
    {
        "title": "Papel de Azure SQL",
        "source": "material-docente-azure-sql",
        "content": (
            "Azure SQL Database actúa como base de conocimiento persistente. En esta práctica "
            "almacena fragmentos con título, fuente, contenido y embeddings serializados."
        ),
    },
    {
        "title": "Papel de Docker",
        "source": "material-docente-docker",
        "content": (
            "Docker permite empaquetar la API FastAPI junto con sus dependencias, incluyendo "
            "Python, Uvicorn, pyodbc y el driver ODBC necesario para conectar con Azure SQL."
        ),
    },
    {
        "title": "Papel de Azure Container Registry",
        "source": "material-docente-acr",
        "content": (
            "Azure Container Registry almacena la imagen privada del agente RAG. Azure Container "
            "Apps descarga esa imagen para ejecutar la aplicación en la nube."
        ),
    },
    {
        "title": "Papel de Azure Container Apps",
        "source": "material-docente-aca",
        "content": (
            "Azure Container Apps ejecuta la API containerizada con HTTPS, ingress externo, "
            "variables de entorno, secretos y revisiones de despliegue."
        ),
    },
    {
        "title": "Papel de Azure DevOps",
        "source": "material-docente-devops",
        "content": (
            "Azure DevOps automatiza el flujo CI/CD: ejecuta pruebas, construye la imagen Docker, "
            "la publica en ACR y actualiza Azure Container Apps con la nueva versión."
        ),
    },
]


def main() -> None:
    create_table_if_not_exists()

    if count_knowledge_chunks() > 0:
        print("La base de conocimiento ya contiene datos. No se insertan duplicados.")
        return

    for item in INITIAL_KNOWLEDGE:
        embedding = create_embedding(item["content"])

        insert_knowledge_chunk(
            title=item["title"],
            source=item["source"],
            content=item["content"],
            embedding=embedding,
            embedding_model=settings.embedding_model,
        )

    print("Base de conocimiento inicial cargada correctamente.")


if __name__ == "__main__":
    main()