import numpy as np

from asciify.config.constants import ANSI_PALETTE_CODES, ANSI_PALETTE_RGB

_PALETTE = np.array(ANSI_PALETTE_RGB, dtype=np.float32)  # (N, 3)
_CODES = np.array(ANSI_PALETTE_CODES)                    # (N,)


def quantize_colors(color_array: np.ndarray) -> np.ndarray:
    """Map each pixel to its nearest ANSI palette colour by L1 distance.

    color_array: (H, W, 3) uint8 RGB
    Returns:     (H, W, 3) uint8 RGB using palette values only.
    """
    h, w, _ = color_array.shape
    flat = color_array.reshape(-1, 3).astype(np.float32)          # (H*W, 3)
    distances = np.abs(flat[:, None, :] - _PALETTE[None, :, :]).sum(axis=2)  # (H*W, N)
    nearest = distances.argmin(axis=1)                             # (H*W,)
    return _PALETTE[nearest].astype(np.uint8).reshape(h, w, 3)


def quantize_ansi_codes(color_array: np.ndarray) -> np.ndarray:
    """Map each pixel to the ANSI escape code of its nearest palette colour.

    color_array: (H, W, 3) uint8 RGB
    Returns:     (H, W) object array of ANSI escape code strings.
    """
    h, w, _ = color_array.shape
    flat = color_array.reshape(-1, 3).astype(np.float32)
    distances = np.abs(flat[:, None, :] - _PALETTE[None, :, :]).sum(axis=2)
    nearest = distances.argmin(axis=1)
    return _CODES[nearest].reshape(h, w)
