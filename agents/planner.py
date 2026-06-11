from langchain_openai import ChatOpenAI
from helper import log_node

llm = ChatOpenAI(model="gpt-4.1-mini")


def planner_node(state):
    prompt = f"""
    Create a short investigation plan.

    User Request:
    {state['query']}
    """

    response = llm.invoke(prompt)

    output = {
        "plan": response.content
    }

    log_node("planner", state, output)

    return output
