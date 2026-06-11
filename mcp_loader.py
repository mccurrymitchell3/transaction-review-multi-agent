# mcp_loader.py
import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient


async def load_tools():
    client = MultiServerMCPClient(
        {
            "transaction_server": {
                "command": "python",
                "args": ["mcp_server.py"],
                "transport": "stdio",
            }
        }
    )

    return await client.get_tools()


def get_tools_sync():
    return asyncio.run(load_tools())
