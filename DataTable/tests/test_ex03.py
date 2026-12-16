import unittest
from helpers import run


class TestProjectionLife(unittest.TestCase):
    def test_plot(self):
        """Opens the plot window; close it to finish the test."""
        res = run("ex03/projection_life.py")
        self.assertEqual(res.returncode, 0)
        self.assertIn("Loading dataset of dimensions", res.stdout)
        self.assertNotIn("Error", res.stdout)


if __name__ == "__main__":
    unittest.main()
