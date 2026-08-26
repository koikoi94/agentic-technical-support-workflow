from src.agents.issue_splitter import split_issues
from src.graph.workflow import build_graph


graph = build_graph()


def process_support_request(user_query: str):
    issues = split_issues(user_query)

    results = []

    for issue in issues:
        result = graph.invoke(
            {
                "user_query": issue
            }
        )

        results.append(
            {
                "original_issue": issue,
                "intent": result["intent"],
                "diagnosis": result["diagnosis"],
                "confidence": result["confidence"],
                "final_answer": result["final_answer"],
            }
        )

    return results