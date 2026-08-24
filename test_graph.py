from src.graph.workflow import build_graph
from src.tools.vector_search import client


graph = build_graph()

result = graph.invoke(
    {
        "user_query": "My API says too many requests. What should I do?"
    }
)

answer = result["final_answer"]


print(f"Issue: {answer['issue']}\n")

print(f"Likely cause: {answer['likely_cause']}\n")

print("Recommended actions:")
for index, action in enumerate(answer["recommended_actions"], start=1):
    print(f"{index}. {action}")

print(f"\nConfidence: {answer['confidence']}")

print(
    f"Escalation needed: "
    f"{'Yes' if answer['escalation_needed'] else 'No'}"
)

client.close()