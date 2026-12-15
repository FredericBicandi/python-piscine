import unittest
from starting.tests.helpers import run, load

load("ex05")
from starting.ex05.building import arg_count  # noqa: E402

S = "ex05/building.py"
MANY = "AssertionError: more than one argument is provided\n"


class TestArgCount(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(
            arg_count("Hello World! 42"),
            {
                "upper letters": 2,
                "lower letters": 8,
                "punctuation marks": 1,
                "spaces": 2,
                "digits": 2,
            },
        )

    def test_empty(self):
        self.assertEqual(sum(arg_count("").values()), 0)


class TestBuildingScript(unittest.TestCase):
    def test_subject_example(self):
        out = run(
            S,
            "Python 3.0, released in 2008, was a major revision "
            "that is not completely backward-compatible with "
            "earlier versions. Python 2 was discontinued with "
            "version 2.7.18 in 2020.",
        )
        self.assertEqual(
            out,
            "The text contains 171 characters:\n"
            "2 upper letters\n121 lower letters\n"
            "8 punctuation marks\n25 spaces\n15 digits\n",
        )

    def test_stdin(self):
        out = run(S, stdin="Hello?\n")
        self.assertEqual(
            out,
            "What is the text to count?\n"
            "The text contains 7 characters:\n"
            "1 upper letters\n4 lower letters\n"
            "1 punctuation marks\n1 spaces\n0 digits\n",
        )

    def test_too_many(self):
        self.assertEqual(run(S, "a", "b"), MANY)


if __name__ == "__main__":
    unittest.main()
