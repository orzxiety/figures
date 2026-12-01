from math import sqrt


def _check_values(a, b, c):
    if (a <= 0 or b <= 0 or c <= 0):
        raise ValueError("Sides must be positive")
    if (a + b <= c or a + c <= b or b + c <= a):
        raise ValueError("Invalid triangle")


def perimeter(a, b, c):
    _check_values(a, b, c)
    return a + b + c


def area(a, b, c):
    _check_values(a, b, c)
    p = (a + b + c) / 2
    return sqrt(p * (p - a) * (p - b) * (p - c))
