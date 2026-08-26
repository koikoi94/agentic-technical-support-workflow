from src.graph.multi_issue_workflow import process_support_request
from src.tools.vector_search import client


query = (
    "My Bluetooth printer disconnects every few minutes. "
    "Also, my API says too many requests."
)

results = process_support_request(query)


for index, result in enumerate(results, start=1):
    answer = result["final_answer"]

    print(f"\n ISSUE {index} \n")

    print(f"Issue: {answer['issue']}\n")

    print(f"Likely cause: {answer['likely_cause']}\n")

    print("Recommended actions:")

    for action_index, action in enumerate(
        answer["recommended_actions"],
        start=1,
    ):
        print(f"{action_index}. {action}")

    print(f"\nConfidence: {answer['confidence']:.0%}")

    print(
        "Escalation needed: "
        f"{'Yes' if answer['escalation_needed'] else 'No'}"
    )


client.close()