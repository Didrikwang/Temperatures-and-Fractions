"""Temperature class supporting Celsius, Fahrenheit and Kelvin."""

from __future__ import annotations

import math
from typing import ClassVar


class Temperature:
    """Represents a temperature with a value and a unit ("C", "F" or "K")."""

    VALID_UNITS: tuple[str, ...] = ("C", "F", "K")
    TOLERANCE: float = 1e-9
    SYMBOLS: ClassVar[dict[str, str]] = {"C": "°C", "F": "°F", "K": "K"}

    def __init__(self, value: int | float, unit: str = "C") -> None:
        """
        Initialise the Temperature.

        Args:
            value: The temperature value.
            unit: "C", "F" or "K", case-insensitive (default = "C").

        Raises:
            TypeError: If value is not an int or a float.
            ValueError: If unit is invalid, or if the temperature is below
                absolute zero (0 K).
        """
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError(
                f"Value must be int or float, not {type(value).__name__}."
            )
        self._value = float(value)
        self._unit = self._validate_unit(unit)

        # Allow a small tolerance so that values at absolute zero are not
        # rejected because of floating-point rounding in the conversion.
        if self.to_kelvin() < -self.TOLERANCE:
            raise ValueError(
                f"{self._value} {self._unit} is below absolute zero (0 K)."
            )

    @classmethod
    def from_string(cls, text: str) -> Temperature:
        """
        Create a Temperature from a string such as "98.6 F".

        Args:
            text: A value and a unit separated by whitespace.

        Returns:
            A new Temperature instance.

        Raises:
            ValueError: If the text does not contain a value and a unit.
        """
        parts = text.strip().split()
        if len(parts) != 2:
            raise ValueError(f"Expected '<value> <unit>', got {text!r}.")
        value_str, unit = parts
        return cls(float(value_str), unit)

    @property
    def value(self) -> float:
        """Read-only property for the temperature value."""
        return self._value

    @property
    def unit(self) -> str:
        """Read-only property for the temperature unit."""
        return self._unit

    def to_celsius(self) -> float:
        """Return the temperature in degrees Celsius."""
        if self._unit == "C":
            return self._value
        if self._unit == "K":
            return self._value - 273.15
        return (self._value - 32) * 5 / 9

    def to_fahrenheit(self) -> float:
        """Return the temperature in degrees Fahrenheit."""
        if self._unit == "F":
            return self._value
        if self._unit == "C":
            return self._value * 9 / 5 + 32
        return (self._value - 273.15) * 9 / 5 + 32

    def to_kelvin(self) -> float:
        """Return the temperature in Kelvin."""
        if self._unit == "K":
            return self._value
        if self._unit == "C":
            return self._value + 273.15
        return (self._value - 32) * 5 / 9 + 273.15

    def convert_to(self, target_unit: str) -> Temperature:
        """
        Convert the temperature to another unit.

        Args:
            target_unit: "C", "F" or "K", case-insensitive.

        Returns:
            A new Temperature instance in target_unit.

        Raises:
            ValueError: If target_unit is invalid.
        """
        target = self._validate_unit(target_unit)
        if target == "C":
            return Temperature(self.to_celsius(), "C")
        if target == "F":
            return Temperature(self.to_fahrenheit(), "F")
        return Temperature(self.to_kelvin(), "K")

    def __repr__(self) -> str:
        """Unambiguous representation, e.g. Temperature(25.0, 'C')."""
        return f"Temperature({self._value!r}, {self._unit!r})"

    def __str__(self) -> str:
        """Human-readable representation, e.g. 25.00 °C."""
        return f"{self._value:.2f} {self.SYMBOLS[self._unit]}"

    def __eq__(self, other: object) -> bool:
        """Return True if both temperatures are equal within tolerance."""
        if not isinstance(other, Temperature):
            return NotImplemented
        return self._is_close(other)

    def __ne__(self, other: object) -> bool:
        """Return True if the temperatures differ by more than tolerance."""
        if not isinstance(other, Temperature):
            return NotImplemented
        return not self._is_close(other)

    def __lt__(self, other: object) -> bool:
        """Return True if self is colder than other (beyond tolerance)."""
        if not isinstance(other, Temperature):
            return NotImplemented
        return self.to_kelvin() < other.to_kelvin() and not self._is_close(
            other
        )

    def __le__(self, other: object) -> bool:
        """Return True if self is colder than or equal to other."""
        if not isinstance(other, Temperature):
            return NotImplemented
        return self.to_kelvin() < other.to_kelvin() or self._is_close(other)

    def __gt__(self, other: object) -> bool:
        """Return True if self is warmer than other (beyond tolerance)."""
        if not isinstance(other, Temperature):
            return NotImplemented
        return self.to_kelvin() > other.to_kelvin() and not self._is_close(
            other
        )

    def __ge__(self, other: object) -> bool:
        """Return True if self is warmer than or equal to other."""
        if not isinstance(other, Temperature):
            return NotImplemented
        return self.to_kelvin() > other.to_kelvin() or self._is_close(other)

    # Equality uses a tolerance, so equal objects cannot be guaranteed the
    # same hash. The class is therefore deliberately unhashable.
    __hash__ = None  # type: ignore[assignment]

    def _is_close(self, other: Temperature) -> bool:
        """Return True if the temperatures are equal within TOLERANCE."""
        return math.isclose(
            self.to_kelvin(),
            other.to_kelvin(),
            rel_tol=0.0,
            abs_tol=self.TOLERANCE,
        )

    @classmethod
    def _validate_unit(cls, unit: str) -> str:
        """Return unit in upper case, or raise ValueError if invalid."""
        if not isinstance(unit, str) or unit.upper() not in cls.VALID_UNITS:
            raise ValueError(
                f"Invalid unit {unit!r}. Use one of {cls.VALID_UNITS}."
            )
        return unit.upper()
