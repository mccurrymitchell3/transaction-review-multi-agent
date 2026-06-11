from helper import log_node

def human_review_node(state):

    print("\n=== HUMAN REVIEW ===")

    print(state["risk_assessment"])

    approval = input(
        "\nApprove recommendation? (y/n): "
    )

    output = {
        "human_approved":
            approval.lower() == "y"
    }

    log_node("human_review", state, output)

    return output
