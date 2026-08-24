def escalate_issue(state):
    return {
        "final_answer": (
            "I could not diagnose this issue with enough confidence. "
            "The case should be escalated to a human support engineer."
        )
    }