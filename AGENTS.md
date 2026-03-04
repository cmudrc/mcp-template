# AGENTS.md

## Purpose

This repository is a reusable Python 3.12+ template for deterministic MCP
servers built with FastMCP. Keep changes focused, preserve stable tool
contracts, and prefer deterministic behavior in tests and examples.

## Setup

- Create and activate a virtual environment:
  - `python3 -m venv .venv`
  - `source .venv/bin/activate`
- The reproducible interpreter target lives in `.python-version` (`3.12.12`).
- Install local tooling with `make dev`.

## Testing And Validation

Use the smallest useful check while iterating, then run the full gate before
merging.

- Fast local loop:
  - `make fmt`
  - `make lint`
  - `make type`
  - `make test`
- If docs changed:
  - `make docs-check`
  - `make docs`
- If examples changed:
  - `make examples-test`
- Pre-merge baseline:
  - `make ci`
- Pre-publish baseline:
  - `make release-check`

## Public Vs Private Boundaries

- The supported public surface is what is re-exported from
  `src/mcp_template/__init__.py`.
- The MCP tool contract is defined by `register_tools()` in
  `src/mcp_template/tools.py`.
- Keep domain-specific logic in `src/mcp_template/tools.py` and avoid hidden
  side-effects in transport wiring.

## Behavioral Guardrails

- Keep tests deterministic and offline by default.
- Update tests, docs, and examples alongside tool-catalog changes.
- Keep the template easy to fork: small defaults beat over-engineered
  abstractions.

## Keep This File Up To Date

Update this file whenever setup commands, quality gates, package exports, or
runtime expectations change.
