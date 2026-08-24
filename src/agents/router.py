from src.config import llm


def route_intent(state):
    user_query = state["user_query"]

    prompt = f"""
You are an intent classifier for a technical support system.

Classify the user's request into exactly one of these categories:

- technical_issue
- account_issue
- billing_issue
- general_question

User query:
{user_query}

Return only the category name.
"""

    response = llm.invoke(prompt)

    intent = response.content.strip()

    return {
        "intent": intent
    }