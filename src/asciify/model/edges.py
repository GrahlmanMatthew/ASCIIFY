import cv2
import numpy as np

from asciify.config.constants import EDGE_CHARS


def detect_edges(array: np.ndarray, threshold1: int = 100, threshold2: int = 200) -> np.ndarray:
    """Run Canny edge detection and return a (H, W) U1 character array.

    Gradient direction is perpendicular to the edge orientation, so the angle
    buckets map to the character that runs along the edge, not across it:
      0° gradient  → vertical edge   → |
      90° gradient → horizontal edge → -
    Returns (H, W) NumPy array dtype U1.
    """
    edges = cv2.Canny(array, threshold1, threshold2)

    gx = cv2.Sobel(array, cv2.CV_32F, 1, 0, ksize=3)
    gy = cv2.Sobel(array, cv2.CV_32F, 0, 1, ksize=3)
    angle = np.degrees(np.arctan2(gy, gx)) % 180

    char_grid = np.full(array.shape, " ", dtype="U1")

    is_edge = edges > 0
    char_grid[is_edge & ((angle < 22.5) | (angle >= 157.5))] = EDGE_CHARS["vertical"]
    char_grid[is_edge & (angle >= 22.5) & (angle < 67.5)] = EDGE_CHARS["diagonal_bck"]
    char_grid[is_edge & (angle >= 67.5) & (angle < 112.5)] = EDGE_CHARS["horizontal"]
    char_grid[is_edge & (angle >= 112.5) & (angle < 157.5)] = EDGE_CHARS["diagonal_fwd"]

    return char_grid
