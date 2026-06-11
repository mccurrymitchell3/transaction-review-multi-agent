from langgraph.graph import StateGraph
from state import AgentState

from agents.decision import decision_node
from agents.deep_investigation import deep_investigation_node
from agents.planner import planner_node
from agents.researcher import researcher_node
from agents.risk import risk_node
from agents.reporter import report_node
from agents.tool_agent import tool_agent_node
from agents.human_review import human_review_node
from agents.evaluator import evaluation_node

def route_decision(state):

    if state["route"] == "deep":
        return "deep"

    return "risk"

builder = StateGraph(AgentState)

builder.add_node("planner", planner_node)
builder.add_node("researcher", researcher_node)
builder.add_node("risk", risk_node)
builder.add_node("reporter", report_node)
builder.add_node("decision", decision_node)
builder.add_node("deep", deep_investigation_node)
builder.add_node(
    "tools",
    tool_agent_node
)
builder.add_node(
    "human_review",
    human_review_node
)
builder.add_node(
    "evaluation",
    evaluation_node
)

builder.set_entry_point("planner")

builder.add_edge("planner", "researcher")
builder.add_edge("researcher", "decision")
builder.add_conditional_edges(
    "decision",
    route_decision,
    {
        "deep": "deep",
        "risk": "tools"
    }
)
builder.add_edge("deep", "tools")
builder.add_edge("tools", "risk")
builder.add_edge("risk", "human_review")
builder.add_edge("human_review", "reporter")
builder.add_edge(
    "reporter",
    "evaluation"
)

builder.set_finish_point("evaluation")

graph = builder.compile()
