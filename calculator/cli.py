"""CLI interface for calculator: argument parsing, operation dispatch, and output formatting."""

from typing import List, Tuple
from calculator import math_ops


class CLIError(Exception):
    """Raised for CLI-related errors (validation, missing args, unknown command)."""

    def __init__(self, message: str):
        self.message = message
        super().__init__(message)


def parse_arguments(args: List[str]) -> Tuple[str, float, float]:
    """
    Parse command-line arguments into operation and operands.

    Validates in order:
    1. At least 1 argument provided (command)
    2. Command is one of: 'add', 'subtract', 'multiply', 'divide'
    3. At least 3 arguments total (command + 2 operands)
    4. Both operands parse as valid floats

    Args:
        args: List of command-line arguments (excluding program name)
              Example: ['add', '2', '3']

    Returns:
        Tuple of (operation: str, num1: float, num2: float)
        Example: ('add', 2.0, 3.0)

    Raises:
        CLIError: On any validation failure with message:
            - "Missing required arguments" (if len(args) < 1 or len(args) < 3)
            - "Unknown command" (if command not in valid list)
            - "Invalid numeric input" (if operands cannot parse as float)
    """
    # Check: at least 1 argument (command)
    if len(args) < 1:
        raise CLIError("Missing required arguments")

    command = args[0]

    # Check: command is valid
    valid_commands = ["add", "subtract", "multiply", "divide"]
    if command not in valid_commands:
        raise CLIError("Unknown command")

    # Check: at least 3 arguments total (command + 2 operands)
    if len(args) < 3:
        raise CLIError("Missing required arguments")

    # Parse operands as floats
    try:
        num1 = float(args[1])
        num2 = float(args[2])
    except ValueError:
        raise CLIError("Invalid numeric input")

    return (command, num1, num2)


def execute_operation(operation: str, num1: float, num2: float) -> float:
    """
    Execute arithmetic operation on two operands.

    Args:
        operation: One of ['add', 'subtract', 'multiply', 'divide']
        num1: First operand (float)
        num2: Second operand (float)

    Returns:
        Result of operation as float

    Raises:
        DivisionByZeroError: If operation is 'divide' and num2 == 0
        ValueError: If operation is unknown (defensive; should not happen if parse_arguments validates)

    Examples:
        execute_operation('add', 2.0, 3.0) → 5.0
        execute_operation('divide', 10.0, 0.0) → raises DivisionByZeroError
    """
    operation_map = {
        "add": math_ops.add,
        "subtract": math_ops.subtract,
        "multiply": math_ops.multiply,
        "divide": math_ops.divide,
    }

    if operation not in operation_map:
        raise ValueError(f"Unknown operation: {operation}")

    func = operation_map[operation]
    return func(num1, num2)


def format_output(result: float) -> str:
    """
    Format numeric result for console output.

    Args:
        result: The numeric result from an operation (float)

    Returns:
        String representation via str(result)

    Examples:
        format_output(5.0) → '5.0'
        format_output(3.3333333) → '3.3333333'
    """
    return str(result)
