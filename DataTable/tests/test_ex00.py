import unittest
from helpers import run


class TestLoadCsv(unittest.TestCase):
    def test_output(self):
        res = run("ex00/tester.py")
        self.assertEqual(res.returncode, 0)
        self.assertIn("Loading dataset of dimensions (195, 302)", res.stdout)
        self.assertIn("country", res.stdout)


if __name__ == "__main__":
    unittest.main()
