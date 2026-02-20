import unittest
from calculator import CalculatorEngine

class TestCalculatorEngine(unittest.TestCase):
    def setUp(self):
        self.engine = CalculatorEngine()

    def test_basic_arithmetic(self):
        self.assertEqual(self.engine.evaluate("2 + 2"), 4)
        self.assertEqual(self.engine.evaluate("10 - 3"), 7)
        self.assertEqual(self.engine.evaluate("3 * 4"), 12)
        self.assertEqual(self.engine.evaluate("10 / 2"), 5)
        # Check float
        self.assertEqual(self.engine.evaluate("10 / 4"), 2.5)

    def test_scientific_functions(self):
        self.assertEqual(self.engine.evaluate("sqrt(4)"), 2)
        self.assertEqual(self.engine.evaluate("abs(-5)"), 5)
        self.assertAlmostEqual(self.engine.evaluate("sin(0)"), 0)
        self.assertAlmostEqual(self.engine.evaluate("cos(0)"), 1)
        # Check degrees/radians assumption. Standard math is radians. sin(pi/2) = 1.
        import math
        self.assertAlmostEqual(self.engine.evaluate(f"sin({math.pi/2})"), 1)
        self.assertAlmostEqual(self.engine.evaluate("log(e)"), 1) # ln(e) = 1
        self.assertEqual(self.engine.evaluate("log10(100)"), 2)

    def test_complex_expressions(self):
        self.assertEqual(self.engine.evaluate("2 * (3 + 4)"), 14)
        self.assertEqual(self.engine.evaluate("2 ^ 3"), 8) # Using ^ as power
        self.assertEqual(self.engine.evaluate("2 ** 3"), 8)

    def test_memory(self):
        self.engine.memory_add(5)
        self.assertEqual(self.engine.memory_recall(), 5)
        self.engine.memory_add(5)
        self.assertEqual(self.engine.memory_recall(), 10)
        self.engine.memory_subtract(2)
        self.assertEqual(self.engine.memory_recall(), 8)
        self.engine.memory_clear()
        self.assertEqual(self.engine.memory_recall(), 0)

    def test_history(self):
        self.engine.evaluate("1 + 1")
        history = self.engine.get_history()
        self.assertEqual(len(history), 1)
        self.assertIn("1 + 1 = 2", history[0])

    def test_errors(self):
        self.assertEqual(self.engine.evaluate("1 / 0"), "Error: Div by 0")
        self.assertEqual(self.engine.evaluate("sqrt(-1)"), "Error") # Domain error
        self.assertEqual(self.engine.evaluate("invalid syntax"), "Error: Syntax")
        self.assertEqual(self.engine.evaluate("sin("), "Error: Syntax")

if __name__ == '__main__':
    unittest.main()
