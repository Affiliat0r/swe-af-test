"""Unit tests for calculator package and math operations."""

import pytest
from calculator.math_ops import add, subtract, multiply, divide, DivisionByZeroError


def test_import_calculator():
    """Verify that the calculator module can be imported successfully."""
    import calculator
    assert calculator.__name__ == "calculator"
    assert calculator.__version__ == "1.0.0"


class TestAddition:
    """Tests for the add() function."""

    def test_add_integers(self):
        """Verify: add(2, 3) returns 5 (or 5.0)"""
        assert add(2, 3) == 5

    def test_add_floats(self):
        """Verify: add(-5.5, 3.2) returns approximately -2.3"""
        result = add(-5.5, 3.2)
        assert result == pytest.approx(-2.3, rel=1e-9)

    def test_add_mixed_types(self):
        """Verify: add(2, 3.5) returns 5.5"""
        assert add(2, 3.5) == 5.5

    def test_add_negative_numbers(self):
        """Verify: add(-2, -3) returns -5"""
        assert add(-2, -3) == -5


class TestSubtraction:
    """Tests for the subtract() function."""

    def test_subtract_integers(self):
        """Verify: subtract(10, 3) returns 7 (or 7.0)"""
        assert subtract(10, 3) == 7

    def test_subtract_negative_result(self):
        """Verify: subtract(5, 10) returns -5 (or -5.0)"""
        assert subtract(5, 10) == -5

    def test_subtract_floats(self):
        """Verify: subtract with float values"""
        result = subtract(10.5, 3.2)
        assert result == pytest.approx(7.3, rel=1e-9)

    def test_subtract_mixed_types(self):
        """Verify: subtract(10, 3.5) returns 6.5"""
        assert subtract(10, 3.5) == 6.5


class TestMultiplication:
    """Tests for the multiply() function."""

    def test_multiply_integers(self):
        """Verify: multiply(6, 7) returns 42 (or 42.0)"""
        assert multiply(6, 7) == 42

    def test_multiply_by_zero(self):
        """Verify: multiply(5, 0) returns 0 (or 0.0)"""
        assert multiply(5, 0) == 0

    def test_multiply_floats(self):
        """Verify: multiply(2.5, 4) returns 10 (or 10.0)"""
        result = multiply(2.5, 4)
        assert result == pytest.approx(10.0, rel=1e-9)

    def test_multiply_mixed_types(self):
        """Verify: multiply(3, 2.5) returns 7.5"""
        assert multiply(3, 2.5) == 7.5

    def test_multiply_negative_numbers(self):
        """Verify: multiply(-3, -4) returns 12"""
        assert multiply(-3, -4) == 12


class TestDivision:
    """Tests for the divide() function."""

    def test_divide_integers(self):
        """Verify: divide(10, 2) returns 5.0"""
        assert divide(10, 2) == 5.0

    def test_divide_floats(self):
        """Verify: divide(10, 3) returns approximately 3.3333..."""
        result = divide(10, 3)
        assert result == pytest.approx(3.333333, rel=1e-4)

    def test_divide_zero_dividend(self):
        """Verify: divide(0, 5) returns 0.0 (zero dividend is valid)"""
        assert divide(0, 5) == 0.0

    def test_divide_mixed_types(self):
        """Verify: divide(10.0, 2) returns 5.0"""
        assert divide(10.0, 2) == 5.0

    def test_divide_by_zero(self):
        """Verify: divide(10, 0) raises DivisionByZeroError"""
        with pytest.raises(DivisionByZeroError):
            divide(10, 0)

    def test_divide_by_zero_exact(self):
        """Verify: divide(0, 0) also raises DivisionByZeroError"""
        with pytest.raises(DivisionByZeroError):
            divide(0, 0)

    def test_divide_negative_divisor(self):
        """Verify: divide(10, -2) returns -5.0"""
        assert divide(10, -2) == -5.0

    def test_divide_float_result(self):
        """Verify: divide(1, 3) returns approximately 0.3333..."""
        result = divide(1, 3)
        assert result == pytest.approx(0.333333, rel=1e-4)


class TestDivisionByZeroError:
    """Tests for DivisionByZeroError exception."""

    def test_exception_is_exception(self):
        """Verify: DivisionByZeroError inherits from Exception"""
        assert issubclass(DivisionByZeroError, Exception)

    def test_exception_can_be_raised(self):
        """Verify: DivisionByZeroError can be instantiated and raised"""
        with pytest.raises(DivisionByZeroError):
            raise DivisionByZeroError("Test message")

    def test_exception_message(self):
        """Verify: DivisionByZeroError stores message correctly"""
        try:
            divide(10, 0)
        except DivisionByZeroError as e:
            assert "Cannot divide by zero" in str(e)
