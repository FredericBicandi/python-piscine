from PIL import Image
import numpy as np
import matplotlib.pyplot as plt
from load_image import ft_load


def main():
    try:
        arr = ft_load("animal.jpeg")
        if arr is None:
            return
        print(arr)

        zoomed = arr[100:500, 450:850]
        gray = np.array(Image.fromarray(zoomed).convert("L"))
        gray = gray[:, :, np.newaxis]

        print(f"New shape after slicing: {gray.shape}")
        print(gray)

        plt.imshow(gray, cmap="gray")
        plt.show()
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
