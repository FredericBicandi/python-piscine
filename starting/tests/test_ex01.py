import unittest
from starting.tests.helpers import run


class TestFormatTime(unittest.TestCase):
    def test_output_format(self):
        lines = run("ex01/format_ft_time.py").splitlines()
        self.assertRegex(
            lines[0],
            r"^Seconds since January 1, 1970: [\d,]+\.\d{4} or "
            r"\d\.\d{2}e\+\d{2} in scientific notation$",
        )
        self.assertRegex(lines[1], r"^[A-Z][a-z]{2} \d{2} \d{4}$")


if __name__ == "__main__":
    unittest.main()
