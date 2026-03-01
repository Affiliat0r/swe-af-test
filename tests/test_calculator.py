"""Test suite for the calculator package."""

import pytest


def test_import_calculator():
    """Verify that the calculator module can be imported successfully."""
    import calculator
    assert calculator.__name__ == "calculator"
    assert calculator.__version__ == "1.0.0"
