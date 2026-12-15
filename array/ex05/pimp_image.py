import numpy as np
import matplotlib.pyplot as plt


def show(arr: np.ndarray):
    """Displays the image."""
    plt.imshow(arr)
    plt.show()


def ft_invert(array: np.ndarray) -> np.ndarray:
    """Inverts the color of the image received."""
    new_arr = 255 - array
    show(new_arr)
    return new_arr


def ft_red(array: np.ndarray) -> np.ndarray:
    """Keeps only the red channel of the image."""
    new_arr = array.copy()
    new_arr[:, :, 1] = new_arr[:, :, 1] * 0
    new_arr[:, :, 2] = new_arr[:, :, 2] * 0
    show(new_arr)
    return new_arr


def ft_green(array: np.ndarray) -> np.ndarray:
    """Keeps only the green channel of the image."""
    new_arr = array.copy()
    new_arr[:, :, 0] = new_arr[:, :, 0] - new_arr[:, :, 0]
    new_arr[:, :, 2] = new_arr[:, :, 2] - new_arr[:, :, 2]
    show(new_arr)
    return new_arr


def ft_blue(array: np.ndarray) -> np.ndarray:
    """Keeps only the blue channel of the image."""
    new_arr = array.copy()
    new_arr[:, :, 0] = 0
    new_arr[:, :, 1] = 0
    show(new_arr)
    return new_arr


def ft_grey(array: np.ndarray) -> np.ndarray:
    """Converts the image to grey."""
    new_arr = array.copy()
    grey = new_arr[:, :, 0] / 1
    new_arr[:, :, 0] = grey
    new_arr[:, :, 1] = grey
    new_arr[:, :, 2] = grey
    show(new_arr)
    return new_arr
