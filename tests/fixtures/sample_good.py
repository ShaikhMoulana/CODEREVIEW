"""
Sample good Python code — used as a test fixture.
"""
import logging
from typing import Optional

logger = logging.getLogger(__name__)


def calculate_average(numbers: list[float]) -> Optional[float]:
    """Calculate the average of a list of numbers.

    Args:
        numbers: A list of numeric values.

    Returns:
        The average, or None if the list is empty.
    """
    if not numbers:
        logger.warning("Received empty list for average calculation.")
        return None
    return sum(numbers) / len(numbers)


def greet(name: str) -> str:
    """Return a greeting string for the given name."""
    if not name.strip():
        raise ValueError("Name cannot be empty.")
    return f"Hello, {name}!"
