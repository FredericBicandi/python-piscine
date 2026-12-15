import unittest
from helpers import run, load

load("ex04")
from rotate import transpose  # noqa: E402


class TestRotate(unittest.TestCase):
    def test_output(self):
        out = run("ex04/rotate.py")
        self.assertIn("New shape after slicing: (400, 400)", out)
        self.assertIn("New shape after Transpose: (400, 400)", out)

    def test_transpose(self):
        self.assertEqual(transpose([[1, 2, 3], [4, 5, 6]]),
                         [[1, 4], [2, 5], [3, 6]])


if __name__ == "__main__":
    unittest.main()
