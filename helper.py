import json
from datetime import datetime


def log_node(node_name, state, result):

    print(json.dumps({
        "node": node_name,
        "timestamp": str(datetime.utcnow()),
        "input": state,
        "output": result
    }, indent=2))
