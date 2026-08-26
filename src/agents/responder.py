from src.config import llm
from src.schemas.support import SupportResponse


structured_llm = llm.with_structured_output(SupportResponse)


def generate_response(state):
    diagnosis = state["diagnosis"]
    confidence = state["confidence"]
    context = state["retrieved_context"]
    conversation_history = state.get("conversation_history", [])

    context_text = "\n\n".join(context)

    history_text = "\n".join(
        f"{message['role']}: {message['content']}"
        for message in conversation_history
    )

    prompt = f"""
You are a technical support engineer.

Use the diagnosis, support knowledge, and conversation history
to provide a clear and practical response.

Conversation history:
{history_text if history_text else "No previous conversation."}

Diagnosis:
{diagnosis}

Diagnosis confidence:
{confidence}

Support knowledge:
{context_text}

Return:
- a short issue name
- the most likely cause
- clear recommended actions
- confidence between 0 and 1
- whether human escalation is needed

Rules:
- Focus on the user's current question.
- Use conversation history to understand what the user has already tried.
- Do not repeat any troubleshooting action the user clearly says they already completed.
- Recommend only the remaining relevant actions supported by the knowledge base.
- If all known actions have already been tried, set escalation_needed to true.
- Do not invent unsupported information.
- Keep the response concise and practical.
"""

    result = structured_llm.invoke(prompt)

    return {
        "final_answer": {
            "issue": result.issue,
            "likely_cause": result.likely_cause,
            "recommended_actions": result.recommended_actions,
            "confidence": result.confidence,
            "escalation_needed": result.escalation_needed,
        }
    }