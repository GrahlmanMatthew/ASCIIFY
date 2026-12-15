import cv2
import numpy as np

from asciify.config.constants import HEIGHT_RATIO


def _resize(img: np.ndarray, target_width: int) -> np.ndarray:
    orig_h, orig_w = img.shape[:2]
    new_w = target_width
    new_h = max(1, round(orig_h * (new_w / orig_w) * HEIGHT_RATIO))
    return cv2.resize(img, (new_w, new_h), interpolation=cv2.INTER_AREA)


def load_image(path: str, target_width: int) -> np.ndarray:
    """Load image from disk, convert to greyscale, resize to target width.

    Returns (H, W) uint8 array.
    """
    img = cv2.imread(path)
    if img is None:
        raise FileNotFoundError(f"Could not load image: {path}")
    grey = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    return _resize(grey, target_width)


def load_color(path: str, target_width: int) -> np.ndarray:
    """Load image from disk, convert to RGB, resize to same dims as load_image.

    Returns (H, W, 3) uint8 array in RGB order.
    """
    img = cv2.imread(path)
    if img is None:
        raise FileNotFoundError(f"Could not load image: {path}")
    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    return _resize(rgb, target_width)
