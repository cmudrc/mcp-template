"""Algebra tools and FastMCP registration.

This module is the main extension point for new template users.
Start with the pure helper functions (`add`, `multiply`, etc.) and then register
matching MCP tools inside `register_tools`.
"""

from __future__ import annotations

from collections.abc import Sequence

from fastmcp import FastMCP

from mcp_template.errors import raise_mcp_error


def _require_non_empty(values: Sequence[float]) -> None:
    """Require at least one numeric value."""
    if not values:
        raise_mcp_error("InvalidInput", "values must contain at least one number")


def add(left: float, right: float) -> dict[str, float]:
    """Return `left + right`."""
    return {"result": left + right}


def subtract(left: float, right: float) -> dict[str, float]:
    """Return `left - right`."""
    return {"result": left - right}


def multiply(left: float, right: float) -> dict[str, float]:
    """Return `left * right`."""
    return {"result": left * right}


def divide(left: float, right: float) -> dict[str, float]:
    """Return `left / right`.

    Raises:
        MCPError: If `right` is zero.

    """
    if right == 0:
        raise_mcp_error("MathError", "Division by zero is not allowed")
    return {"result": left / right}


def average(values: Sequence[float]) -> dict[str, float]:
    """Return the arithmetic mean of `values`."""
    _require_non_empty(values)
    return {"result": sum(values) / float(len(values))}


def register_tools(app: FastMCP) -> None:
    """Register the default algebra toolset onto a FastMCP app."""

    @app.tool(name="add", description="Add two numbers.")
    def _add_tool(left: float, right: float) -> dict[str, float]:
        return add(left=left, right=right)

    @app.tool(name="subtract", description="Subtract two numbers.")
    def _subtract_tool(left: float, right: float) -> dict[str, float]:
        return subtract(left=left, right=right)

    @app.tool(name="multiply", description="Multiply two numbers.")
    def _multiply_tool(left: float, right: float) -> dict[str, float]:
        return multiply(left=left, right=right)

    @app.tool(name="divide", description="Divide two numbers.")
    def _divide_tool(left: float, right: float) -> dict[str, float]:
        return divide(left=left, right=right)

    @app.tool(name="average", description="Compute the arithmetic mean of a number list.")
    def _average_tool(values: list[float]) -> dict[str, float]:
        return average(values=values)
