# Due to problems actually runing the file, I have not been able to check if it works as intended.
# I nevertheles believe most things should still fulfill the requirments... if only it would run.
import importlib
import import_ipynb
import inspect

from deliverable_4 import Temperature, to_celsius, to_kelvin, to_fahrenheit, tolerance, __str__, __repr__

print("Imported file:", deliverable_4.__file__)
print("\nConstructor currently being imported:")
print(inspect.getsource(deliverable_4.Temperature.__init__))


# Creating a test temperature and it's unit
temp_1 = Temperature(value=100, unit="K")

print(__str__(temp_1))                      # __str__ gives a nice readout

# Invalidation
Internal_validation = temp_1.to_kelvin()        # Works independent of temp_1


if Internal_validation < 0:
    raise ValueError("Temperature below absolute zero")


# Testing temperature conversitons 
def temperature_conversions_testing():
    # Absolute zero
    assert Temperature(-273.15, "C") == Temperature(-459.67, "F")
    assert Temperature(-273.15, "C") == Temperature(0, "K")

    # Celsius–Fahrenheit crossover
    assert Temperature(-40, "C") == Temperature(-40, "F")
    assert Temperature(-40, "C") == Temperature(233.15, "K")

    # Freezing point of water
    assert Temperature(0, "C") == Temperature(32, "F")
    assert Temperature(0, "C") == Temperature(273.15, "K")

    # Human body temperature
    assert Temperature(37, "C") == Temperature(98.6, "F")
    assert Temperature(37, "C") == Temperature(310.15, "K")

    # Boiling point of water
    assert Temperature(100, "C") == Temperature(212, "F")
    assert Temperature(100, "C") == Temperature(373.15, "K")

# testing converstion tolerance 
temp_1_2 = temp_1.to_celsius()
temp_1_3 = temp_1_2.to_fahrenheit() 
temp_1_4 = temp_1_3.to_kelvin()
temp_1_5 = temp_1_4.to_celsius()


if (temp_1_2 - temp_1_5) > tolerance:
    raise ValueError("Conversition error, exceeds tolerance")


# More converstion testing
def temperature_conversions_test_2():
    # Absolute zero on C
    assert Temperature(-273.15, "C") < Temperature(-100, "F")
    assert Temperature(-273.15, "C") < Temperature(100, "K")

    # Celsius–Fahrenheit crossover on C
    assert Temperature(-40, "C") > Temperature(-100, "F")
    assert Temperature(-40, "C") > Temperature(100, "K")

    # Freezing point of water on C
    assert Temperature(0, "C") <= Temperature(300, "F")
    assert Temperature(0, "C") <= Temperature(300, "K")

    # Human body temperature on C
    assert Temperature(37, "C") >= Temperature(90, "F")
    assert Temperature(37, "C") >= Temperature(90, "K")

print(__str__(temp_1)) 
print(__repr__(temp_1))
