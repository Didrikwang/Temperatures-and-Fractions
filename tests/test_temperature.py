"""Tests for the Temperature class, run with pytest."""

import pytest

from temperature import Temperature

TOL = 1e-9

# Reference points: [celsius, fahrenheit, kelvin]
REFERENCE_POINTS = [
    [-273.15, -459.67, 0.0],  # Absolute zero
    [-40.0, -40.0, 233.15],  # Celsius-Fahrenheit crossover
    [0.0, 32.0, 273.15],  # Freezing point of water
    [37.0, 98.6, 310.15],  # Human body temperature
    [100.0, 212.0, 373.15],  # Boiling point of water
]


# ---------------------------------------------------------------------------
# 1. Initialisation
# ---------------------------------------------------------------------------


def test_default_unit_is_celsius() -> None:
    """Unit defaults to "C" when no unit is given."""
    t = Temperature(25)
    assert t.unit == "C"
    assert t.value == 25.0


@pytest.mark.parametrize(
    "unit, expected",
    [
        ["c", "C"],
        ["C", "C"],
        ["f", "F"],
        ["F", "F"],
        ["k", "K"],
        ["K", "K"],
    ],
)
def test_unit_is_case_insensitive(unit: str, expected: str) -> None:
    """Units are accepted in both lower and upper case."""
    assert Temperature(300, unit).unit == expected


def test_int_value_is_stored_as_float() -> None:
    """An int value is stored as a float."""
    assert isinstance(Temperature(25, "C").value, float)


def test_value_is_read_only() -> None:
    """Assigning to value raises AttributeError."""
    t = Temperature(25, "C")
    with pytest.raises(AttributeError):
        t.value = 30


def test_unit_is_read_only() -> None:
    """Assigning to unit raises AttributeError."""
    t = Temperature(25, "C")
    with pytest.raises(AttributeError):
        t.unit = "F"


@pytest.mark.parametrize("bad_value", ["25", None, [25], True])
def test_non_numeric_value_raises_type_error(bad_value: object) -> None:
    """Values that are not int or float raise TypeError."""
    with pytest.raises(TypeError):
        Temperature(bad_value, "C")


@pytest.mark.parametrize(
    "text, expected",
    [
        ["98.6 F", Temperature(98.6, "F")],
        ["  -40 c ", Temperature(-40, "C")],
        ["0 K", Temperature(0, "K")],
    ],
)
def test_from_string(text: str, expected: Temperature) -> None:
    """The from_string factory parses '<value> <unit>'."""
    t = Temperature.from_string(text)
    assert t == expected
    assert t.unit == expected.unit


@pytest.mark.parametrize("bad_text", ["98.6", "98.6 F extra", "", "abc C"])
def test_from_string_invalid_raises_value_error(bad_text: str) -> None:
    """Badly formatted strings raise ValueError."""
    with pytest.raises(ValueError):
        Temperature.from_string(bad_text)


# ---------------------------------------------------------------------------
# 2. Validation
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("bad_unit", ["X", "Celsius", "", "R", 1, None])
def test_invalid_unit_raises_value_error(bad_unit: object) -> None:
    """Units other than C, F and K raise ValueError."""
    with pytest.raises(ValueError):
        Temperature(10, bad_unit)


@pytest.mark.parametrize(
    "value, unit",
    [
        [-273.16, "C"],
        [-1000, "C"],
        [-459.68, "F"],
        [-1000, "F"],
        [-0.01, "K"],
        [-1, "K"],
    ],
)
def test_below_absolute_zero_raises_value_error(
    value: float, unit: str
) -> None:
    """Temperatures below 0 K raise ValueError in all three units."""
    with pytest.raises(ValueError):
        Temperature(value, unit)


@pytest.mark.parametrize(
    "value, unit", [[-273.15, "C"], [-459.67, "F"], [0, "K"]]
)
def test_exactly_absolute_zero_is_allowed(value: float, unit: str) -> None:
    """
    Edge case: exactly absolute zero is valid in every unit.

    This works as a regression test: -459.67 F converts to about
    -5.7e-14 K, which a check without tolerance would reject.
    """
    t = Temperature(value, unit)
    assert t.to_kelvin() == pytest.approx(0.0, abs=TOL)


# ---------------------------------------------------------------------------
# 3. Conversions
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("c, f, k", REFERENCE_POINTS)
def test_conversions_from_celsius(c: float, f: float, k: float) -> None:
    """Celsius converts correctly at all reference points."""
    t = Temperature(c, "C")
    assert t.to_celsius() == pytest.approx(c, abs=TOL)
    assert t.to_fahrenheit() == pytest.approx(f, abs=TOL)
    assert t.to_kelvin() == pytest.approx(k, abs=TOL)


@pytest.mark.parametrize("c, f, k", REFERENCE_POINTS)
def test_conversions_from_fahrenheit(c: float, f: float, k: float) -> None:
    """Fahrenheit converts correctly at all reference points."""
    t = Temperature(f, "F")
    assert t.to_celsius() == pytest.approx(c, abs=TOL)
    assert t.to_fahrenheit() == pytest.approx(f, abs=TOL)
    assert t.to_kelvin() == pytest.approx(k, abs=TOL)


@pytest.mark.parametrize("c, f, k", REFERENCE_POINTS)
def test_conversions_from_kelvin(c: float, f: float, k: float) -> None:
    """Kelvin converts correctly at all reference points."""
    t = Temperature(k, "K")
    assert t.to_celsius() == pytest.approx(c, abs=TOL)
    assert t.to_fahrenheit() == pytest.approx(f, abs=TOL)
    assert t.to_kelvin() == pytest.approx(k, abs=TOL)


@pytest.mark.parametrize("c, f, k", REFERENCE_POINTS)
def test_convert_to(c: float, f: float, k: float) -> None:
    """convert_to returns a new Temperature and leaves the original as is."""
    t = Temperature(c, "C")
    t_f = t.convert_to("f")
    t_k = t.convert_to("K")
    assert isinstance(t_f, Temperature)
    assert t_f.unit == "F"
    assert t_f.value == pytest.approx(f, abs=TOL)
    assert t_k.unit == "K"
    assert t_k.value == pytest.approx(k, abs=TOL)
    t_c = t_f.convert_to("c")
    assert t_c.unit == "C"
    assert t_c.value == pytest.approx(c, abs=TOL)
    assert t.unit == "C"
    assert t.value == c


@pytest.mark.parametrize("bad_unit", ["X", "kelvin", ""])
def test_convert_to_invalid_unit_raises_value_error(bad_unit: str) -> None:
    """convert_to with an invalid unit raises ValueError."""
    with pytest.raises(ValueError):
        Temperature(20, "C").convert_to(bad_unit)


# ---------------------------------------------------------------------------
# 4. Round-trip conversions
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("c, f, k", REFERENCE_POINTS)
def test_round_trip_reference_points(c: float, f: float, k: float) -> None:
    """C -> F -> K -> C gives back the original at all reference points."""
    original = Temperature(c, "C")
    result = original.convert_to("F").convert_to("K").convert_to("C")
    assert result == original
    assert result.unit == "C"
    assert result.value == pytest.approx(c, abs=TOL)


@pytest.mark.parametrize("value", [-200.5, -12.345, 0.001, 21.7, 1234.5678])
def test_round_trip_other_values(value: float) -> None:
    """C -> F -> K -> C also works for values that are not reference points."""
    original = Temperature(value, "C")
    result = original.convert_to("F").convert_to("K").convert_to("C")
    assert result == original


# ---------------------------------------------------------------------------
# 5. Cross-unit comparisons
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("c, f, k", REFERENCE_POINTS)
def test_equality_across_units(c: float, f: float, k: float) -> None:
    """The same temperature is equal in all three units."""
    t_c = Temperature(c, "C")
    t_f = Temperature(f, "F")
    t_k = Temperature(k, "K")
    assert t_c == t_f
    assert t_f == t_k
    assert t_k == t_c
    assert (t_c != t_f) is False


def test_inequality_across_units() -> None:
    """Different temperatures with the same value are not equal."""
    assert Temperature(0, "C") != Temperature(0, "F")
    assert Temperature(100, "C") != Temperature(100, "K")


def test_equality_uses_tolerance() -> None:
    """Edge case: differences below 1e-9 count as equal, larger do not."""
    assert Temperature(20, "C") == Temperature(20 + 1e-10, "C")
    assert Temperature(20, "C") != Temperature(20 + 1e-6, "C")


def test_ordering_across_units() -> None:
    """<, <=, > and >= work across units."""
    cold = Temperature(0, "C")  # 273.15 K
    warm = Temperature(80, "F")  # about 299.82 K
    hot = Temperature(400, "K")  # 126.85 C

    assert cold < warm < hot
    assert hot > warm > cold
    assert cold <= warm <= hot
    assert hot >= warm >= cold
    assert (warm < cold) is False
    assert (warm > hot) is False


def test_ordering_with_equal_temperatures() -> None:
    """Edge case: equal temperatures are <= and >=, but not < or >."""
    a = Temperature(100, "C")
    b = Temperature(212, "F")
    assert a <= b
    assert a >= b
    assert (a < b) is False
    assert (a > b) is False


def test_sorting_mixed_units() -> None:
    """A list of mixed units sorts from coldest to warmest."""
    temps = [Temperature(300, "K"), Temperature(0, "C"), Temperature(100, "F")]
    assert sorted(temps) == [
        Temperature(0, "C"),
        Temperature(300, "K"),
        Temperature(100, "F"),
    ]


@pytest.mark.parametrize("other", [0, 273.15, "0 C", None])
def test_comparison_with_non_temperature(other: object) -> None:
    """Comparing with a non-Temperature returns NotImplemented."""
    t = Temperature(0, "C")
    # The special methods are called directly here only to check that they
    # return NotImplemented. Python then falls back to its default
    # behaviour: == gives False, != gives True and < raises TypeError.
    assert t.__eq__(other) is NotImplemented
    assert t.__ne__(other) is NotImplemented
    assert t.__lt__(other) is NotImplemented
    assert t.__le__(other) is NotImplemented
    assert t.__gt__(other) is NotImplemented
    assert t.__ge__(other) is NotImplemented
    assert (t == other) is False
    assert (t != other) is True
    with pytest.raises(TypeError):
        _ = t < other


# ---------------------------------------------------------------------------
# 6. Formatting
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "value, unit, expected",
    [
        [25, "C", "25.00 °C"],
        [98.6, "f", "98.60 °F"],
        [273.15, "K", "273.15 K"],
        [-40.456, "C", "-40.46 °C"],
    ],
)
def test_str(value: float, unit: str, expected: str) -> None:
    """str() gives two decimals and the unit symbol."""
    assert str(Temperature(value, unit)) == expected


@pytest.mark.parametrize(
    "value, unit, expected",
    [
        [25, "C", "Temperature(25.0, 'C')"],
        [98.6, "f", "Temperature(98.6, 'F')"],
        [0, "k", "Temperature(0.0, 'K')"],
    ],
)
def test_repr(value: float, unit: str, expected: str) -> None:
    """repr() gives an unambiguous representation."""
    assert repr(Temperature(value, unit)) == expected


def test_repr_can_recreate_object() -> None:
    """eval(repr(t)) creates an equal Temperature."""
    t = Temperature(37.5, "C")
    assert eval(repr(t)) == t
