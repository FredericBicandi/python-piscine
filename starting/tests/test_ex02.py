import io
import unittest
from contextlib import redirect_stdout
from starting.tests.helpers import load

load("ex02")
from find_ft_type import all_thing_is_obj  # noqa: E402


def call(obj):
    buf = io.StringIO()
    with redirect_stdout(buf):
        ret = all_thing_is_obj(obj)
    return buf.getvalue(), ret


class TestFindType(unittest.TestCase):
    def test_list(self):
        self.assertEqual(call([1])[0], "List: <class 'list'>\n")

    def test_tuple(self):
        self.assertEqual(call((1,))[0], "Tuple : <class 'tuple'>\n")

    def test_set(self):
        self.assertEqual(call({1})[0], "Set : <class 'set'>\n")

    def test_dict(self):
        self.assertEqual(call({"a": 1})[0], "Dict : <class 'dict'>\n")

    def test_str(self):
        self.assertEqual(call("Brian")[0],
                         "Brian is in the kitchen : <class 'str'>\n")

    def test_not_found(self):
        self.assertEqual(call(10)[0], "Type not found\n")

    def test_returns_42(self):
        self.assertEqual(call(10)[1], 42)


if __name__ == "__main__":
    unittest.main()
