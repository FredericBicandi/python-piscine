from PIL import Image
import numpy as np


def ft_load(path: str) -> np.ndarray:
    """Load a JPG/JPEG image, print its shape and return it as RGB array."""
    """this is a function to load an image given"""

    try:
        img = Image.open(path)
        if img.format != "JPEG":
            raise ValueError("only JPG/JPEG images are supported")
        arr = np.array(img.convert("RGB"))
        print(f"The shape of image is: {arr.shape}")
        return arr
    except FileNotFoundError:
        print(f"Error: file '{path}' not found")
    except Exception as e:
        print(f"Error: {e}")
