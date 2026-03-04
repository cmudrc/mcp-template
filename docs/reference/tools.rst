Tool Catalog
============

The current tool catalog is registered by ``mcp_template.tools.register_tools``
onto the FastMCP app factory in ``mcp_template.app``.

Available tools
---------------

- ``add``
- ``subtract``
- ``multiply``
- ``divide``
- ``average``

All tools return JSON-serializable payloads suitable for MCP clients.

.. automodule:: mcp_template.tools
   :members:
