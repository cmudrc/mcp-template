"""Entry point for the template FastMCP server."""

from __future__ import annotations

import argparse
from collections.abc import Sequence
from typing import Any

from mcp_template.app import app


def build_parser() -> argparse.ArgumentParser:
    """Create the argument parser for the FastMCP server CLI."""
    parser = argparse.ArgumentParser(description="Template MCP server")
    parser.add_argument(
        "--transport",
        choices=("stdio", "http", "sse", "streamable-http"),
        default="stdio",
        help=(
            "Transport for serving MCP (stdio for CLI integration, HTTP for "
            "websocket/SSE endpoints)."
        ),
    )
    parser.add_argument(
        "--host",
        default="0.0.0.0",
        help="Host to bind for HTTP-compatible transports (default: 0.0.0.0)",
    )
    parser.add_argument(
        "--port",
        type=int,
        default=8000,
        help="Port to bind for HTTP-compatible transports (default: 8000)",
    )
    parser.add_argument(
        "--path",
        help=("Path to mount the HTTP endpoint (defaults to FastMCP's protocol-specific path)."),
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Start the FastMCP server with the configured transport."""
    parser = build_parser()
    args = parser.parse_args(argv)

    transport_kwargs: dict[str, Any] = {}
    if args.transport in {"http", "sse", "streamable-http"}:
        transport_kwargs["host"] = args.host
        transport_kwargs["port"] = args.port
        if args.path is not None:
            transport_kwargs["path"] = args.path

    app.run(transport=args.transport, **transport_kwargs)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
