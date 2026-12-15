import numpy as np
import pytest

from asciify.config.constants import STYLES
from asciify.render.ascii_map import map_to_chars


def test_black_maps_to_densest_char():
    black = np.zeros((5, 5), dtype=np.uint8)
    result = map_to_chars(black, style="classic", invert=False)
    densest = STYLES["classic"][0]
    assert np.all(result == densest)


def test_white_maps_to_sparsest_char():
    white = np.full((5, 5), 255, dtype=np.uint8)
    result = map_to_chars(white, style="classic", invert=False)
    sparsest = STYLES["classic"][-1]
    assert np.all(result == sparsest)


def test_invert_reverses_mapping():
    black = np.zeros((5, 5), dtype=np.uint8)
    white = np.full((5, 5), 255, dtype=np.uint8)
    sparsest = STYLES["classic"][-1]
    densest = STYLES["classic"][0]
    assert np.all(map_to_chars(black, style="classic", invert=True) == sparsest)
    assert np.all(map_to_chars(white, style="classic", invert=True) == densest)


def test_output_shape_and_dtype(tiny_grey):
    result = map_to_chars(tiny_grey, style="classic")
    assert result.shape == tiny_grey.shape
    assert result.dtype.kind == "U"


@pytest.mark.parametrize("style", ["classic", "detailed", "block", "halftone"])
def test_all_styles_produce_valid_output(tiny_grey, style):
    result = map_to_chars(tiny_grey, style=style)
    assert result.shape == tiny_grey.shape
    assert result.dtype.kind == "U"
