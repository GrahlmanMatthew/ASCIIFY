import numpy as np
from PIL import Image

from asciify.render.png_export import render_to_image


def _make_grid(rows: int, cols: int, char: str = "X") -> np.ndarray:
    return np.full((rows, cols), char, dtype="U1")


def test_returns_pil_rgb_image():
    grid = _make_grid(4, 4)
    result = render_to_image(grid)
    assert isinstance(result, Image.Image)
    assert result.mode == "RGB"


def test_output_dimensions_scale_with_grid():
    grid_small = _make_grid(2, 2)
    grid_large = _make_grid(4, 8)
    small = render_to_image(grid_small)
    large = render_to_image(grid_large)
    assert large.width > small.width
    assert large.height > small.height


def test_dark_background_default():
    grid = _make_grid(4, 4, " ")
    image = render_to_image(grid, invert=False)
    pixel = image.getpixel((0, 0))
    assert pixel == (0, 0, 0)


def test_light_background_when_inverted():
    grid = _make_grid(4, 4, " ")
    image = render_to_image(grid, invert=True)
    pixel = image.getpixel((0, 0))
    assert pixel == (255, 255, 255)


def test_color_array_uses_palette_colors():
    from asciify.config.constants import ANSI_PALETTE_RGB

    grid = _make_grid(2, 2, "X")
    colors = np.full((2, 2, 3), [255, 0, 0], dtype=np.uint8)
    image = render_to_image(grid, color_array=colors)
    assert image.mode == "RGB"
    # Background pixel should still be black
    assert image.getpixel((0, 0)) == (0, 0, 0) or tuple(image.getpixel((0, 0))) in set(
        map(tuple, ANSI_PALETTE_RGB)
    )
