"""Fraction class representing rational numbers."""

from __future__ import annotations
from typing import TypeGuard
import math


class Fraction:
    """
    Represents a fraction numerator/denominator with integer parts.

    The fraction is always stored in lowest terms with a strictly positive
    denominator, so Fraction(2, -4) is stored as -1/2. Every rational number
    then has exactly one representation, which keeps equality, hashing and
    printing simple.
    """

    def __init__(self, numerator: int, denominator: int = 1) -> None:
        """
        Initialise the Fraction.

        Args:
            numerator: The numerator.
            denominator: The denominator, must be non-zero (default = 1).
                A negative sign is moved to the numerator.

        Raises:
            TypeError: If numerator or denominator is not an int.
            ZeroDivisionError: If denominator is 0.
        """
        if not self._is_int(numerator) or not self._is_int(denominator):
            raise TypeError("Numerator and denominator must be int.")
        if denominator == 0:
            raise ZeroDivisionError("Denominator cannot be zero.")

        if denominator < 0:
            numerator, denominator = -numerator, -denominator

        common_divisor = math.gcd(numerator, denominator)
        self._numerator = numerator // common_divisor
        self._denominator = denominator // common_divisor

    @classmethod
    def from_string(cls, text: str) -> Fraction:
        """
        Create a Fraction from a string such as "3/4" or "5".

        Args:
            text: A fraction written as "numerator/denominator" or an int.

        Returns:
            A new Fraction instance.

        Raises:
            ValueError: If the text cannot be parsed as a fraction.
            ZeroDivisionError: If the denominator is 0.
        """
    
        numerator_str, separator, denominator_str = text.strip().partition("/")
        if not separator:
            return cls(int(numerator_str))
        return cls(int(numerator_str), int(denominator_str))

    @property
    def numerator(self) -> int:
        """Read-only property for the numerator (in lowest terms)."""
        return self._numerator

    @property
    def denominator(self) -> int:
        """Read-only property for the denominator (always > 0)."""
        return self._denominator

    def __repr__(self) -> str:
        """Unambiguous representation, e.g. Fraction(3, 4)."""
        return f"Fraction({self._numerator}, {self._denominator})"

    def __str__(self) -> str:
        """Human-readable representation, e.g. 3/4 (or 2 if whole)."""
        if self._denominator == 1:
            return str(self._numerator)
        return f"{self._numerator}/{self._denominator}"

    # Comparisons use cross-multiplication: since both denominators are
    # positive, a/b < c/d is the same as a*d < c*b. This keeps everything
    # in integers and avoids floating-point errors.

    def __eq__(self, other: object) -> bool:
        """Return True if both fractions represent the same number."""
        other = self._to_fraction(other)
        if other is None:
            return NotImplemented
        return (
            self._numerator == other._numerator
            and self._denominator == other._denominator
        )

    def __ne__(self, other: object) -> bool:
        """Return True if the fractions represent different numbers."""
        other = self._to_fraction(other)
        if other is None:
            return NotImplemented
        return not self == other

    def __lt__(self, other: object) -> bool:
        """Return True if self is smaller than other."""
        other = self._to_fraction(other)
        if other is None:
            return NotImplemented
        left, right = self._cross_terms(other)
        return left < right

    def __le__(self, other: object) -> bool:
        """Return True if self is smaller than or equal to other."""
        other = self._to_fraction(other)
        if other is None:
            return NotImplemented
        left, right = self._cross_terms(other)
        return left <= right

    def __gt__(self, other: object) -> bool:
        """Return True if self is greater than other."""
        other = self._to_fraction(other)
        if other is None:
            return NotImplemented
        left, right = self._cross_terms(other)
        return left > right

    def __ge__(self, other: object) -> bool:
        """Return True if self is greater than or equal to other."""
        other = self._to_fraction(other)
        if other is None:
            return NotImplemented
        left, right = self._cross_terms(other)
        return left >= right

    def __add__(self, other: object) -> Fraction:
        """Return self + other as a new Fraction."""
        other = self._to_fraction(other)
        if other is None:
            return NotImplemented
        left, right = self._cross_terms(other)
        return Fraction(left + right, self._denominator * other._denominator)

    def __sub__(self, other: object) -> Fraction:
        """Return self - other as a new Fraction."""
        other = self._to_fraction(other)
        if other is None:
            return NotImplemented
        left, right = self._cross_terms(other)
        return Fraction(left - right, self._denominator * other._denominator)

    def __mul__(self, other: object) -> Fraction:
        """Return self * other as a new Fraction."""
        other = self._to_fraction(other)
        if other is None:
            return NotImplemented
        return Fraction(
            self._numerator * other._numerator,
            self._denominator * other._denominator,
        )

    def __truediv__(self, other: object) -> Fraction:
        """
        Return self / other as a new Fraction.

        Raises:
            ZeroDivisionError: If other is zero.
        """
        other = self._to_fraction(other)
        if other is None:
            return NotImplemented
        if other._numerator == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return Fraction(
            self._numerator * other._denominator,
            self._denominator * other._numerator,
        )

    # Reflected versions, used when the int is on the left: 1 + Fraction(1, 2)

    def __radd__(self, other: object) -> Fraction:
        """Return other + self as a new Fraction."""
        return self + other

    def __rsub__(self, other: object) -> Fraction:
        """Return other - self as a new Fraction."""
        other = self._to_fraction(other)
        if other is None:
            return NotImplemented
        return other - self

    def __rmul__(self, other: object) -> Fraction:
        """Return other * self as a new Fraction."""
        return self * other

    def __rtruediv__(self, other: object) -> Fraction:
        """Return other / self as a new Fraction."""
        other = self._to_fraction(other)
        if other is None:
            return NotImplemented
        return other / self

    def __neg__(self) -> Fraction:
        """Return -self as a new Fraction."""
        return Fraction(-self._numerator, self._denominator)

    def __abs__(self) -> Fraction:
        """Return the absolute value as a new Fraction."""
        return Fraction(abs(self._numerator), self._denominator)

    def __float__(self) -> float:
        """Return the fraction as a float."""
        return self._numerator / self._denominator

    def __bool__(self) -> bool:
        """Return False only if the fraction equals zero."""
        return self._numerator != 0

    def __hash__(self) -> int:
        """Return a hash so equal fractions (and ints) hash the same."""
        if self._denominator == 1:
            return hash(self._numerator)
        return hash((self._numerator, self._denominator))

    def _cross_terms(self, other: Fraction) -> tuple[int, int]:
        """Return (a*d, c*b) for self = a/b and other = c/d."""
        return (
            self._numerator * other._denominator,
            other._numerator * self._denominator,
        )

    @staticmethod
    def _is_int(number: object) -> TypeGuard[int]:
        """Return True if number is an int (bool is not accepted)."""
        return isinstance(number, int) and not isinstance(number, bool)

    @classmethod
    def _to_fraction(cls, other: object) -> Fraction | None:
        """Return other as a Fraction if it is a Fraction or int, else None."""
        if isinstance(other, Fraction):
            return other
        if cls._is_int(other):
            return cls(other)
        return None
