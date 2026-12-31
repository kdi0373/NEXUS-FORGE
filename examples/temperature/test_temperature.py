import unittest

from temperature_converter import celsius_to_fahrenheit


class TemperatureTests(unittest.TestCase):
    def test_conversion(self):
        for celsius, expected in [(0, 32), (100, 212), (-40, -40),
                                  (25, 77), (36.5, 97.7), (-100, -148)]:
            with self.subTest(celsius=celsius):
                self.assertAlmostEqual(celsius_to_fahrenheit(celsius),
                                       expected, delta=1e-9)


if __name__ == "__main__":
    unittest.main()
