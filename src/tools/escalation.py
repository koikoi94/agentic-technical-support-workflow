def escalate_issue(state):
    return {
        "final_answer": {
            "issue": "Unresolved technical issue",
            "likely_cause": (
                "The available support knowledge is not sufficient "
                "to diagnose this issue reliably."
            ),
            "recommended_actions": [
                "Escalate the case to a human support engineer.",
                "Provide additional logs, screenshots, or error details if available.",
            ],
            "confidence": state["confidence"],
            "escalation_needed": True,
        }
    }