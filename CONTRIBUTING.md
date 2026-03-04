# Contributing to `mcp-template`

Thanks for improving the project.

## Development Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
make dev
```

The `dev` extra installs linting, formatting, typing, testing, docs, packaging,
and pre-commit tooling.

## Local Quality Checks

Run these before opening a pull request:

```bash
make fmt
make lint
make type
make test
make docs
```

Optional but recommended:

```bash
pre-commit install
pre-commit run --all-files
```

## Pull Request Guidelines

- Keep changes focused.
- Add or update tests for behavior changes.
- Update docs and examples when user-facing workflows change.
- Describe what changed and how you validated it.

## Code Style

- Python 3.12+ target.
- Ruff for formatting and linting.
- Mypy for static type checking.
- Pytest for tests.

## Template Scope

- The default runtime is intentionally deterministic and stateless.
- Replace `mcp_template.tools` with your domain logic once you create a
  concrete MCP server.
