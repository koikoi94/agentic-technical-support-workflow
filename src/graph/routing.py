def route_by_confidence(state):
    confidence = state["confidence"]

    if confidence >= 0.75:
        return "responder"

    return "escalation"