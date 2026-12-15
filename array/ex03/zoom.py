from load_image import ft_load
from PIL import Image
import numpy as np
import matplotlib.pyplot as plt


def main():
    """Load the image, zoom on a 400x400 grey area, print and show it."""
    try:
        image = ft_load("animal.jpeg")
        if image is None:
            return
        print(image)

        new = image[100:500, 450:850]
        new = np.array(Image.fromarray(new).convert("L"))
        print(f"New shape after slicing: {new.shape}")
        print(new)
        plt.imshow(new, cmap="gray")
        plt.show()
    except Exception as e:
        print(f"error loading file image {e}")


if __name__ == "__main__":
    main()
