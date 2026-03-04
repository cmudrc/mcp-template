"""End-to-end coverage for deterministic algebra helper functions."""

from __future__ import annotations

import pytest

from mcp_template.errors import MCPError
from mcp_template.tools import add, average, divide, multiply, subtract


def test_basic_binary_operations() -> None:
    """Addition, subtraction, multiplication, and division return expected values."""
    assert add(left=3, right=2)["result"] == 5
    assert subtract(left=3, right=2)["result"] == 1
    assert multiply(left=3, right=2)["result"] == 6
    assert divide(left=10, right=2)["result"] == 5


def test_average_of_values() -> None:
    """Average computes an arithmetic mean for non-empty values."""
    result = average(values=[2, 4, 6, 8])
    assert result["result"] == 5.0


def test_divide_by_zero_raises_structured_error() -> None:
    """Division by zero raises an MCPError with a stable error type."""
    with pytest.raises(MCPError) as error_info:
        divide(left=1, right=0)

    assert error_info.value.error["error"]["type"] == "MathError"


def test_average_requires_values() -> None:
    """Average rejects empty value lists."""
    with pytest.raises(MCPError) as error_info:
        average(values=[])

    assert error_info.value.error["error"]["type"] == "InvalidInput"
