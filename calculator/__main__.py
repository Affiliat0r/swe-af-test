"""Main entry point for the calculator application."""

import sys
from typing import Optional, List

from calculator.cli import parse_arguments, execute_operation, format_output, CLIError
from calculator.math_ops import DivisionByZeroError


def main(args: Optional[List[str]] = None) -> int:
    """
    Main entry point for the calculator application.

    Args:
        args: Command-line arguments (defaults to sys.argv[1:])
              Omit to use actual CLI arguments.
              Pass list for testing: main(['add', '2', '3'])

    Returns:
        Exit code: 0 on success, 1 on any error

    Behavior:
        1. Parse arguments via parse_arguments()
        2. Execute operation via execute_operation()
        3. Format result via format_output()
        4. Print result to stdout
        5. Return exit code 0

        On CLIError (bad arguments, unknown command):
        - Print error message to stderr in format: "Error: {message}"
        - Return exit code 1

        On DivisionByZeroError:
        - Print error message to stderr: "Error: Cannot divide by zero"
        - Return exit code 1

        On any other exception:
        - Print generic error to stderr
        - Return exit code 1
    """
    try:
        if args is None:
            args = sys.argv[1:]

        # Parse arguments
        command, num1, num2 = parse_arguments(args)

        # Execute operation
        result = execute_operation(command, num1, num2)

        # Format and print result
        output = format_output(result)
        print(output)

        return 0

    except CLIError as e:
        # CLI validation errors (missing args, unknown command, invalid input)
        print(f"Error: {e.message}", file=sys.stderr)
        return 1

    except DivisionByZeroError:
        # Division by zero error
        print("Error: Cannot divide by zero", file=sys.stderr)
        return 1

    except Exception as e:
        # Catch any other unexpected exceptions
        print(f"Error: {e}", file=sys.stderr)
        return 1


if __name__ == '__main__':
    exit_code = main()
    sys.exit(exit_code)
