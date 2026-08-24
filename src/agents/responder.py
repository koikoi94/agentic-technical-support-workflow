from src.config import llm


def generate_response(state):
    diagnosis = state["diagnosis"]
    context = state["retrieved_context"]

    context_text = "\n\n".join(context)

    prompt = f"""
You are a technical support engineer.

Use the diagnosis and support knowledge below to give the user
a short, practical solution.

Diagnosis:
{diagnosis}

Support knowledge:
{context_text}

Give clear troubleshooting steps.
Do not invent information that is not supported by the knowledge base.
"""

    response = llm.invoke(prompt)

    return {
        "final_answer": response.content.strip()
    }