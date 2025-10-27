"""A simple module for demonstration purposes.

This file contains two basic mathematical functions. It is provided as an
example input for the AI Unit Test Generator. You can run the generator
against this file to see how the tool produces PyTest test cases and
reasoning.
"""


def add(a: int | float, b: int | float) -> int | float:
    """Return the sum of ``a`` and ``b``."""
    return a + b


def multiply(a: int | float, b: int | float) -> int | float:
    """Return the product of ``a`` and ``b``."""
    return a * b