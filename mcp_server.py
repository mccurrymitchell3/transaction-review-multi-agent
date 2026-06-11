# mcp_server.py

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("TransactionServer")


@mcp.tool()
def get_transaction(transaction_id: str) -> dict:
    return {
        "transaction_id": transaction_id,
        "amount": 8500,
        "country": "Romania"
    }


@mcp.tool()
def get_customer_profile(customer_id: str) -> dict:
    return {
        "customer_id": customer_id,
        "prior_alerts": 4
    }


if __name__ == "__main__":
    mcp.run()
