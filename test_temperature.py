# Tests for the Temperature class
# python -m pytest -v test_temperature.py -> to run the tests
# by Zuzanna Magdalena Smolinska and Sondre Aasheim


import pytest
from temperature import Temperature


# testing how temperatures are created: the default unit, case-insensitive units and read-only attributes

def test_default_unit():
    """
    If no unit is given, the unit should be Celsius.
    """
    t = Temperature(25)
    assert t.unit == "C"


def test_case_insensitive_units():
    """
    Lowercase units should be accepted and stored in uppercase.
    """
    assert Temperature(25, "c").unit == "C"
    assert Temperature(77, "f").unit == "F"
    assert Temperature(300, "k").unit == "K"


def test_value_is_read_only():
    """
    Changing value from outside the class should not be allowed.
    """
    t = Temperature(25, "C")
    with pytest.raises(AttributeError):
        t.value = 30


def test_unit_is_read_only():
    """
    Changing unit from outside the class should not be allowed.
    """
    t = Temperature(25, "C")
    with pytest.raises(AttributeError):
        t.unit = "F"


# testing that invalid temperatures are rejected: wrong units and values below absolute zero

@pytest.mark.parametrize("bad_unit", ["X", "Celsius", "", "KK"])
def test_invalid_unit_raises_error(bad_unit):
    """
    Units other than C, F or K should raise a ValueError.
    """
    with pytest.raises(ValueError):
        Temperature(25, bad_unit)


@pytest.mark.parametrize("value, unit", [
    (-274, "C"),                                # just below -273.15 °C
    (-460, "F"),                                # just below -459.67 °F
    (-1, "K"),                                  # below 0 K
])
def test_below_absolute_zero_raises_error(value, unit):
    """
    Temperatures below absolute zero should raise a ValueError, in every unit.
    """
    with pytest.raises(ValueError):
        Temperature(value, unit)


@pytest.mark.parametrize("value, unit", [
    (-273.15, "C"),
    (-459.67, "F"),
    (0, "K"),
])
def test_exactly_absolute_zero_is_allowed(value, unit):
    """
    Exactly absolute zero is allowed (the tolerance handles rounding errors).
    """
    t = Temperature(value, unit)
    assert t.to_kelvin() == pytest.approx(0, abs=1e-9)


# testing the conversion methods at five reference points, converting from each of the three units

TOL = 1e-9                                      # same tolerance as in the Temperature class

# each row is the same temperature in Celsius, Fahrenheit and Kelvin
REFERENCE_POINTS = [
    (-273.15, -459.67, 0.0),                    # absolute zero
    (-40.0, -40.0, 233.15),                     # Celsius-Fahrenheit crossover
    (0.0, 32.0, 273.15),                        # freezing point of water
    (37.0, 98.6, 310.15),                       # human body temperature
    (100.0, 212.0, 373.15),                     # boiling point of water
]


@pytest.mark.parametrize("c, f, k", REFERENCE_POINTS)
def test_conversions_from_celsius(c, f, k):
    """
    Converting from Celsius should give the correct Fahrenheit and Kelvin.
    """
    t = Temperature(c, "C")
    assert t.to_fahrenheit() == pytest.approx(f, abs=TOL)
    assert t.to_kelvin() == pytest.approx(k, abs=TOL)


@pytest.mark.parametrize("c, f, k", REFERENCE_POINTS)
def test_conversions_from_fahrenheit(c, f, k):
    """
    Converting from Fahrenheit should give the correct Celsius and Kelvin.
    """
    t = Temperature(f, "F")
    assert t.to_celsius() == pytest.approx(c, abs=TOL)
    assert t.to_kelvin() == pytest.approx(k, abs=TOL)


@pytest.mark.parametrize("c, f, k", REFERENCE_POINTS)
def test_conversions_from_kelvin(c, f, k):
    """
    Converting from Kelvin should give the correct Celsius and Fahrenheit.
    """
    t = Temperature(k, "K")
    assert t.to_celsius() == pytest.approx(c, abs=TOL)
    assert t.to_fahrenheit() == pytest.approx(f, abs=TOL)


def test_convert_to_returns_new_temperature():
    """
    convert_to should return a new Temperature in the target unit, and leave the original unchanged.
    """
    original = Temperature(100, "C")
    converted = original.convert_to("f")                    # lowercase on purpose (case-insensitive)

    assert converted.unit == "F"
    assert converted.value == pytest.approx(212, abs=TOL)
    assert original.unit == "C"                             # the original did not change


def test_convert_to_invalid_unit_raises_error():
    """
    convert_to with an invalid unit should raise a ValueError.
    """
    with pytest.raises(ValueError):
        Temperature(100, "C").convert_to("X")


# testing round-trip conversions: C -> F -> K -> C should give back the original temperature

@pytest.mark.parametrize("c, f, k", REFERENCE_POINTS)
def test_round_trip_c_f_k_c(c, f, k):
    """
    Converting C -> F -> K -> C should give back the original temperature.
    """
    original = Temperature(c, "C")
    round_trip = original.convert_to("F").convert_to("K").convert_to("C")

    assert round_trip.unit == "C"
    assert round_trip == original                               # uses our __eq__ with the tolerance


# testing all comparisons across different units, including equal temperatures and non-temperatures

def test_equality_across_units():
    """
    The same temperature in different units should be equal.
    """
    assert Temperature(0, "C") == Temperature(32, "F")
    assert Temperature(0, "C") == Temperature(273.15, "K")
    assert Temperature(98.6, "F") == Temperature(37, "C")       # equal despite rounding errors


def test_not_equal_across_units():
    """
    Different temperatures should not be equal.
    """
    assert Temperature(0, "C") != Temperature(0, "F")
    assert not (Temperature(0, "C") != Temperature(32, "F"))


def test_ordering_across_units():
    """
    <, <=, > and >= should work across different units.
    """
    cold = Temperature(0, "C")                                  # 273.15 K
    hot = Temperature(212, "F")                                 # 100 °C, 373.15 K

    assert cold < hot
    assert cold <= hot
    assert hot > cold
    assert hot >= cold
    assert not (hot < cold)


def test_ordering_with_equal_temperatures():
    """
    For equal temperatures, <= and >= are True, but < and > are False.
    """
    a = Temperature(37, "C")
    b = Temperature(98.6, "F")                                  # the same temperature

    assert a <= b
    assert a >= b
    assert not (a < b)
    assert not (a > b)


def test_comparison_with_non_temperature():
    """
    Comparing with something that is not a Temperature should return NotImplemented.
    """
    t = Temperature(25, "C")

    assert t.__eq__(25) is NotImplemented                       # the method itself gives NotImplemented
    assert (t == 25) is False                                   # so Python treats == as False
    with pytest.raises(TypeError):
        t < 25                                                  # and ordering is not allowed at all


# testing how temperatures are shown: repr() as code, str() in a readable way with two decimals

def test_repr():
    """
    repr() should look like the code that creates the temperature.
    """
    assert repr(Temperature(25, "C")) == "Temperature(25.0, 'C')"
    assert repr(Temperature(300, "k")) == "Temperature(300.0, 'K')"


@pytest.mark.parametrize("value, unit, expected", [
    (25, "C", "25.00 °C"),
    (98.6, "F", "98.60 °F"),
    (273.15, "K", "273.15 K"),                                  # Kelvin has no degree sign
    (1 / 3, "C", "0.33 °C"),                                    # rounded to two decimals
])
def test_str(value, unit, expected):
    """
    str() should show the value with two decimals and the unit.
    """
    assert str(Temperature(value, unit)) == expected
