from pathlib import Path

from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams



load_dotenv()


COLLECTION_NAME = "support_knowledge"
QDRANT_PATH = "./data/qdrant_db"


embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small"
)


client = QdrantClient(
    path=QDRANT_PATH
)


def load_knowledge_base():
    file_path = Path(
        "data/knowledge_base/support_articles.txt"
    )

    text = file_path.read_text(
        encoding="utf-8"
    )

    sections = [
        section.strip()
        for section in text.split("\n\n")
        if section.strip()
    ]

    documents = [
        Document(
            page_content=section,
            metadata={
                "source": "support_articles.txt"
            },
        )
        for section in sections
    ]

    return documents


def build_vector_store():
    if client.collection_exists(COLLECTION_NAME):
        client.delete_collection(
            collection_name=COLLECTION_NAME
        )

    client.create_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=VectorParams(
            size=1536,
            distance=Distance.COSINE,
        ),
    )

    vector_store = QdrantVectorStore(
        client=client,
        collection_name=COLLECTION_NAME,
        embedding=embeddings,
    )

    documents = load_knowledge_base()

    print(f"Documents loaded: {len(documents)}")

    for index, document in enumerate(documents, start=1):
        print(f"{index}: {document.page_content[:50]}")

    vector_store.add_documents(documents)

    return vector_store


def search_knowledge(query: str, k: int = 2):
    vector_store = QdrantVectorStore(
        client=client,
        collection_name=COLLECTION_NAME,
        embedding=embeddings,
    )

    results = vector_store.similarity_search(
        query=query,
        k=k,
    )

    return results