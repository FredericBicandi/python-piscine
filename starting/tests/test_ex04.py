import unittest
from starting.tests.helpers import run

S = "ex04/whatis.py"
MANY = "AssertionError: more than one argument is provided\n"
NOT_INT = "AssertionError: argument is not an integer\n"


class TestWhatIs(unittest.TestCase):
    def test_even(self):
        self.assertEqual(run(S, "14"), "I'm Even\n")

    def test_odd(self):
        self.assertEqual(run(S, "-5"), "I'm Odd\n")

    def test_zero(self):
        self.assertEqual(run(S, "0"), "I'm Even\n")

    def test_no_args(self):
        self.assertEqual(run(S), "")

    def test_too_many(self):
        self.assertEqual(run(S, "13", "5"), MANY)

    def test_not_int(self):
        self.assertEqual(run(S, "Hi!"), NOT_INT)


if __name__ == "__main__":
    unittest.main()
