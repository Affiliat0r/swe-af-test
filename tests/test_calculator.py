"""Unit tests for calculator package and math operations."""

import pytest
from calculator.math_ops import add, subtract, multiply, divide, DivisionByZeroError
from calculator.cli import CLIError, parse_arguments, execute_operation, format_output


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


# ============================================================================
# CLI Tests: parse_arguments, execute_operation, format_output
# ============================================================================


class TestParseArguments:
    """Tests for the parse_arguments() function."""

    def test_parse_arguments_valid(self):
        """Verify: parse_arguments(['add', '2', '3']) returns ('add', 2.0, 3.0)"""
        command, num1, num2 = parse_arguments(["add", "2", "3"])
        assert command == "add"
        assert num1 == 2.0
        assert num2 == 3.0

    def test_parse_missing_command(self):
        """Verify: parse_arguments([]) raises CLIError with 'Missing required arguments'"""
        with pytest.raises(CLIError) as exc_info:
            parse_arguments([])
        assert exc_info.value.message == "Missing required arguments"

    def test_parse_unknown_command(self):
        """Verify: parse_arguments(['unknown', '5', '3']) raises CLIError with 'Unknown command'"""
        with pytest.raises(CLIError) as exc_info:
            parse_arguments(["unknown", "5", "3"])
        assert exc_info.value.message == "Unknown command"

    def test_parse_missing_operands(self):
        """Verify: parse_arguments(['add', '5']) raises CLIError with 'Missing required arguments'"""
        with pytest.raises(CLIError) as exc_info:
            parse_arguments(["add", "5"])
        assert exc_info.value.message == "Missing required arguments"

    def test_parse_invalid_first_operand(self):
        """Verify: parse_arguments(['add', 'abc', '5']) raises CLIError with 'Invalid numeric input'"""
        with pytest.raises(CLIError) as exc_info:
            parse_arguments(["add", "abc", "5"])
        assert exc_info.value.message == "Invalid numeric input"

    def test_parse_invalid_second_operand(self):
        """Verify: parse_arguments(['subtract', '5', 'a']) raises CLIError with 'Invalid numeric input'"""
        with pytest.raises(CLIError) as exc_info:
            parse_arguments(["subtract", "5", "a"])
        assert exc_info.value.message == "Invalid numeric input"

    def test_parse_with_floats(self):
        """Verify: parse_arguments handles float string inputs"""
        command, num1, num2 = parse_arguments(["multiply", "2.5", "4.0"])
        assert command == "multiply"
        assert num1 == 2.5
        assert num2 == 4.0

    def test_parse_with_negative_numbers(self):
        """Verify: parse_arguments handles negative number strings"""
        command, num1, num2 = parse_arguments(["subtract", "-5", "10"])
        assert command == "subtract"
        assert num1 == -5.0
        assert num2 == 10.0

    def test_parse_all_valid_commands(self):
        """Verify: parse_arguments accepts all four valid commands"""
        for cmd in ["add", "subtract", "multiply", "divide"]:
            command, num1, num2 = parse_arguments([cmd, "1", "2"])
            assert command == cmd


class TestExecuteOperation:
    """Tests for the execute_operation() function."""

    def test_execute_add(self):
        """Verify: execute_operation('add', 2.0, 3.0) returns 5.0"""
        result = execute_operation("add", 2.0, 3.0)
        assert result == 5.0

    def test_execute_subtract(self):
        """Verify: execute_operation('subtract', 10.0, 3.0) returns 7.0"""
        result = execute_operation("subtract", 10.0, 3.0)
        assert result == 7.0

    def test_execute_multiply(self):
        """Verify: execute_operation('multiply', 6.0, 7.0) returns 42.0"""
        result = execute_operation("multiply", 6.0, 7.0)
        assert result == 42.0

    def test_execute_divide(self):
        """Verify: execute_operation('divide', 10.0, 2.0) returns 5.0"""
        result = execute_operation("divide", 10.0, 2.0)
        assert result == 5.0

    def test_execute_divide_by_zero(self):
        """Verify: execute_operation('divide', 10.0, 0.0) raises DivisionByZeroError"""
        with pytest.raises(DivisionByZeroError):
            execute_operation("divide", 10.0, 0.0)


class TestFormatOutput:
    """Tests for the format_output() function."""

    def test_format_output_integer(self):
        """Verify: format_output(5.0) returns '5.0' (str representation)"""
        result = format_output(5.0)
        assert result == "5.0"

    def test_format_output_float(self):
        """Verify: format_output(3.3333333) returns string representation"""
        result = format_output(3.3333333)
        assert isinstance(result, str)
        # Verify it's a valid string representation of the float
        assert float(result) == pytest.approx(3.3333333, rel=1e-6)


# ============================================================================
# End-to-End Tests: CLI execution via subprocess
# ============================================================================

import subprocess
import sys


class TestE2ESuccess:
    """End-to-end tests for successful operations via subprocess."""

    def test_e2e_add(self):
        """Verify: python -m calculator add 2 3 outputs '5.0' or '5' with exit 0"""
        result = subprocess.run(
            [sys.executable, "-m", "calculator", "add", "2", "3"],
            capture_output=True,
            text=True,
        )
        assert result.returncode == 0
        assert "5" in result.stdout

    def test_e2e_subtract(self):
        """Verify: python -m calculator subtract 10 3 outputs '7.0' or '7' with exit 0"""
        result = subprocess.run(
            [sys.executable, "-m", "calculator", "subtract", "10", "3"],
            capture_output=True,
            text=True,
        )
        assert result.returncode == 0
        assert "7" in result.stdout

    def test_e2e_multiply(self):
        """Verify: python -m calculator multiply 6 7 outputs '42.0' or '42' with exit 0"""
        result = subprocess.run(
            [sys.executable, "-m", "calculator", "multiply", "6", "7"],
            capture_output=True,
            text=True,
        )
        assert result.returncode == 0
        assert "42" in result.stdout

    def test_e2e_divide(self):
        """Verify: python -m calculator divide 10 2 outputs '5.0' or '5' with exit 0"""
        result = subprocess.run(
            [sys.executable, "-m", "calculator", "divide", "10", "2"],
            capture_output=True,
            text=True,
        )
        assert result.returncode == 0
        assert "5" in result.stdout


class TestE2EErrors:
    """End-to-end tests for error cases via subprocess."""

    def test_e2e_missing_args(self):
        """Verify: python -m calculator add exits 1 with 'Missing required arguments' in stderr"""
        result = subprocess.run(
            [sys.executable, "-m", "calculator", "add"],
            capture_output=True,
            text=True,
        )
        assert result.returncode == 1
        assert "Missing required arguments" in result.stderr

    def test_e2e_invalid_input(self):
        """Verify: python -m calculator subtract 5 a exits 1 with 'Invalid numeric input' in stderr"""
        result = subprocess.run(
            [sys.executable, "-m", "calculator", "subtract", "5", "a"],
            capture_output=True,
            text=True,
        )
        assert result.returncode == 1
        assert "Invalid numeric input" in result.stderr

    def test_e2e_divide_by_zero(self):
        """Verify: python -m calculator divide 10 0 exits 1 with 'Cannot divide by zero' in stderr"""
        result = subprocess.run(
            [sys.executable, "-m", "calculator", "divide", "10", "0"],
            capture_output=True,
            text=True,
        )
        assert result.returncode == 1
        assert "Cannot divide by zero" in result.stderr

    def test_e2e_unknown_command(self):
        """Verify: python -m calculator unknown 5 3 exits 1 with 'Unknown command' in stderr"""
        result = subprocess.run(
            [sys.executable, "-m", "calculator", "unknown", "5", "3"],
            capture_output=True,
            text=True,
        )
        assert result.returncode == 1
        assert "Unknown command" in result.stderr
