import unittest
from helpers import load

load("ex00")
from give_bmi import give_bmi, apply_limit  # noqa: E402


class TestBMI(unittest.TestCase):
    def test_subject(self):
        bmi = give_bmi([2.71, 1.15], [165.3, 38.4])
        self.assertAlmostEqual(bmi[0], 22.507863455018317)
        self.assertAlmostEqual(bmi[1], 29.0359168241966)
        self.assertEqual(apply_limit(bmi, 26), [False, True])

    def test_size_mismatch(self):
        with self.assertRaises(ValueError):
            give_bmi([1.8], [70, 80])

    def test_bad_type(self):
        with self.assertRaises(TypeError):
            give_bmi(["a"], [70])

    def test_int_ok(self):
        self.assertEqual(give_bmi([2], [40]), [10.0])


if __name__ == "__main__":
    unittest.main()
