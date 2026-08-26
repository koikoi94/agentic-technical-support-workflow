from typing import TypedDict


class SupportState(TypedDict):
    user_query: str
    conversation_history: list[dict]
    intent: str
    retrieved_context: list[str]
    diagnosis: str
    confidence: float
    final_answer: str