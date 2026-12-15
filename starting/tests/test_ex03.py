import io
import unittest
from contextlib import redirect_stdout
from starting.tests.helpers import load

load("ex03")
from NULL_not_found import NULL_not_found  # noqa: E402


def call(obj):
    buf = io.StringIO()
    with redirect_stdout(buf):
        ret = NULL_not_found(obj)
    return buf.getvalue(), ret


class TestNullNotFound(unittest.TestCase):
    def test_none(self):
        self.assertEqual(call(None), ("Nothing: None <class 'NoneType'>\n", 0))

    def test_nan(self):
        self.assertEqual(call(float("NaN")),
                         ("Cheese: nan <class 'float'>\n", 0))

    def test_zero(self):
        self.assertEqual(call(0), ("Zero: 0 <class 'int'>\n", 0))

    def test_empty(self):
        self.assertEqual(call(""), ("Empty: <class 'str'>\n", 0))

    def test_false(self):
        self.assertEqual(call(False), ("Fake: False <class 'bool'>\n", 0))

    def test_not_found(self):
        self.assertEqual(call("Brian"), ("Type not Found\n", 1))

    def test_float_zero_not_zero(self):
        self.assertEqual(call(0.0)[1], 1)


if __name__ == "__main__":
    unittest.main()
