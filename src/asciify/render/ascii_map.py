import numpy as np

from asciify.config.constants import STYLES


def map_to_chars(array: np.ndarray, style: str = "classic", invert: bool = False) -> np.ndarray:
    """Map a greyscale (H, W) uint8 array to a (H, W) U1 character array.

    Uses vectorised NumPy index lookup against the chosen style ramp.
    invert=True flips the ramp so bright pixels use dense characters.
    Returns (H, W) NumPy array dtype U1.
    """
    if style not in STYLES:
        raise ValueError(f"Unknown style: {style!r}. Choose from {list(STYLES)}")

    ramp = STYLES[style]
    ramp_chars = np.array(list(ramp), dtype="U1")

    indices = np.round(array / 255.0 * (len(ramp) - 1)).astype(int)
    indices = np.clip(indices, 0, len(ramp) - 1)

    if invert:
        indices = (len(ramp) - 1) - indices

    return ramp_chars[indices]
