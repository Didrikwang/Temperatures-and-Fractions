"""Tests for the Fraction class, run with pytest."""

import pytest

from fraction import Fraction


# ---------------------------------------------------------------------------
# Initialiser
# ---------------------------------------------------------------------------


def test_init_stores_numerator_and_denominator() -> None:
    """A fraction in lowest terms is stored as given."""
    f = Fraction(3, 4)
    assert f.numerator == 3
    assert f.denominator == 4


def test_default_denominator_is_one() -> None:
    """The denominator defaults to 1."""
    f = Fraction(5)
    assert f.numerator == 5
    assert f.denominator == 1


@pytest.mark.parametrize(
    "num, den, expected_num, expected_den",
    [
        [2, 4, 1, 2],
        [10, 5, 2, 1],
        [-6, 9, -2, 3],
        [0, 7, 0, 1],
    ],
)
def test_init_reduces_to_lowest_terms(
    num: int, den: int, expected_num: int, expected_den: int
) -> None:
    """The fraction is reduced to lowest terms."""
    f = Fraction(num, den)
    assert f.numerator == expected_num
    assert f.denominator == expected_den


@pytest.mark.parametrize(
    "num, den, expected_num, expected_den",
    [
        [1, -2, -1, 2],
        [-1, -2, 1, 2],
        [3, -9, -1, 3],
    ],
)
def test_init_denominator_is_always_positive(
    num: int, den: int, expected_num: int, expected_den: int
) -> None:
    """Edge case: a negative sign is moved from denominator to numerator."""
    f = Fraction(num, den)
    assert f.denominator > 0
    assert f.numerator == expected_num
    assert f.denominator == expected_den


def test_init_zero_denominator_raises() -> None:
    """A zero denominator raises ZeroDivisionError."""
    with pytest.raises(ZeroDivisionError):
        Fraction(1, 0)


@pytest.mark.parametrize(
    "num, den",
    [[1.5, 2], [1, 2.0], ["1", 2], [1, None], [True, 2], [1, False]],
)
def test_init_non_int_raises_type_error(num: object, den: object) -> None:
    """Numerator and denominator that are not int raise TypeError."""
    with pytest.raises(TypeError):
        Fraction(num, den)


def test_attributes_are_read_only() -> None:
    """Assigning to numerator or denominator raises AttributeError."""
    f = Fraction(1, 2)
    with pytest.raises(AttributeError):
        f.numerator = 5
    with pytest.raises(AttributeError):
        f.denominator = 5


@pytest.mark.parametrize(
    "text, expected",
    [["3/4", Fraction(3, 4)], [" -2/6 ", Fraction(-1, 3)], ["5", Fraction(5)]],
)
def test_from_string(text: str, expected: Fraction) -> None:
    """The from_string factory parses 'a/b' and 'a'."""
    assert Fraction.from_string(text) == expected


@pytest.mark.parametrize("bad_text", ["", "a/b", "1/2/3", "1.5/2", "3/", "/4"])
def test_from_string_invalid_raises_value_error(bad_text: str) -> None:
    """Badly formatted strings raise ValueError."""
    with pytest.raises(ValueError):
        Fraction.from_string(bad_text)


# ---------------------------------------------------------------------------
# Comparisons
# ---------------------------------------------------------------------------


def test_eq() -> None:
    """== compares the value, not the written form."""
    assert Fraction(1, 2) == Fraction(2, 4)
    assert Fraction(-1, 2) == Fraction(1, -2)
    assert Fraction(4, 2) == 2
    # int on the left side is deliberate: tests the reflected comparison
    assert 2 == Fraction(4, 2)  # noqa: SIM300
    assert (Fraction(1, 2) == Fraction(1, 3)) is False


def test_ne() -> None:
    """!= is True only for different values."""
    assert Fraction(1, 2) != Fraction(1, 3)
    assert Fraction(1, 2) != 1
    assert (Fraction(1, 2) != Fraction(3, 6)) is False


def test_lt() -> None:
    """< works for positive, negative and int values."""
    assert Fraction(1, 3) < Fraction(1, 2)
    assert Fraction(-1, 2) < Fraction(1, 3)
    assert Fraction(1, 2) < 1
    assert (Fraction(1, 2) < Fraction(1, 2)) is False


def test_le() -> None:
    """<= is True for smaller and equal values."""
    assert Fraction(1, 3) <= Fraction(1, 2)
    assert Fraction(1, 2) <= Fraction(2, 4)
    assert (Fraction(2, 3) <= Fraction(1, 2)) is False


def test_gt() -> None:
    """> works for positive, negative and int values."""
    assert Fraction(3, 4) > Fraction(2, 3)
    assert Fraction(1, 3) > Fraction(-1, 2)
    # int on the left side is deliberate: tests the reflected comparison
    assert 1 > Fraction(1, 2)  # noqa: SIM300
    assert (Fraction(1, 2) > Fraction(1, 2)) is False


def test_ge() -> None:
    """>= is True for greater and equal values."""
    assert Fraction(3, 4) >= Fraction(2, 3)
    assert Fraction(1, 2) >= Fraction(2, 4)
    assert (Fraction(1, 2) >= Fraction(2, 3)) is False


def test_sorting() -> None:
    """A list of fractions sorts from smallest to largest."""
    fractions = [Fraction(3, 4), Fraction(-1, 2), Fraction(1, 3), Fraction(0)]
    assert sorted(fractions) == [
        Fraction(-1, 2),
        Fraction(0),
        Fraction(1, 3),
        Fraction(3, 4),
    ]


@pytest.mark.parametrize("other", [0.5, "1/2", None])
def test_comparison_with_unsupported_type(other: object) -> None:
    """Comparing with anything but Fraction or int returns NotImplemented."""
    f = Fraction(1, 2)
    # Called directly only to check the NotImplemented return value
    assert f.__eq__(other) is NotImplemented
    assert f.__ne__(other) is NotImplemented
    assert f.__lt__(other) is NotImplemented
    assert f.__le__(other) is NotImplemented
    assert f.__gt__(other) is NotImplemented
    assert f.__ge__(other) is NotImplemented
    assert (f == other) is False
    assert (f != other) is True
    with pytest.raises(TypeError):
        _ = f < other


# ---------------------------------------------------------------------------
# String representations
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "fraction, expected",
    [
        [Fraction(3, 4), "3/4"],
        [Fraction(-2, 6), "-1/3"],
        [Fraction(4, 2), "2"],
        [Fraction(0, 5), "0"],
    ],
)
def test_str(fraction: Fraction, expected: str) -> None:
    """str() gives a/b, or only a when the denominator is 1."""
    assert str(fraction) == expected


def test_repr() -> None:
    """repr() shows the reduced numerator and denominator."""
    assert repr(Fraction(3, 4)) == "Fraction(3, 4)"
    assert repr(Fraction(2, -4)) == "Fraction(-1, 2)"


def test_repr_can_recreate_object() -> None:
    """eval(repr(f)) creates an equal Fraction."""
    f = Fraction(-7, 3)
    assert eval(repr(f)) == f


# ---------------------------------------------------------------------------
# Arithmetic
# ---------------------------------------------------------------------------


def test_add() -> None:
    """+ works with fractions and ints on both sides."""
    assert Fraction(1, 2) + Fraction(1, 3) == Fraction(5, 6)
    assert Fraction(1, 2) + Fraction(1, 2) == Fraction(1)
    assert Fraction(1, 2) + 1 == Fraction(3, 2)
    assert 1 + Fraction(1, 2) == Fraction(3, 2)


def test_sub() -> None:
    """- works with fractions and ints on both sides."""
    assert Fraction(1, 2) - Fraction(1, 3) == Fraction(1, 6)
    assert Fraction(1, 3) - Fraction(1, 2) == Fraction(-1, 6)
    assert Fraction(1, 2) - 1 == Fraction(-1, 2)
    assert 1 - Fraction(1, 3) == Fraction(2, 3)


def test_mul() -> None:
    """* works with fractions and ints on both sides."""
    assert Fraction(2, 3) * Fraction(3, 4) == Fraction(1, 2)
    assert Fraction(2, 3) * 3 == Fraction(2)
    assert 3 * Fraction(2, 3) == Fraction(2)
    assert Fraction(2, 3) * 0 == Fraction(0)


def test_truediv() -> None:
    """/ works with fractions and ints on both sides."""
    assert Fraction(1, 2) / Fraction(1, 4) == Fraction(2)
    assert Fraction(1, 2) / 2 == Fraction(1, 4)
    assert 2 / Fraction(1, 2) == Fraction(4)
    assert Fraction(1, 2) / Fraction(-1, 3) == Fraction(-3, 2)


@pytest.mark.parametrize("divisor", [Fraction(0), 0])
def test_truediv_by_zero_raises(divisor: Fraction | int) -> None:
    """Dividing by zero raises ZeroDivisionError."""
    with pytest.raises(ZeroDivisionError):
        _ = Fraction(1, 2) / divisor


def test_rtruediv_by_zero_raises() -> None:
    """Dividing an int by a zero fraction raises ZeroDivisionError."""
    with pytest.raises(ZeroDivisionError):
        _ = 1 / Fraction(0, 3)


def test_arithmetic_returns_new_fraction() -> None:
    """Arithmetic does not change the original fraction."""
    a = Fraction(1, 2)
    b = a + Fraction(1, 4)
    assert isinstance(b, Fraction)
    assert a == Fraction(1, 2)


@pytest.mark.parametrize("other", [0.5, "2", None])
def test_arithmetic_with_unsupported_type_raises(other: object) -> None:
    """Arithmetic with anything but Fraction or int raises TypeError."""
    f = Fraction(1, 2)
    with pytest.raises(TypeError):
        _ = f + other
    with pytest.raises(TypeError):
        _ = other + f
    with pytest.raises(TypeError):
        _ = f - other
    with pytest.raises(TypeError):
        _ = other - f
    with pytest.raises(TypeError):
        _ = f * other
    with pytest.raises(TypeError):
        _ = other * f
    with pytest.raises(TypeError):
        _ = f / other
    with pytest.raises(TypeError):
        _ = other / f


# ---------------------------------------------------------------------------
# Unary operators and conversions
# ---------------------------------------------------------------------------


def test_neg() -> None:
    """Unary minus flips the sign."""
    assert -Fraction(1, 2) == Fraction(-1, 2)
    assert -Fraction(-3, 4) == Fraction(3, 4)


def test_abs() -> None:
    """abs() removes a negative sign."""
    assert abs(Fraction(-3, 4)) == Fraction(3, 4)
    assert abs(Fraction(3, 4)) == Fraction(3, 4)


def test_float() -> None:
    """float() gives the decimal value."""
    assert float(Fraction(1, 4)) == 0.25
    assert float(Fraction(-1, 3)) == pytest.approx(-1 / 3)


def test_bool() -> None:
    """Only a zero fraction is falsy."""
    assert bool(Fraction(1, 2)) is True
    assert bool(Fraction(0, 5)) is False


def test_hash() -> None:
    """Equal fractions have equal hashes and work in sets."""
    assert hash(Fraction(1, 2)) == hash(Fraction(2, 4))
    assert hash(Fraction(4, 2)) == hash(2)
    assert len({Fraction(1, 2), Fraction(2, 4), Fraction(3, 6)}) == 1
