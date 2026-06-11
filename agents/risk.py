from langchain_openai import ChatOpenAI
from helper import log_node

llm = ChatOpenAI(
    model="gpt-4.1-mini"
)


def risk_node(state):

    prompt = f"""
    Policies:

    {state['retrieved_docs']}

    Tool Results:

    {state['tool_results']}

    Assign a risk score
    and recommendation.
    """

    response = llm.invoke(prompt)

    output = {
        "risk_assessment": response.content
    }

    log_node("risk", state, output)

    return output
