def _check_values(a):
    if (a <= 0):
        raise ValueError("Sides must be positive")


def perimeter(a):
    _check_values(a)
    return a * 4


def area(a):
    _check_values(a)
    return a * a