import io
import unittest
from contextlib import redirect_stdout
from helpers import load

load("ex01")
from array2D import slice_me  # noqa: E402

FAMILY = [[1.80, 78.4], [2.15, 102.7], [2.10, 98.5], [1.88, 75.2]]


def call(*args):
    buf = io.StringIO()
    with redirect_stdout(buf):
        ret = slice_me(*args)
    return buf.getvalue(), ret


class TestSliceMe(unittest.TestCase):
    def test_0_2(self):
        out, ret = call(FAMILY, 0, 2)
        self.assertEqual(out, "My shape is : (4, 2)\n"
                              "My new shape is : (2, 2)\n")
        self.assertEqual(ret, [[1.8, 78.4], [2.15, 102.7]])

    def test_neg(self):
        out, ret = call(FAMILY, 1, -2)
        self.assertEqual(out, "My shape is : (4, 2)\n"
                              "My new shape is : (1, 2)\n")
        self.assertEqual(ret, [[2.15, 102.7]])

    def test_returns_list(self):
        self.assertIsInstance(call(FAMILY, 0, 1)[1], list)


if __name__ == "__main__":
    unittest.main()
