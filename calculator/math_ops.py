"""Pure arithmetic operations module."""


class DivisionByZeroError(Exception):
    """Raised when attempting to divide by zero."""
    pass


def add(a: float, b: float) -> float:
    """
    Return the sum of a and b.

    Args:
        a: First operand (int or float)
        b: Second operand (int or float)

    Returns:
        Sum as float (a + b)

    Examples:
        add(2, 3) → 5 or 5.0
        add(-5.5, 3.2) → -2.3000... (float precision)
    """
    return a + b


def subtract(a: float, b: float) -> float:
    """
    Return a minus b.

    Args:
        a: Minuend (int or float)
        b: Subtrahend (int or float)

    Returns:
        Difference as float (a - b)

    Examples:
        subtract(10, 3) → 7 or 7.0
        subtract(5, 10) → -5 or -5.0
    """
    return a - b


def multiply(a: float, b: float) -> float:
    """
    Return the product of a and b.

    Args:
        a: First factor (int or float)
        b: Second factor (int or float)

    Returns:
        Product as float (a * b)

    Examples:
        multiply(6, 7) → 42 or 42.0
        multiply(5, 0) → 0 or 0.0
        multiply(2.5, 4) → 10 or 10.0
    """
    return a * b


def divide(a: float, b: float) -> float:
    """
    Return a divided by b.

    Args:
        a: Dividend (int or float)
        b: Divisor (int or float, must be non-zero)

    Returns:
        Quotient as float (a / b)

    Raises:
        DivisionByZeroError: If b equals 0.0

    Examples:
        divide(10, 2) → 5.0
        divide(10, 3) → 3.3333333... (float precision)
        divide(0, 5) → 0.0
        divide(10, 0) → raises DivisionByZeroError
    """
    if b == 0.0:
        raise DivisionByZeroError("Cannot divide by zero")
    return a / b
