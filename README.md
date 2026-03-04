# mcp-template

[![CI](https://github.com/cmudrc/mcp-template/actions/workflows/ci.yml/badge.svg)](https://github.com/cmudrc/mcp-template/actions/workflows/ci.yml)
[![Docs](https://github.com/cmudrc/mcp-template/actions/workflows/docs-pages.yml/badge.svg)](https://github.com/cmudrc/mcp-template/actions/workflows/docs-pages.yml)
[![Examples](https://github.com/cmudrc/mcp-template/actions/workflows/examples.yml/badge.svg)](https://github.com/cmudrc/mcp-template/actions/workflows/examples.yml)

`mcp-template` is a starter template for building deterministic MCP servers
with FastMCP. It mirrors the repository ergonomics used in
`drc-python-template` and `tigl-mcp`: strict quality gates, docs scaffolding,
examples, and a small but realistic server runtime.

## Overview

This template includes:

- A `src/`-layout MCP package with a direct FastMCP app surface
- A tiny, stateless algebra tool catalog you can replace quickly
- Sphinx docs (API/reference/examples) plus docs-consistency scripts
- Example scripts and smoke tests that exercise the server contract
- CI, docs-pages, and examples GitHub Actions workflows

## Quickstart

Requires Python 3.12+.

```bash
python3 -m venv .venv
source .venv/bin/activate
make dev
make test
make ci
```

Run the server over stdio:

```bash
mcp-template-server --transport stdio
```

Inspect HTTP launch configuration behavior without starting a server:

```bash
PYTHONPATH=src python3 examples/server/http_launch_config.py
```

## Tool Catalog In This Template

The default template ships with a small algebra toolset:

- `add`
- `subtract`
- `multiply`
- `divide`
- `average`

This intentionally low-complexity catalog is meant to be replaced with your
project's domain tools.

## Where To Customize

If you are building a new MCP server, start here:

1. Replace or extend tool logic in `src/mcp_template/tools.py`.
2. Keep each tool function pure and JSON-serializable.
3. Register new tools in `register_tools` using `@app.tool`.
4. Add/update one example under `examples/`.
5. Add/update tests under `tests/`.
6. Run `make ci`.

## Repository Shape

```text
.
├── .github
│   └── workflows
│       ├── ci.yml
│       ├── docs-pages.yml
│       └── examples.yml
├── .pre-commit-config.yaml
├── .python-version
├── AGENTS.md
├── CONTRIBUTING.md
├── LICENSE
├── Makefile
├── README.md
├── docs
│   ├── _static/custom.css
│   ├── api.rst
│   ├── conf.py
│   ├── examples
│   │   ├── generated_examples.rst
│   │   └── index.rst
│   ├── index.rst
│   ├── quickstart.rst
│   └── reference
│       ├── cli.rst
│       ├── extending.rst
│       ├── index.rst
│       └── tools.rst
├── examples
│   ├── README.md
│   ├── algebra/basic_operations.py
│   ├── client/tool_discovery.py
│   └── server/http_launch_config.py
├── pyproject.toml
├── scripts
│   ├── check_coverage_thresholds.py
│   ├── check_docs_consistency.py
│   └── generate_example_docs.py
├── src
│   └── mcp_template
│       ├── __init__.py
│       ├── __main__.py
│       ├── app.py
│       ├── errors.py
│       ├── main.py
│       ├── py.typed
│       └── tools.py
└── tests
    ├── test_cli.py
    ├── test_docs_structure.py
    ├── test_examples_smoke.py
    ├── test_packaging_metadata.py
    ├── test_tool_registration.py
    ├── test_tools_fastmcp.py
    └── test_tools_runtime.py
```

## Docs

Build docs locally with:

```bash
make docs
```

Docs output is written to `docs/_build/html/`.

## Contributing

See `CONTRIBUTING.md` for local workflow and quality checks.
