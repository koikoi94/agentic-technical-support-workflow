from src.tools.vector_search import search_knowledge


def retrieve_context(state):
    user_query = state["user_query"]

    results = search_knowledge(
        query=user_query,
        k=2,
    )

    context = [
        document.page_content
        for document in results
    ]

    return {
        "retrieved_context": context
    }