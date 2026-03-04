"""FastMCP app factory and default app instance."""

from __future__ import annotations

from fastmcp import FastMCP

from mcp_template.tools import register_tools


def build_app() -> FastMCP:
    """Build a FastMCP app with the default algebra tools registered."""
    app = FastMCP(
        name="mcp-template-server",
        instructions=(
            "A minimal MCP starter server with deterministic algebra tools. "
            "Use it as a base and replace tools.py with your domain tools."
        ),
    )
    register_tools(app=app)
    return app


# Module-level app for CLI imports and in-process client tests.
app = build_app()
