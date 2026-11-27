"""Temperature class supporting Celsius, Fahrenheit and Kelvin."""


class Temperature:
    """Represents a temperature with a value and a unit ("C", "F" or "K")."""

    VALID_UNITS: tuple[str, ...] = ("C", "F", "K")
    TOLERANCE: float = 1e-9

    def __init__(self, value: float, unit: str = "C") -> None:
        """
        Initialise the Temperature.

        Args:
            value: The temperature value.
            unit: "C", "F" or "K", case-insensitive (default = "C").

        Raises:
            ValueError: If the unit is invalid or the temperature is below
                absolute zero.
        """
        unit = unit.upper()
        if unit not in self.VALID_UNITS:
            raise ValueError(f"Invalid unit: {unit}. Use C, F or K.")

        self._value = float(value)
        self._unit = unit

        if self.to_kelvin() < 0:
            raise ValueError("Temperature cannot be below absolute zero.")

    @property
    def value(self) -> float:
        """Read-only property for the temperature value."""
        return self._value

    @property
    def unit(self) -> str:
        """Read-only property for the temperature unit."""
        return self._unit

    def to_kelvin(self) -> float:
        """Return the temperature in Kelvin."""
        if self._unit == "C":
            return self._value + 273.15
        if self._unit == "F":
            return (self._value - 32) * 5 / 9 + 273.15
        return self._value

    def to_celsius(self) -> float:
        """Return the temperature in Celsius."""
        return self.to_kelvin() - 273.15

    def to_fahrenheit(self) -> float:
        """Return the temperature in Fahrenheit."""
        return self.to_celsius() * 9 / 5 + 32

    def convert_to(self, target_unit: str) -> "Temperature":
        """
        Return a new Temperature converted to target_unit.

        Raises:
            ValueError: If target_unit is invalid.
        """
        target_unit = target_unit.upper()
        if target_unit == "C":
            return Temperature(self.to_celsius(), "C")
        if target_unit == "F":
            return Temperature(self.to_fahrenheit(), "F")
        if target_unit == "K":
            return Temperature(self.to_kelvin(), "K")
        raise ValueError(f"Invalid unit: {target_unit}. Use C, F or K.")

    def __repr__(self) -> str:
        """Representation of the object, e.g. Temperature(25.0, 'C')."""
        return f"Temperature({self._value}, '{self._unit}')"

    def __str__(self) -> str:
        """String representation, e.g. 25.00 °C."""
        if self._unit == "K":
            return f"{self._value:.2f} K"
        return f"{self._value:.2f} °{self._unit}"

    def __eq__(self, other: object) -> bool:
        """Check if two temperatures are equal (within tolerance)."""
        if not isinstance(other, Temperature):
            return NotImplemented
        return abs(self.to_kelvin() - other.to_kelvin()) <= self.TOLERANCE

    def __ne__(self, other: object) -> bool:
        """Check if two temperatures are not equal."""
        if not isinstance(other, Temperature):
            return NotImplemented
        return not self == other

    def __lt__(self, other: object) -> bool:
        """Check if self is colder than other."""
        if not isinstance(other, Temperature):
            return NotImplemented
        return self.to_kelvin() < other.to_kelvin() and self != other

    def __le__(self, other: object) -> bool:
        """Check if self is colder than or equal to other."""
        if not isinstance(other, Temperature):
            return NotImplemented
        return self < other or self == other

    def __gt__(self, other: object) -> bool:
        """Check if self is warmer than other."""
        if not isinstance(other, Temperature):
            return NotImplemented
        return self.to_kelvin() > other.to_kelvin() and self != other

    def __ge__(self, other: object) -> bool:
        """Check if self is warmer than or equal to other."""
        if not isinstance(other, Temperature):
            return NotImplemented
        return self > other or self == other
