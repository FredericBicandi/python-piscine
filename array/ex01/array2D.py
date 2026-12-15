import numpy as np


def slice_me(family: list, start: int, end: int) -> list:
    """Print the shape before/after slicing and return family[start:end]."""
    arr = np.array(family)
    print(f"My shape is : {arr.shape}")
    new = arr[start:end]
    print(f"My new shape is : {new.shape}")
    return new.tolist()
