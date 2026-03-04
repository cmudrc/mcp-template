"""Contract tests for tool registration and error surfaces."""

from __future__ import annotations

import pytest

from mcp_template.app import build_app
from mcp_template.errors import MCPError
from mcp_template.tools import divide

fastmcp_client = pytest.importorskip("fastmcp.client")
Client = fastmcp_client.Client


@pytest.mark.anyio()
async def test_build_app_registers_expected_template_toolset() -> None:
    """The server exposes the deterministic algebra tool catalog."""
    app = build_app()

    async with Client(app) as client:
        tools = await client.list_tools()

    assert {tool.name for tool in tools} == {
        "add",
        "subtract",
        "multiply",
        "divide",
        "average",
    }


@pytest.mark.anyio()
async def test_tool_rejects_extra_parameters() -> None:
    """Tool call validation rejects unexpected parameters."""
    app = build_app()

    async with Client(app) as client:
        result = await client.call_tool(
            "add",
            {
                "left": 3,
                "right": 2,
                "unexpected": True,
            },
            raise_on_error=False,
        )

    assert result.is_error is True


def test_divide_by_zero_uses_structured_mcp_errors() -> None:
    """Runtime math errors preserve structured MCP payloads."""
    with pytest.raises(MCPError) as error_info:
        divide(left=10, right=0)

    assert error_info.value.error["error"]["type"] == "MathError"
    assert error_info.value.error["error"]["message"] == "Division by zero is not allowed"
