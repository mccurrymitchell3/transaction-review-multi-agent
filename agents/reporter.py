from langchain_openai import ChatOpenAI
from helper import log_node

llm = ChatOpenAI(model="gpt-4.1-mini")


def report_node(state):

    prompt = f"""
    Create a final report.

    Policies:
    {state['retrieved_docs']}

    Tool Results:
    {state['tool_results']}

    Risk:
    {state['risk_assessment']}

    Human Approved:
    {state['human_approved']}
    """

    response = llm.invoke(prompt)

    output = {
        "report": response.content
    }

    log_node("reporter", state, output)

    return output
