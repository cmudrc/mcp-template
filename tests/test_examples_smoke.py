"""Deterministic example smoke tests."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]

pytestmark = pytest.mark.examples_smoke


def _run_example(relative_path: str) -> subprocess.CompletedProcess[str]:
    """Execute an example script from the repository root."""
    env = dict(os.environ)
    env["PYTHONPATH"] = str(REPO_ROOT / "src")
    return subprocess.run(
        [sys.executable, relative_path],
        cwd=REPO_ROOT,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )


def test_tool_discovery_example_runs() -> None:
    """The in-process tool discovery example lists the registered tools."""
    completed = _run_example("examples/client/tool_discovery.py")
    assert completed.returncode == 0, completed.stderr

    payload = json.loads(completed.stdout)
    assert payload["tool_count"] >= 5
    assert "add" in payload["tool_names"]


def test_basic_operations_example_runs() -> None:
    """The algebra example returns stable deterministic results."""
    completed = _run_example("examples/algebra/basic_operations.py")
    assert completed.returncode == 0, completed.stderr

    payload = json.loads(completed.stdout)
    assert payload["sum"] == 12
    assert payload["product"] == 12
    assert payload["average"] == 5


@pytest.mark.examples_full
def test_http_launch_config_example_runs() -> None:
    """The launch-config example captures deterministic HTTP parser output."""
    completed = _run_example("examples/server/http_launch_config.py")
    assert completed.returncode == 0, completed.stderr

    payload = json.loads(completed.stdout)
    assert payload["transport"] == "http"
    assert payload["path"] == "/mcp"
