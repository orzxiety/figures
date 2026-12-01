import unittest
import circle


class CircleTestCase(unittest.TestCase):
    def test_perimeter_simple(self):
        self.assertAlmostEqual(circle.perimeter(10), 62.8, delta=0.1)

    def test_area_simple(self):
        self.assertAlmostEqual(circle.area(10), 314.1, delta=0.1)

    def test_perimeter_invalid(self):
        with self.assertRaisesRegex(ValueError, "Sides must be positive"):
            circle.perimeter(-100)

    def test_area_invalid(self):
        with self.assertRaisesRegex(ValueError, "Sides must be positive"):
            circle.area(-9057234823084092983471984798182409183091723719823798123798127398)
