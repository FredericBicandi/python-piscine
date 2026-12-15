def give_bmi(
        height: list[int | float],
        weight: list[int | float]) -> list[int | float]:
    """Return the BMI (weight / height**2) for each height/weight pair."""
    bmi = []
    if len(height) != len(weight):
        raise ValueError("lists must be the same size")
    for h, w in zip(height, weight):
        if not isinstance(h, (int, float)) or not isinstance(w, (int, float)):
            raise TypeError("values must be int or float")
        elif h <= 0:
            raise ValueError("height must be positive")
        bmi.append(w / (h**2))
    return bmi


def apply_limit(bmi: list[int | float], limit: int) -> list[bool]:
    """Return True for each BMI strictly above limit, else False."""
    return [b > limit for b in bmi]
