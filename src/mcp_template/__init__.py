"""Starter Model Context Protocol server template."""

from mcp_template.app import app, build_app
from mcp_template.errors import MCPError
from mcp_template.tools import add, average, divide, multiply, register_tools, subtract

__all__ = [
    "MCPError",
    "add",
    "app",
    "average",
    "build_app",
    "divide",
    "multiply",
    "register_tools",
    "subtract",
]
