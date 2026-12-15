import unittest
from helpers import run


class TestZoom(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.out = run("ex03/zoom.py")

    def test_original_shape(self):
        self.assertIn("The shape of image is: (768, 1024, 3)", self.out)

    def test_zoom_shape(self):
        self.assertIn("New shape after slicing: (400, 400)", self.out)


if __name__ == "__main__":
    unittest.main()
