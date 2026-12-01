import unittest
import square


class SquareTestCase(unittest.TestCase):
    def test_perimeter_simple(self):
        self.assertEqual(square.perimeter(7), 28)

    def test_area_simple(self):
        self.assertEqual(square.area(7), 49)

    def test_perimeter_invalid(self):
        with self.assertRaisesRegex(ValueError, "Sides must be positive"):
            square.perimeter(0)

    def test_area_invalid(self):
        with self.assertRaisesRegex(ValueError, "Sides must be positive"):
            square.area(-9)
