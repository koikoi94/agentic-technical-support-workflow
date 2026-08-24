from src.config import llm
from src.schemas.support import SupportResponse


structured_llm = llm.with_structured_output(SupportResponse)


def generate_response(state):
    diagnosis = state["diagnosis"]
    confidence = state["confidence"]
    context = state["retrieved_context"]

    context_text = "\n\n".join(context)

    prompt = f"""
You are a technical support engineer.

Use only the diagnosis and support knowledge provided below.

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

Keep the response concise and practical.
Do not invent unsupported information.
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