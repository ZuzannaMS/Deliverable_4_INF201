# Tests for the Fraction class (Deliverable 4, INF201)
# Written by Zuzanna Magdalena Smolinska and Sondre Aasheim
# Run with: python -m pytest -v test_fraction.py

import pytest

from fraction import Fraction


# testing how fractions are created: the default denominator and automatic simplifying

def test_default_denominator():
    """
    If no denominator is given, it should be 1 (a whole number).
    """
    f = Fraction(3)
    assert f.numerator == 3
    assert f.denominator == 1


@pytest.mark.parametrize("numerator, denominator, expected_num, expected_den", [
    (2, 4, 1, 2),                               # simplified by 2
    (6, 9, 2, 3),                               # simplified by 3
    (1, -2, -1, 2),                             # minus sign moves to the numerator
    (-3, -6, 1, 2),                             # two minus signs cancel out
    (0, 5, 0, 1),                               # zero is stored as 0/1
])
def test_fraction_is_simplified(numerator, denominator, expected_num, expected_den):
    """
    Fractions should be stored in their simplest form, with a positive denominator.
    """
    f = Fraction(numerator, denominator)
    assert f.numerator == expected_num
    assert f.denominator == expected_den


# testing that invalid fractions are rejected, and that the parts cannot be changed afterwards

def test_zero_denominator_raises_error():
    """
    A denominator of 0 should raise a ZeroDivisionError.
    """
    with pytest.raises(ZeroDivisionError):
        Fraction(1, 0)


@pytest.mark.parametrize("numerator, denominator", [
    (1.5, 2),                                   # float numerator
    (1, 2.0),                                   # float denominator
    ("1", 2),                                   # string
    (True, 2),                                  # bool is not accepted as an integer
])
def test_non_integers_raise_error(numerator, denominator):
    """
    Numerator and denominator must be integers, otherwise a TypeError is raised.
    """
    with pytest.raises(TypeError):
        Fraction(numerator, denominator)


def test_numerator_and_denominator_are_read_only():
    """
    Changing numerator or denominator from outside the class should not be allowed.
    """
    f = Fraction(1, 2)
    with pytest.raises(AttributeError):
        f.numerator = 5
    with pytest.raises(AttributeError):
        f.denominator = 0


# testing how fractions are shown: repr() as code, str() in a readable way

def test_repr():
    """
    repr() should look like the code that creates the fraction (in simplest form).
    """
    assert repr(Fraction(1, 2)) == "Fraction(1, 2)"
    assert repr(Fraction(2, 4)) == "Fraction(1, 2)"


@pytest.mark.parametrize("numerator, denominator, expected", [
    (1, 2, "1/2"),
    (-3, 4, "-3/4"),
    (6, 2, "3"),                                # whole numbers are shown without /1
    (0, 7, "0"),
])
def test_str(numerator, denominator, expected):
    """
    str() should show the fraction as a/b, or just a whole number.
    """
    assert str(Fraction(numerator, denominator)) == expected


# testing all six comparisons, including equal fractions written differently and negative fractions

def test_equal_and_not_equal():
    """
    Fractions with the same value should be equal, even if written differently.
    """
    assert Fraction(1, 2) == Fraction(2, 4)
    assert Fraction(1, 2) != Fraction(1, 3)
    assert not (Fraction(1, 2) != Fraction(3, 6))


def test_ordering():
    """
    <, <=, > and >= should compare the values of the fractions.
    """
    small = Fraction(1, 3)
    big = Fraction(1, 2)

    assert small < big
    assert small <= big
    assert big > small
    assert big >= small
    assert not (big < small)


def test_ordering_with_equal_fractions():
    """
    For equal fractions, <= and >= are True, but < and > are False.
    """
    a = Fraction(3, 4)
    b = Fraction(6, 8)

    assert a <= b
    assert a >= b
    assert not (a < b)
    assert not (a > b)


def test_ordering_with_negative_fractions():
    """
    Negative fractions should be smaller than positive ones.
    """
    assert Fraction(-1, 2) < Fraction(1, 3)
    assert Fraction(-1, 2) < Fraction(-1, 3)                     # -0.5 is smaller than -0.33


def test_comparison_with_non_fraction():
    """
    Comparing with something that is not a Fraction should return NotImplemented.
    """
    f = Fraction(1, 2)

    assert f.__eq__(0.5) is NotImplemented                       # the method itself gives NotImplemented
    assert (f == 0.5) is False                                   # so Python treats == as False
    with pytest.raises(TypeError):
        f < 1                                                    # and ordering is not allowed at all


# testing calculations with fractions (+, -, *, /) and conversion to a decimal number

def test_addition():
    """
    Adding two fractions should give the correct, simplified result.
    """
    assert Fraction(1, 2) + Fraction(1, 3) == Fraction(5, 6)
    assert Fraction(1, 2) + Fraction(1, 2) == Fraction(1)        # 2/2 is simplified to 1


def test_subtraction():
    """
    Subtracting two fractions should give the correct result, also when it is negative.
    """
    assert Fraction(1, 2) - Fraction(1, 3) == Fraction(1, 6)
    assert Fraction(1, 3) - Fraction(1, 2) == Fraction(-1, 6)


def test_multiplication():
    """
    Multiplying two fractions should give the correct, simplified result.
    """
    assert Fraction(1, 2) * Fraction(2, 3) == Fraction(1, 3)
    assert Fraction(-1, 2) * Fraction(-1, 2) == Fraction(1, 4)   # minus times minus is plus


def test_division():
    """
    Dividing two fractions should give the correct result.
    """
    assert Fraction(1, 2) / Fraction(1, 4) == Fraction(2)
    assert Fraction(1, 2) / Fraction(-1, 3) == Fraction(-3, 2)   # the denominator stays positive


def test_division_by_zero_raises_error():
    """
    Dividing by a zero fraction should raise a ZeroDivisionError.
    """
    with pytest.raises(ZeroDivisionError):
        Fraction(1, 2) / Fraction(0)


def test_arithmetic_does_not_change_originals():
    """
    Calculations should return a new Fraction and leave the originals unchanged.
    """
    a = Fraction(1, 2)
    b = Fraction(1, 3)
    a + b
    assert a == Fraction(1, 2)
    assert b == Fraction(1, 3)


def test_arithmetic_with_non_fraction():
    """
    Calculating with something that is not a Fraction should raise a TypeError.
    """
    with pytest.raises(TypeError):
        Fraction(1, 2) + 1


@pytest.mark.parametrize("numerator, denominator, expected", [
    (1, 2, 0.5),
    (-3, 4, -0.75),
    (1, 3, 1 / 3),
])
def test_float(numerator, denominator, expected):
    """
    float() should give the fraction as a decimal number.
    """
    assert float(Fraction(numerator, denominator)) == pytest.approx(expected)
    