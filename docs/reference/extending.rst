Extending The Template
======================

This template is intentionally small so you can replace the example algebra
behavior with your domain logic.

Recommended workflow
--------------------

1. Start in ``src/mcp_template/tools.py``.
2. Keep each business function pure and JSON-serializable.
3. Register each function in ``register_tools`` with ``@app.tool``.
4. Add or update one example script under ``examples/``.
5. Add or update tests under ``tests/``.
6. Run ``make ci``.

Design notes
------------

- Keep tool function signatures explicit so FastMCP can derive input schemas.
- Use ``MCPError`` payloads for stable, machine-readable runtime failures.
- Keep examples deterministic and offline so CI remains stable.
