import cv2
import numpy as np


def adjust_contrast(
    array: np.ndarray, mode: str, gamma: float = 1.0, clip_limit: float = 2.0
) -> np.ndarray:
    """Apply contrast enhancement to a greyscale (H, W) uint8 array.

    mode 'gamma': applies power-law curve via lookup table.
    mode 'clahe': Contrast Limited Adaptive Histogram Equalization.
    Returns (H, W) uint8 array.
    """
    if mode == "gamma":
        lut = (np.power(np.arange(256) / 255.0, 1.0 / gamma) * 255).astype(np.uint8)
        return cv2.LUT(array, lut)
    if mode == "clahe":
        clahe = cv2.createCLAHE(clipLimit=clip_limit, tileGridSize=(8, 8))
        return clahe.apply(array)
    raise ValueError(f"Unknown contrast mode: {mode!r}. Choose 'gamma' or 'clahe'.")
