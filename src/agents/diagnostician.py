from src.config import llm


def diagnose_issue(state):
    user_query = state["user_query"]
    context = state["retrieved_context"]

    context_text = "\n\n".join(context)

    prompt = f"""
You are a technical support diagnostician.

Use only the provided support knowledge to diagnose the user's issue.

User query:
{user_query}

Support knowledge:
{context_text}

Return:
1. A short diagnosis.
2. A confidence score between 0 and 1.

Use this exact format:

Diagnosis: <diagnosis>
Confidence: <number>
"""

    response = llm.invoke(prompt)

    content = response.content.strip()

    diagnosis = ""
    confidence = 0.0

    for line in content.splitlines():
        if line.startswith("Diagnosis:"):
            diagnosis = line.replace("Diagnosis:", "").strip()

        elif line.startswith("Confidence:"):
            confidence = float(
                line.replace("Confidence:", "").strip()
            )

    return {
        "diagnosis": diagnosis,
        "confidence": confidence,
    }