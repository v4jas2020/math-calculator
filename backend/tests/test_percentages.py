import unittest
from backend.app.rules.percentages import solve_percentages

class PercentageTests(unittest.TestCase):
    def check(self, expression, expected):
        result = solve_percentages(expression)
        self.assertEqual(result["answer"], expected)
        self.assertTrue(result["steps"])
        self.assertTrue(result["final_answer_latex"])
    def test_percentage_of_number(self):
        self.check("of|20|150", "30")
    def test_what_percentage(self):
        self.check("what_percent|25|200", "12.5%")
    def test_increase(self):
        self.check("increase|80|15", "92")
    def test_decrease(self):
        self.check("decrease|200|10", "180")
    def test_percentage_change(self):
        self.check("change|50|65", "30%")
    def test_decimal_input(self):
        self.check("of|12.5|80", "10")
    def test_zero_total(self):
        with self.assertRaises(ValueError):
            solve_percentages("what_percent|25|0")
    def test_zero_original(self):
        with self.assertRaises(ValueError):
            solve_percentages("change|0|100")
    def test_invalid_operation(self):
        with self.assertRaises(ValueError):
            solve_percentages("unknown|20|100")

    # TESTING EDGE CASES AS RECOMENDED BY CODEX #
    def test_negative_percentage_change(self):
        self.check("change|100|75", "-25")
    def test_zero_percentage(self):
        self.check("of|0|150", "0")
    def test_repeating_percentage(self):
        self.check("what_percent|1|3", "100/3%")
    def test_negative_percentage_rejected(self):
        with self.assertRaises(ValueError):
            solve_percentages("increase|100|-20")

if __name__ == "__main__":
    unittest.main()