from langchain_openai import ChatOpenAI
from mcp_loader import get_tools_sync
from helper import log_node

from tools import (
    get_transaction,
    get_customer_profile
)

llm = ChatOpenAI(
    model="gpt-4.1-mini"
)

# tools = [
#     get_transaction,
#     get_customer_profile
# ]
tools = get_tools_sync()

llm_with_tools = llm.bind_tools(tools)


def tool_agent_node(state):

    prompt = f"""
    Investigate transaction TX123.

    Determine which tools should be used.
    """

    response = llm_with_tools.invoke(prompt)

    tool_results = []

    for call in response.tool_calls:

        if call["name"] == "get_transaction":

            result = get_transaction.invoke(
                call["args"]
            )

        elif call["name"] == "get_customer_profile":

            result = get_customer_profile.invoke(
                call["args"]
            )

        else:
            continue

        tool_results.append(result)

    output = {
        "tool_results": str(tool_results)
    }

    log_node("tool_agent", state, output)

    return output
