import numpy as np

_RESET = "\033[0m"


def format_colored_rows(char_grid: np.ndarray, color_array: np.ndarray) -> list[str]:
    """Wrap each character in a 24-bit ANSI colour code using its pixel colour.

    char_grid:   (H, W) U1
    color_array: (H, W, 3) uint8 RGB
    Returns a list of H strings, one per row.
    """
    rows = []
    for r in range(char_grid.shape[0]):
        parts = []
        for c in range(char_grid.shape[1]):
            red, green, blue = (
                int(color_array[r, c, 0]),
                int(color_array[r, c, 1]),
                int(color_array[r, c, 2]),
            )
            parts.append(f"\033[38;2;{red};{green};{blue}m{char_grid[r, c]}")
        rows.append("".join(parts) + _RESET)
    return rows
