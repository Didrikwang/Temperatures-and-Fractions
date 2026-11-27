"""Fraction class representing rational numbers."""

import math


class Fraction:
    """Represents a fraction numerator/denominator with integer parts."""

    def __init__(self, numerator: int, denominator: int = 1) -> None:
        """
        Initialise the Fraction, reduced to lowest terms.

        Args:
            numerator: The numerator.
            denominator: The denominator, must be > 0 (default = 1).

        Raises:
            ValueError: If the denominator is not strictly positive.
        """
        if denominator <= 0:
            raise ValueError("Denominator must be strictly positive.")

        divisor = math.gcd(numerator, denominator)
        self._numerator = numerator // divisor
        self._denominator = denominator // divisor

    @property
    def numerator(self) -> int:
        """Read-only property for the numerator."""
        return self._numerator

    @property
    def denominator(self) -> int:
        """Read-only property for the denominator."""
        return self._denominator

    def __repr__(self) -> str:
        """Representation of the object, e.g. Fraction(3, 4)."""
        return f"Fraction({self._numerator}, {self._denominator})"

    def __str__(self) -> str:
        """String representation, e.g. 3/4."""
        return f"{self._numerator}/{self._denominator}"

    # Comparisons use cross-multiplication: a/b < c/d is the same as
    # a*d < c*b when both denominators are positive

    def __eq__(self, other: object) -> bool:
        """Check if two fractions are equal."""
        if not isinstance(other, Fraction):
            return NotImplemented
        return (
            self._numerator * other._denominator
            == other._numerator * self._denominator
        )

    def __ne__(self, other: object) -> bool:
        """Check if two fractions are not equal."""
        if not isinstance(other, Fraction):
            return NotImplemented
        return not self == other

    def __lt__(self, other: object) -> bool:
        """Check if self is smaller than other."""
        if not isinstance(other, Fraction):
            return NotImplemented
        return (
            self._numerator * other._denominator
            < other._numerator * self._denominator
        )

    def __le__(self, other: object) -> bool:
        """Check if self is smaller than or equal to other."""
        if not isinstance(other, Fraction):
            return NotImplemented
        return self < other or self == other

    def __gt__(self, other: object) -> bool:
        """Check if self is greater than other."""
        if not isinstance(other, Fraction):
            return NotImplemented
        return other < self

    def __ge__(self, other: object) -> bool:
        """Check if self is greater than or equal to other."""
        if not isinstance(other, Fraction):
            return NotImplemented
        return self > other or self == other

    def __add__(self, other: object) -> "Fraction":
        """Add two fractions."""
        if not isinstance(other, Fraction):
            return NotImplemented
        return Fraction(
            self._numerator * other._denominator
            + other._numerator * self._denominator,
            self._denominator * other._denominator,
        )

    def __sub__(self, other: object) -> "Fraction":
        """Subtract two fractions."""
        if not isinstance(other, Fraction):
            return NotImplemented
        return Fraction(
            self._numerator * other._denominator
            - other._numerator * self._denominator,
            self._denominator * other._denominator,
        )

    def __mul__(self, other: object) -> "Fraction":
        """Multiply two fractions."""
        if not isinstance(other, Fraction):
            return NotImplemented
        return Fraction(
            self._numerator * other._numerator,
            self._denominator * other._denominator,
        )

    def __truediv__(self, other: object) -> "Fraction":
        """
        Divide two fractions.

        Raises:
            ZeroDivisionError: If other is zero.
        """
        if not isinstance(other, Fraction):
            return NotImplemented
        if other._numerator == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        numerator = self._numerator * other._denominator
        denominator = self._denominator * other._numerator
        # Keep the denominator positive when dividing by a negative fraction
        if denominator < 0:
            numerator, denominator = -numerator, -denominator
        return Fraction(numerator, denominator)
