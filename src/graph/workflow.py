from langgraph.graph import StateGraph, START, END

from src.graph.state import SupportState
from src.graph.routing import route_by_confidence

from src.agents.router import route_intent
from src.agents.retriever import retrieve_context
from src.agents.diagnostician import diagnose_issue
from src.agents.responder import generate_response

from src.tools.escalation import escalate_issue


def build_graph():
    graph = StateGraph(SupportState)

    graph.add_node("router", route_intent)
    graph.add_node("retriever", retrieve_context)
    graph.add_node("diagnostician", diagnose_issue)
    graph.add_node("responder", generate_response)
    graph.add_node("escalation", escalate_issue)

    graph.add_edge(START, "router")
    graph.add_edge("router", "retriever")
    graph.add_edge("retriever", "diagnostician")

    graph.add_conditional_edges(
        "diagnostician",
        route_by_confidence,
        {
            "responder": "responder",
            "escalation": "escalation",
        },
    )

    graph.add_edge("responder", END)
    graph.add_edge("escalation", END)

    return graph.compile()