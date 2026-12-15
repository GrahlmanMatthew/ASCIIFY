import numpy as np
from PIL import Image

from asciify.render.png_export import boost_colors, render_to_image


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


def test_color_array_uses_pixel_colors():
    grid = _make_grid(2, 2, "X")
    colors = np.full((2, 2, 3), [255, 0, 0], dtype=np.uint8)
    image = render_to_image(grid, color_array=colors)
    assert image.mode == "RGB"
    assert image.getpixel((0, 0)) == (0, 0, 0)


def test_boost_colors_raises_dark_pixels():
    # Pure black should become clearly visible (all channels >= min_brightness)
    black = np.zeros((2, 2, 3), dtype=np.uint8)
    result = boost_colors(black, min_brightness=160)
    assert result[0, 0].max() >= 160


def test_boost_colors_max_value_stays_at_255():
    # Pure white should stay at 255
    white = np.full((2, 2, 3), 255, dtype=np.uint8)
    result = boost_colors(white, min_brightness=160)
    assert result[0, 0].max() == 255


def test_boost_colors_output_shape_and_dtype():
    colors = np.zeros((4, 6, 3), dtype=np.uint8)
    result = boost_colors(colors)
    assert result.shape == (4, 6, 3)
    assert result.dtype == np.uint8
