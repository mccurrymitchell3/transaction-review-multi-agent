from pydantic import BaseModel
from helper import log_node
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(
    model="gpt-4.1-mini"
)


class RouteDecision(BaseModel):
    route: str


def decision_node(state):

    prompt = f"""
    Decide whether this transaction
    requires:

    simple
    or
    deep

    investigation.

    Policies:

    {state['retrieved_docs']}
    """

    structured_llm = llm.with_structured_output(
        RouteDecision
    )

    result = structured_llm.invoke(prompt)
    output = {
        "route": result.route
    }

    log_node("decision", state, output)

    return output
