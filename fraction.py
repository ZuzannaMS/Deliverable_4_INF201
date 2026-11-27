# Fraction module (Deliverable 4, INF201)
# by Zuzanna Magdalena Smolinska and Sondre Aasheim

from math import gcd                    # to simplify fractions


class Fraction:
    """
    Represents a fraction with an integer numerator and a positive integer denominator.
    Fractions are always stored in their simplest form, e.g. 2/4 becomes 1/2.
    """

    def __init__(self, numerator: int, denominator: int = 1) -> None:
        """
        Creating a fraction.

        numerator: the number above the line (an integer)
        denominator: the number below the line (a non-zero integer, default is 1)
        """

        # checking that both parts are whole numbers
        # bool is excluded, because in Python True and False count as the integers 1 and 0

        for number in (numerator, denominator):
            if not isinstance(number, int) or isinstance(number, bool):
                raise TypeError("Numerator and denominator must be integers")

        # a fraction with 0 below the line would mean dividing by zero, which is impossible

        if denominator == 0:
            raise ZeroDivisionError("The denominator cannot be 0")

        # the denominator must be positive, so a minus sign is moved to the numerator
        # e.g., 1/-2 becomes -1/2, which is the same value

        if denominator < 0:
            numerator = -numerator
            denominator = -denominator

        # simplifying the fraction -> both parts are divided by their greatest common divisor
        # e.g., gcd(2, 4) = 2, so 2/4 becomes 1/2

        common = gcd(numerator, denominator)

        # storing the simplified parts as private attributes
        # // is integer division, so the results stay whole numbers

        self._numerator = numerator // common
        self._denominator = denominator // common
    

    # numerator and denominator are read-only: they can be read, but not changed

    @property
    def numerator(self) -> int:
        """
        Return the number above the line (the numerator). 
        """
        return self._numerator

    @property
    def denominator(self) -> int:
        """
        Return the number below the line (the denominator).
        """
        return self._denominator

    def __repr__(self) -> str:
        """
        Show the fraction as code, e.g. Fraction(1, 2).
        """
        return f"Fraction({self._numerator}, {self._denominator})"

    def __str__(self) -> str:
        """
        Show the fraction in a clear and readable way.
        For example, 2/4 is shown as 1/2, and 3/1 is shown as 3.
        """

        if self._denominator == 1:
            return f"{self._numerator}"
        return f"{self._numerator}/{self._denominator}"


    # comparisons use cross-multiplication: a/b < c/d  is the same as  a*d < c*b
    # integers are exact in Python, so no tolerance is needed
    # comparing a Fraction with something else returns NotImplemented

    def __eq__(self, other: object) -> bool:
        """
        Equal: both fractions have the same value.
        """
        if not isinstance(other, Fraction):
            return NotImplemented
        return self._numerator * other._denominator == other._numerator * self._denominator

    def __ne__(self, other: object) -> bool:
        """
        Not equal: the fractions have different values (the exact opposite of ==).
        """
        if not isinstance(other, Fraction):
            return NotImplemented
        return not self == other

    def __lt__(self, other: object) -> bool:
        """
        Smaller than: this fraction is smaller than the other.
        """
        if not isinstance(other, Fraction):
            return NotImplemented
        return self._numerator * other._denominator < other._numerator * self._denominator

    def __le__(self, other: object) -> bool:
        """
        Smaller than or equal: this fraction is smaller than or equal to the other.
        """
        if not isinstance(other, Fraction):
            return NotImplemented
        return self._numerator * other._denominator <= other._numerator * self._denominator

    def __gt__(self, other: object) -> bool:
        """
        Greater than: this fraction is greater than the other.
        """
        if not isinstance(other, Fraction):
            return NotImplemented
        return self._numerator * other._denominator > other._numerator * self._denominator

    def __ge__(self, other: object) -> bool:
        """
        Greater than or equal: this fraction is greater than or equal to the other.
        """
        if not isinstance(other, Fraction):
            return NotImplemented
        return self._numerator * other._denominator >= other._numerator * self._denominator


    # these methods let us calculate with fractions just like with normal numbers, e.g. a + b
    # each method returns a new Fraction, so the originals stay unchanged
    # calculating with something that is not a Fraction returns NotImplemented

    def __add__(self, other: object) -> "Fraction":
        """
        Addition: a/b + c/d = (a*d + c*b) / (b*d), e.g. 1/2 + 1/3 = 5/6.
        """
        if not isinstance(other, Fraction):
            return NotImplemented
        return Fraction(self._numerator * other._denominator + other._numerator * self._denominator, self._denominator * other._denominator)

    def __sub__(self, other: object) -> "Fraction":
        """
        Subtraction: a/b - c/d = (a*d - c*b) / (b*d), e.g. 1/2 - 1/3 = 1/6.
        """
        if not isinstance(other, Fraction):
            return NotImplemented
        return Fraction(self._numerator * other._denominator - other._numerator * self._denominator, self._denominator * other._denominator)

    def __mul__(self, other: object) -> "Fraction":
        """
        Multiplication: a/b * c/d = (a*c) / (b*d), e.g. 1/2 * 2/3 = 1/3.
        """
        if not isinstance(other, Fraction):
            return NotImplemented
        return Fraction(self._numerator * other._numerator, self._denominator * other._denominator)

    def __truediv__(self, other: object) -> "Fraction":
        """
        Division: a/b / c/d = (a*d) / (b*c), e.g. 1/2 / 1/4 = 2.
        """
        if not isinstance(other, Fraction):
            return NotImplemented
        return Fraction(self._numerator * other._denominator, self._denominator * other._numerator)

    def __float__(self) -> float:
        """
        Convert the fraction to a decimal number, e.g. float(1/2) = 0.5.
        """
        return self._numerator / self._denominator
    