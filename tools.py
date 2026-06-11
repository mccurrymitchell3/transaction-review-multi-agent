from langchain.tools import tool


@tool
def get_transaction(transaction_id: str):
    """
    Retrieve transaction information.
    """

    return {
        "transaction_id": transaction_id,
        "amount": 8500,
        "country": "Romania",
        "customer_age_days": 14
    }


@tool
def get_customer_profile(customer_id: str):
    """
    Retrieve customer profile.
    """

    return {
        "customer_id": customer_id,
        "account_age_days": 14,
        "prior_alerts": 4
    }
