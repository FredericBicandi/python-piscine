from load_image import ft_load
from PIL import Image
import numpy as np
import matplotlib.pyplot as plt


def main():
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
