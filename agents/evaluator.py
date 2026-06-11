from langchain_openai import ChatOpenAI
from helper import log_node

llm = ChatOpenAI(
    model="gpt-4.1-mini"
)


def evaluation_node(state):

    prompt = f"""
    Evaluate the report.

    Report:

    {state['report']}

    Retrieved Policies:

    {state['retrieved_docs']}

    Tool Results:

    {state['tool_results']}

    Determine:

    1. Did the report cite evidence?

    2. Did it use retrieved
       information?

    3. Is the recommendation
       justified?

    Provide evaluation.
    """

    response = llm.invoke(prompt)

    output = {
        "evaluation": response.content
    }

    log_node("evaluation", state, output)

    return output
