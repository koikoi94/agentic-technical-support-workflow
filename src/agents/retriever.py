from src.tools.vector_search import search_knowledge


def retrieve_context(state):
    user_query = state["user_query"]
    conversation_history = state.get("conversation_history", [])

    history_text = "\n".join(
        f"{message['role']}: {message['content']}"
        for message in conversation_history
    )

    if history_text:
        search_query = (
            f"Previous conversation:\n{history_text}\n\n"
            f"Current follow-up:\n{user_query}"
        )
    else:
        search_query = user_query

    results = search_knowledge(
        query=search_query,
        k=2,
    )

    context = [
        document.page_content
        for document in results
    ]

    return {
        "retrieved_context": context
    }