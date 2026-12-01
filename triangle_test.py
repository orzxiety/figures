import unittest
import triangle


class TriangleTestCase(unittest.TestCase):
    def test_perimeter_simple(self):
        self.assertEqual(triangle.perimeter(3, 4, 5), 12)
        self.assertEqual(triangle.perimeter(5, 7, 9), 21)

    def test_area_simple(self):
        self.assertEqual(triangle.area(3, 4, 5), 6)
        self.assertAlmostEqual(triangle.area(4, 5, 6), 9.92, delta=0.01)

    def test_perimeter_invalid(self):
        with self.assertRaisesRegex(ValueError, "Invalid triangle"):
            triangle.perimeter(1, 1, 10000)

        with self.assertRaisesRegex(ValueError, "Sides must be positive"):
            triangle.perimeter(-3, -4, -5)

    def test_area_invalid(self):
        with self.assertRaisesRegex(ValueError, "Invalid triangle"):
            triangle.area(99, 5, 5)

        with self.assertRaisesRegex(ValueError, "Sides must be positive"):
            triangle.area(-1, -2, -1)
