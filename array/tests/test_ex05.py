import unittest
import numpy as np
from helpers import load

load("ex05")
import pimp_image as p  # noqa: E402

ARR = np.array([[[10, 100, 200], [0, 255, 50]]], dtype=np.uint8)


class TestPimp(unittest.TestCase):
    def test_invert(self):
        np.testing.assert_array_equal(p.ft_invert(ARR), 255 - ARR)

    def test_red(self):
        r = p.ft_red(ARR)
        np.testing.assert_array_equal(r[:, :, 0], ARR[:, :, 0])
        self.assertFalse(r[:, :, 1:].any())

    def test_green(self):
        g = p.ft_green(ARR)
        np.testing.assert_array_equal(g[:, :, 1], ARR[:, :, 1])
        self.assertFalse(g[:, :, [0, 2]].any())

    def test_blue(self):
        b = p.ft_blue(ARR)
        np.testing.assert_array_equal(b[:, :, 2], ARR[:, :, 2])
        self.assertFalse(b[:, :, :2].any())

    def test_grey_channels_equal(self):
        g = p.ft_grey(ARR)
        np.testing.assert_array_equal(g[:, :, 0], g[:, :, 1])
        np.testing.assert_array_equal(g[:, :, 1], g[:, :, 2])

    def test_input_untouched(self):
        before = ARR.copy()
        for f in (p.ft_invert, p.ft_red, p.ft_green, p.ft_blue, p.ft_grey):
            f(ARR)
        np.testing.assert_array_equal(ARR, before)

    def test_doc(self):
        self.assertEqual(p.ft_invert.__doc__,
                         "Inverts the color of the image received.")


if __name__ == "__main__":
    unittest.main()
