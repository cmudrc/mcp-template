"""FastMCP integration coverage for the deterministic algebra runtime."""

from __future__ import annotations

import pytest

from mcp_template.app import build_app

fastmcp_client = pytest.importorskip("fastmcp.client")
Client = fastmcp_client.Client


@pytest.mark.anyio()
async def test_fastmcp_server_supports_tool_discovery() -> None:
    """The FastMCP surface exposes the current template tool catalog."""
    app = build_app()

    async with Client(app) as client:
        tools = await client.list_tools()
        tool_names = {tool.name for tool in tools}

        assert "add" in tool_names
        assert "average" in tool_names


@pytest.mark.anyio()
async def test_fastmcp_round_trip_math_workflow() -> None:
    """FastMCP clients can execute the default algebra workflow."""
    app = build_app()

    async with Client(app) as client:
        add_result = await client.call_tool("add", {"left": 9, "right": 3})
        multiply_result = await client.call_tool("multiply", {"left": 4, "right": 5})
        average_result = await client.call_tool("average", {"values": [1, 2, 3, 4]})

    assert add_result.data["result"] == 12
    assert multiply_result.data["result"] == 20
    assert average_result.data["result"] == 2.5


@pytest.mark.anyio()
async def test_fastmcp_propagates_structured_errors() -> None:
    """Structured tool errors remain visible through the FastMCP client surface."""
    app = build_app()

    async with Client(app) as client:
        result = await client.call_tool(
            "divide",
            {"left": 3, "right": 0},
            raise_on_error=False,
        )

    assert result.is_error is True
    assert "Division by zero" in result.content[0].text
