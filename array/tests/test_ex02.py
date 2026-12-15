import io
import unittest
from contextlib import redirect_stdout
from helpers import load

load("ex02")
from load_image import ft_load  # noqa: E402


def call(path):
    buf = io.StringIO()
    with redirect_stdout(buf):
        ret = ft_load(path)
    return buf.getvalue(), ret


class TestLoadImage(unittest.TestCase):
    def test_landscape(self):
        out, arr = call("landscape.jpg")
        self.assertIn("The shape of image is: (257, 450, 3)", out)
        self.assertEqual(arr.shape, (257, 450, 3))
        self.assertEqual(list(arr[0][0]), [19, 42, 83])

    def test_missing_file(self):
        out, arr = call("nope.jpg")
        self.assertIsNone(arr)
        self.assertIn("Error", out)

    def test_not_image(self):
        out, arr = call("load_image.py")
        self.assertIsNone(arr)
        self.assertIn("Error", out)


if __name__ == "__main__":
    unittest.main()
