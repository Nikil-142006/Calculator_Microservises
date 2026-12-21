import unittest

from calculator import add, divide, multiply, subtract


class CalculatorTests(unittest.TestCase):
    def test_add(self) -> None:
        self.assertEqual(add(7, 3), 10)

    def test_subtract(self) -> None:
        self.assertEqual(subtract(7, 3), 4)

    def test_multiply(self) -> None:
        self.assertEqual(multiply(7, 3), 21)

    def test_divide(self) -> None:
        self.assertEqual(divide(7, 2), 3.5)

    def test_divide_by_zero(self) -> None:
        with self.assertRaisesRegex(ValueError, "Cannot divide by zero"):
            divide(7, 0)


if __name__ == "__main__":
    unittest.main()
