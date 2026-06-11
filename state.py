from typing import TypedDict
from uuid import UUID


class AgentState(TypedDict):
    run_id: UUID

    query: str

    plan: str

    retrieved_docs: str

    transaction_data: str

    risk_assessment: str

    route: str

    tool_results: str

    human_approved: bool

    report: str

    evaluation: str
