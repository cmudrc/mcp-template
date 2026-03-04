"""Run deterministic algebra tool calls against the in-process FastMCP app."""

from __future__ import annotations

import asyncio
import json

from fastmcp.client import Client

from mcp_template.app import build_app


async def _main() -> None:
    """Execute a small algebra workflow and print a stable JSON payload."""
    app = build_app()

    async with Client(app) as client:
        add_result = await client.call_tool("add", {"left": 7, "right": 5})
        multiply_result = await client.call_tool("multiply", {"left": 3, "right": 4})
        average_result = await client.call_tool("average", {"values": [2, 4, 6, 8]})

    payload = {
        "sum": add_result.data["result"],
        "product": multiply_result.data["result"],
        "average": average_result.data["result"],
    }
    print(json.dumps(payload, indent=2, sort_keys=True))


if __name__ == "__main__":
    asyncio.run(_main())
