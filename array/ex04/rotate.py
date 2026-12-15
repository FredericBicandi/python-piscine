from load_image import ft_load
from PIL import Image
import numpy as np
import matplotlib.pyplot as plt


def transpose(arr: list) -> list:
    """Return the transpose of a 2D list (rows become columns)."""
    new = []
    for i in range(len(arr[0])):
        row = []
        for j in range(len(arr)):
            row.append(arr[j][i])
        new.append(row)
    return new


def main():
    """Load the image, cut a 400x400 grey square, transpose and show it."""
    try:
        image = ft_load("animal.jpeg")
        if image is None:
            return
        print(image)

        new = image[100:500, 450:850]
        new = np.array(Image.fromarray(new).convert("L"))
        print(f"New shape after slicing: {new.shape}")
        print(new)

        rotated = np.array(transpose(new))
        print(f"New shape after Transpose: {rotated.shape}")
        print(rotated)

        plt.imshow(rotated, cmap="gray")
        plt.show()
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
