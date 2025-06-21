import unittest
import calculator

class TestCalculator(unittest.TestCase):
    def test_add(self): self.assertEqual(calculator.add(3, 4), 7)
    def test_subtract(self): self.assertEqual(calculator.subtract(10, 3), 7)
    def test_multiply(self): self.assertEqual(calculator.multiply(3, 4), 12)
    def test_divide(self): self.assertEqual(calculator.divide(12, 3), 4)
    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            calculator.divide(5, 0)
        def test_power(self): self.assertEqual(calculator.power(2, 3), 8)
    def test_root(self): self.assertAlmostEqual(calculator.root(27, 3), 3)

    def test_root_negative_even(self):
        with self.assertRaises(ValueError):
            calculator.root(-16, 2)

    def test_sin_deg(self): self.assertAlmostEqual(calculator.sin_deg(30), 0.5, places=5)
    def test_cos_deg(self): self.assertAlmostEqual(calculator.cos_deg(60), 0.5, places=5)
    def test_tan_deg(self): self.assertAlmostEqual(calculator.tan_deg(45), 1, places=5)

    def test_tan_undefined(self):
        with self.assertRaises(ValueError):
            calculator.tan_deg(90)

if __name__ == '__main__':
    unittest.main()
