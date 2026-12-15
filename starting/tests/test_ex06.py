import unittest
from starting.tests.helpers import run, load

load("ex06")
from ft_filter import ft_filter  # noqa: E402

S = "ex06/ft_filterstring.py"


class TestFtFilter(unittest.TestCase):
    def test_same_as_filter(self):
        data = [0, 1, 2, 3, 4, 5]
        f = lambda x: x % 2  # noqa: E731
        self.assertEqual(list(ft_filter(f, data)), list(filter(f, data)))

    def test_none(self):
        data = [0, 1, "", "a", None, [], [1], False]
        self.assertEqual(list(ft_filter(None, data)),
                         list(filter(None, data)))

    def test_returns_iterator(self):
        it = ft_filter(None, [1, 2])
        self.assertEqual(next(it), 1)

    def test_doc(self):
        self.assertEqual(ft_filter.__doc__, filter.__doc__)


class TestFilterString(unittest.TestCase):
    def test_example(self):
        self.assertEqual(run(S, "Hello the World", "4"),
                         "['Hello', 'World']\n")

    def test_none_longer(self):
        self.assertEqual(run(S, "Hello the World", "99"), "[]\n")

    def test_multiple_spaces(self):
        self.assertEqual(run(S, "a   bb  ccc", "1"), "['bb', 'ccc']\n")

    def test_bad_number(self):
        self.assertEqual(run(S, "Hello", "abc"),
                         "AssertionError: the arguments are bad\n")

    def test_wrong_count(self):
        self.assertEqual(run(S, "Hello"),
                         "AssertionError: the arguments are bad\n")


if __name__ == "__main__":
    unittest.main()
