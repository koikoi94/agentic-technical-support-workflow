from src.tools.vector_search import (
    build_vector_store,
    search_knowledge,
    client,
    COLLECTION_NAME,
)


def main():
    print("Building vector store...")

    build_vector_store()
    count = client.count(
        collection_name=COLLECTION_NAME,
        exact=True
    )

    print(f"Vectors stored in Qdrant: {count.count}")

    query = "My API says too many requests. What should I do?"

    print(f"\nQuery: {query}")
    print("\nSearching knowledge base...")

    results = search_knowledge(query)

    for index, document in enumerate(results, start=1):
        print(f"\n--- Result {index} ---")
        print(document.page_content)
        print(f"Source: {document.metadata.get('source')}")

    client.close()


if __name__ == "__main__":
    main()