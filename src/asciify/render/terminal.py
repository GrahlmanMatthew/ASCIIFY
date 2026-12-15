import numpy as np

from asciify.model.color import quantize_ansi_codes

_RESET = "\033[0m"


def format_colored_rows(char_grid: np.ndarray, color_array: np.ndarray) -> list[str]:
    """Colour each character using the nearest ANSI palette colour.

    Quantizes pixel colours to the 14-colour ANSI palette (same approach as
    the original implementation) so output uses vivid terminal colours rather
    than muted 24-bit values.

    char_grid:   (H, W) U1
    color_array: (H, W, 3) uint8 RGB
    Returns a list of H strings, one per row.
    """
    codes = quantize_ansi_codes(color_array)
    rows = []
    for r in range(char_grid.shape[0]):
        parts = [f"{codes[r, c]}{char_grid[r, c]}" for c in range(char_grid.shape[1])]
        rows.append("".join(parts) + _RESET)
    return rows
