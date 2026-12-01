def _check_values(a, b):
    if (a <= 0 or b <= 0):
        raise ValueError("Sides must be positive")


def perimeter(a, b):
    _check_values(a, b)
    return 2 * (a + b)


def area(a, b):
    _check_values(a, b)
    return a * b
