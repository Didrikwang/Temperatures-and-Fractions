"""Tests for the Fraction class."""

import pytest

from fraction import Fraction


# Initialiser


def test_init() -> None:
    """Numerator and denominator are stored."""
    f = Fraction(3, 4)
    assert f.numerator == 3
    assert f.denominator == 4


def test_init_reduces() -> None:
    """The fraction is reduced to lowest terms."""
    f = Fraction(2, 4)
    assert f.numerator == 1
    assert f.denominator == 2


@pytest.mark.parametrize("denominator", [0, -2])
def test_init_invalid_denominator(denominator: int) -> None:
    """A denominator that is not strictly positive raises ValueError."""
    with pytest.raises(ValueError):
        Fraction(1, denominator)


def test_read_only_attributes() -> None:
    """numerator and denominator cannot be changed."""
    f = Fraction(1, 2)
    with pytest.raises(AttributeError):
        f.numerator = 5


# Comparisons


def test_eq() -> None:
    """Fractions with the same value are equal."""
    assert Fraction(1, 2) == Fraction(2, 4)
    assert (Fraction(1, 2) == 0.5) is False


def test_ne() -> None:
    """Fractions with different values are not equal."""
    assert Fraction(1, 2) != Fraction(1, 3)


def test_lt() -> None:
    """< works for positive and negative fractions."""
    assert Fraction(1, 3) < Fraction(1, 2)
    assert Fraction(-1, 2) < Fraction(1, 3)


def test_le() -> None:
    """<= is True for smaller and equal fractions."""
    assert Fraction(1, 3) <= Fraction(1, 2)
    assert Fraction(1, 2) <= Fraction(2, 4)


def test_gt() -> None:
    """> works for positive and negative fractions."""
    assert Fraction(3, 4) > Fraction(2, 3)
    assert Fraction(1, 3) > Fraction(-1, 2)


def test_ge() -> None:
    """>= is True for greater and equal fractions."""
    assert Fraction(3, 4) >= Fraction(2, 3)
    assert Fraction(1, 2) >= Fraction(2, 4)


# Other special methods


def test_repr() -> None:
    """repr() shows how the object was created."""
    assert repr(Fraction(3, 4)) == "Fraction(3, 4)"


def test_str() -> None:
    """str() gives numerator/denominator."""
    assert str(Fraction(3, 4)) == "3/4"


def test_add() -> None:
    """Fractions can be added."""
    assert Fraction(1, 2) + Fraction(1, 3) == Fraction(5, 6)


def test_sub() -> None:
    """Fractions can be subtracted."""
    assert Fraction(1, 2) - Fraction(1, 3) == Fraction(1, 6)
    assert Fraction(1, 3) - Fraction(1, 2) == Fraction(-1, 6)


def test_mul() -> None:
    """Fractions can be multiplied."""
    assert Fraction(2, 3) * Fraction(3, 4) == Fraction(1, 2)


def test_truediv() -> None:
    """Fractions can be divided, also by a negative fraction."""
    assert Fraction(1, 2) / Fraction(1, 4) == Fraction(2, 1)
    assert Fraction(1, 2) / Fraction(-1, 3) == Fraction(-3, 2)


def test_truediv_by_zero() -> None:
    """Dividing by zero raises ZeroDivisionError."""
    with pytest.raises(ZeroDivisionError):
        _ = Fraction(1, 2) / Fraction(0, 1)
