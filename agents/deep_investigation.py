from tools import get_transaction
from helper import log_node


def deep_investigation_node(state):

    tx = get_transaction.invoke("TX123")

    tx["prior_alerts"] = 4

    output = {
        "transaction_data": str(tx)
    }

    log_node("deep_investigation", state, output)

    return output
