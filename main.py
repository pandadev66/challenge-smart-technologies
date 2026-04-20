from typing import Union

Number = Union[int, float]


def sort(width: Number, height: Number, length: Number, mass: Number) -> str:
    """
    Classify a package and return the correct dispatch stack.

    Parameters
    ----------
    width, height, length : int | float
        Package dimensions in centimetres.
    mass : int | float
        Package mass in kilograms.

    Returns
    -------
    str
        One of: "STANDARD", "SPECIAL", "REJECTED"

    Rules
    -----
    Bulky  → volume >= 1_000_000 cm³  OR  any single dimension >= 150 cm
    Heavy  → mass >= 20 kg
    REJECTED  → bulky AND heavy
    SPECIAL   → bulky OR  heavy  (but not both)
    STANDARD  → neither bulky nor heavy
    """
    if any(not isinstance(v, (int, float)) for v in (width, height, length, mass)):
        raise TypeError("All inputs must be numeric (int or float).")
    if any(v < 0 for v in (width, height, length, mass)):
        raise ValueError("Dimensions and mass must be non-negative.")

    volume = width * height * length

    bulky = volume >= 1_000_000 or width >= 150 or height >= 150 or length >= 150
    heavy = mass >= 20

    if bulky and heavy:
        return "REJECTED"
    if bulky or heavy:
        return "SPECIAL"
    return "STANDARD"
