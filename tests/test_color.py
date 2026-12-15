import numpy as np
import pytest

from asciify.config.constants import ANSI_PALETTE_CODES, ANSI_PALETTE_RGB
from asciify.model.color import quantize_ansi_codes, quantize_colors


def test_quantize_colors_output_shape_and_dtype():
    colors = np.zeros((4, 6, 3), dtype=np.uint8)
    result = quantize_colors(colors)
    assert result.shape == (4, 6, 3)
    assert result.dtype == np.uint8


def test_quantize_colors_maps_to_palette_values():
    # Every output pixel must be one of the palette colours
    colors = np.random.randint(0, 256, (5, 5, 3), dtype=np.uint8)
    result = quantize_colors(colors)
    palette = set(map(tuple, ANSI_PALETTE_RGB))
    for row in result:
        for pixel in row:
            assert tuple(pixel) in palette


def test_quantize_colors_exact_palette_pixel_unchanged():
    # A pixel whose RGB is exactly in the palette maps to itself
    r, g, b = ANSI_PALETTE_RGB[0]
    exact = np.array([[[r, g, b]]], dtype=np.uint8)
    result = quantize_colors(exact)
    assert tuple(result[0, 0]) == (r, g, b)


def test_quantize_ansi_codes_output_shape():
    colors = np.zeros((3, 7, 3), dtype=np.uint8)
    result = quantize_ansi_codes(colors)
    assert result.shape == (3, 7)


def test_quantize_ansi_codes_values_are_valid_codes():
    colors = np.random.randint(0, 256, (4, 4, 3), dtype=np.uint8)
    result = quantize_ansi_codes(colors)
    valid = set(ANSI_PALETTE_CODES)
    for row in result:
        for code in row:
            assert code in valid


@pytest.mark.parametrize("idx", range(len(ANSI_PALETTE_RGB)))
def test_quantize_ansi_codes_exact_palette_pixel_gives_correct_code(idx):
    r, g, b = ANSI_PALETTE_RGB[idx]
    exact = np.array([[[r, g, b]]], dtype=np.uint8)
    result = quantize_ansi_codes(exact)
    assert result[0, 0] == ANSI_PALETTE_CODES[idx]
