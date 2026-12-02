import unittest
import rectangle


class RectangleTestCase(unittest.TestCase):
    def test_perimeter_simple(self):
        self.assertEqual(rectangle.perimeter(2, 3), 10)
        self.assertEqual(rectangle.perimeter(10, 100), 220)

    def test_area_simple(self):
        self.assertEqual(rectangle.area(5, 7), 20)
        self.assertAlmostEqual(rectangle.area(2.5, 3.5), 8.75, delta=0.01)

    def test_perimeter_invalid(self):
        with self.assertRaisesRegex(ValueError, "Sides must be positive"):
            rectangle.perimeter(-2, 4)

    def test_area_invalid(self):
        with self.assertRaisesRegex(ValueError, "Sides must be positive"):
            rectangle.area(-777, 0)
