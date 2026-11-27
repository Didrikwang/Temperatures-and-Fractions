"""Tests for the Temperature class."""

import pytest

from temperature import Temperature

# Reference points: [celsius, fahrenheit, kelvin]
REFERENCE_POINTS = [
    [-273.15, -459.67, 0.0],  # Absolute zero
    [-40.0, -40.0, 233.15],  # Celsius-Fahrenheit crossover
    [0.0, 32.0, 273.15],  # Water freezes
    [37.0, 98.6, 310.15],  # Human body
    [100.0, 212.0, 373.15],  # Water boils
]


# 1. Initialisation


def test_default_unit() -> None:
    """The unit is "C" if no unit is given."""
    assert Temperature(25).unit == "C"


@pytest.mark.parametrize(
    "unit, expected", [["c", "C"], ["f", "F"], ["k", "K"]]
)
def test_unit_case_insensitive(unit: str, expected: str) -> None:
    """Lower case units are accepted."""
    assert Temperature(300, unit).unit == expected


def test_read_only_attributes() -> None:
    """value and unit cannot be changed."""
    t = Temperature(25, "C")
    with pytest.raises(AttributeError):
        t.value = 30
    with pytest.raises(AttributeError):
        t.unit = "F"


# 2. Validation


@pytest.mark.parametrize("unit", ["X", "Celsius", ""])
def test_invalid_unit(unit: str) -> None:
    """An invalid unit raises ValueError."""
    with pytest.raises(ValueError):
        Temperature(10, unit)


@pytest.mark.parametrize("value, unit", [[-274, "C"], [-460, "F"], [-1, "K"]])
def test_below_absolute_zero(value: float, unit: str) -> None:
    """A temperature below absolute zero raises ValueError."""
    with pytest.raises(ValueError):
        Temperature(value, unit)


@pytest.mark.parametrize(
    "value, unit", [[-273.15, "C"], [-459.67, "F"], [0, "K"]]
)
def test_exactly_absolute_zero(value: float, unit: str) -> None:
    """Edge case: exactly absolute zero is allowed in all units."""
    assert Temperature(value, unit).to_kelvin() == pytest.approx(0, abs=1e-9)


# 3. Conversions


@pytest.mark.parametrize("c, f, k", REFERENCE_POINTS)
def test_conversions(c: float, f: float, k: float) -> None:
    """Conversions are correct from all three units."""
    for t in [Temperature(c, "C"), Temperature(f, "F"), Temperature(k, "K")]:
        assert t.to_celsius() == pytest.approx(c, abs=1e-9)
        assert t.to_fahrenheit() == pytest.approx(f, abs=1e-9)
        assert t.to_kelvin() == pytest.approx(k, abs=1e-9)


def test_convert_to() -> None:
    """convert_to returns a new Temperature in the new unit."""
    t = Temperature(100, "C").convert_to("f")
    assert t.unit == "F"
    assert t.value == pytest.approx(212)


def test_convert_to_invalid_unit() -> None:
    """convert_to with an invalid unit raises ValueError."""
    with pytest.raises(ValueError):
        Temperature(20, "C").convert_to("X")


# 4. Round-trip conversions


@pytest.mark.parametrize("c, f, k", REFERENCE_POINTS)
def test_round_trip(c: float, f: float, k: float) -> None:
    """C -> F -> K -> C gives back the original temperature."""
    original = Temperature(c, "C")
    result = original.convert_to("F").convert_to("K").convert_to("C")
    assert result == original


# 5. Cross-unit comparisons


@pytest.mark.parametrize("c, f, k", REFERENCE_POINTS)
def test_equal_across_units(c: float, f: float, k: float) -> None:
    """The same temperature is equal in all units."""
    assert Temperature(c, "C") == Temperature(f, "F")
    assert Temperature(f, "F") == Temperature(k, "K")


def test_not_equal() -> None:
    """Different temperatures are not equal."""
    assert Temperature(0, "C") != Temperature(0, "F")


def test_ordering_across_units() -> None:
    """<, <=, > and >= work across units."""
    cold = Temperature(0, "C")
    hot = Temperature(400, "K")
    assert cold < hot
    assert cold <= hot
    assert hot > cold
    assert hot >= cold


def test_ordering_equal_temperatures() -> None:
    """Edge case: equal temperatures are <= and >=, but not < or >."""
    a = Temperature(100, "C")
    b = Temperature(212, "F")
    assert a <= b
    assert a >= b
    assert (a < b) is False
    assert (a > b) is False


def test_compare_with_other_type() -> None:
    """A Temperature is not equal to an object of another type."""
    assert (Temperature(0, "C") == 0) is False


# 6. Formatting


def test_str() -> None:
    """str() gives two decimals and the unit."""
    assert str(Temperature(25, "C")) == "25.00 °C"
    assert str(Temperature(98.6, "F")) == "98.60 °F"
    assert str(Temperature(300, "K")) == "300.00 K"


def test_repr() -> None:
    """repr() shows how the object was created."""
    assert repr(Temperature(25, "C")) == "Temperature(25.0, 'C')"
