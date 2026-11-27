# Temperature module (Deliverable 4, INF201)
# Written by Zuzanna Magdalena Smolinska and Sondre Aasheim

class Temperature:
    """
    Represents a temperature in Celsius, Fahrenheit or Kelvin.
    """

    TOLERANCE = 1e-9                        # used for all floating-point comparisons
    VALID_UNITS = ("C", "F", "K")           # the only units we accept

    def __init__(self, value: float, unit: str = "C") -> None:
        """
        Creating a temperature with a value and a unit

        value: the temperature value
        unit: "C", "F" or "K" (not case-sensitive, default "C")
        """

        unit = unit.upper()                                # upper keeps the unit in upper case, so "c" -> "C"

        if unit not in self.VALID_UNITS:
            raise ValueError(f"Invalid unit {unit!r}, must be 'C', 'F' or 'K'")

        self._value = float(value)                         # stored as a float, so 25 becomes 25.0
        self._unit = unit

        if self.to_kelvin() < -self.TOLERANCE:             # the temperature cannot be below absolute zero (0 K)
            raise ValueError("Temperature cannot be below absolute zero (0 K)")


    @property                        # read-only: can be read, but not changed
    def value(self) -> float:
        """
        Return the temperature value.
        """
        return self._value

    @property                        # read-only: can be read, but not changed
    def unit(self) -> str:
        """
        Return the temperature unit ("C", "F" or "K").
        """
        return self._unit


    def to_celsius(self) -> float:
        """
        Return the temperature in Celsius.
        """

        if self._unit == "C":
            return self._value                              # already Celsius, no conversion needed
        elif self._unit == "F":
            return (self._value - 32) * 5 / 9
        else:                                               # the only option left is "K"
            return self._value - 273.15

    def to_fahrenheit(self) -> float:
        """
        Return the temperature in Fahrenheit.
        """

        if self._unit == "F":
            return self._value                              # already Fahrenheit, no conversion needed
        return self.to_celsius() * 9 / 5 + 32

    def to_kelvin(self) -> float:
        """
        Return the temperature in Kelvin.
        """

        if self._unit == "K":
            return self._value                              # already Kelvin, no conversion needed
        return self.to_celsius() + 273.15

    def convert_to(self, target_unit: str) -> "Temperature":
        """
        Return a new Temperature in the target unit 
        (the original is not changed)

        target_unit: "C", "F" or "K" (not case-sensitive)
        """

        target_unit = target_unit.upper()

        if target_unit == "C":
            new_value = self.to_celsius()
        elif target_unit == "F":
            new_value = self.to_fahrenheit()
        elif target_unit == "K":
            new_value = self.to_kelvin()
        else:
            raise ValueError(f"Invalid unit {target_unit!r}, must be 'C', 'F' or 'K'")

        return Temperature(new_value, target_unit)          # a new object - the original stays the same
   
   
    def __repr__(self) -> str:
        """
        Show the temperature as code, e.g. Temperature(25.0, 'C').
        """
        return f"Temperature({self._value}, '{self._unit}')"

    def __str__(self) -> str:
        """
        Show the temperature in a readable way, e.g. 25.00 °C.
        """
        if self._unit == "K":
            return f"{self._value:.2f} K"               # Kelvin is written without the degree sign
        else:
            return f"{self._value:.2f} °{self._unit}"

    """ 
    All comparisons use the tolerance, so tiny rounding errors don't change the result.
    Comparing a Temperature with something else returns NotImplemented.
    """

    def __eq__(self, other: object) -> bool:
        """
        Equal: the difference in Kelvin is within the tolerance.
        """
        if not isinstance(other, Temperature):
            return NotImplemented                           # we can only compare with another Temperature
        return abs(self.to_kelvin() - other.to_kelvin()) <= self.TOLERANCE

    def __ne__(self, other: object) -> bool:
        """
        Not equal: the exact opposite of ==.
        """
        if not isinstance(other, Temperature):
            return NotImplemented
        return not self == other

    def __lt__(self, other: object) -> bool:
        """
        Smaller than: smaller by more than the tolerance.
        """
        if not isinstance(other, Temperature):
            return NotImplemented
        return self.to_kelvin() < other.to_kelvin() - self.TOLERANCE

    def __le__(self, other: object) -> bool:
        """
        Smaller than or equal: smaller, or equal within the tolerance.
        """
        if not isinstance(other, Temperature):
            return NotImplemented
        return self.to_kelvin() <= other.to_kelvin() + self.TOLERANCE

    def __gt__(self, other: object) -> bool:
        """
        Greater than: greater by more than the tolerance.
        """
        if not isinstance(other, Temperature):
            return NotImplemented
        return self.to_kelvin() > other.to_kelvin() + self.TOLERANCE

    def __ge__(self, other: object) -> bool:
        """
        Greater than or equal: greater, or equal within the tolerance.
        """
        if not isinstance(other, Temperature):
            return NotImplemented
        return self.to_kelvin() >= other.to_kelvin() - self.TOLERANCE
