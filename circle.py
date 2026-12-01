from math import pi


def _check_values(r):
    if (r <= 0):
        raise ValueError("Sides must be positive")


def perimeter(r):
    _check_values(r)
    return 2 * pi * r


def area(r):
    _check_values(r)
    return pi * (r ** 2)
