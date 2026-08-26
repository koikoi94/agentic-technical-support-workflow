from src.config import llm
from src.schemas.issues import IssueList


structured_llm = llm.with_structured_output(IssueList)


def split_issues(user_query: str) -> list[str]:
    prompt = f"""
You are an issue extraction system for technical support.

Analyze the user's message and identify every distinct support issue.

Rules:
- Separate unrelated problems into different issues.
- Do not invent issues.
- Keep each issue concise but preserve the user's meaning.
- If there is only one issue, return a list containing one item.

User message:
{user_query}
"""

    result = structured_llm.invoke(prompt)

    return result.issues