import numpy as np
import pytest

from asciify.model.loader import load_image


def test_output_is_2d_uint8(tiny_png):
    result = load_image(tiny_png, target_width=20)
    assert result.ndim == 2
    assert result.dtype == np.uint8


def test_resize_square_image(tiny_png):
    result = load_image(tiny_png, target_width=10)
    assert result.shape[1] == 10
    assert result.shape[0] == 5  # 10 * 0.5 height ratio


def test_aspect_ratio_nonsquare(tmp_path):
    from PIL import Image

    img = Image.fromarray(np.zeros((100, 200), dtype=np.uint8), mode="L")
    path = tmp_path / "wide.png"
    img.save(path)
    result = load_image(str(path), target_width=100)
    assert result.shape[1] == 100
    assert result.shape[0] == 25  # 100 * (100/200) * 0.5


def test_missing_path_raises():
    with pytest.raises(FileNotFoundError):
        load_image("nonexistent_file.jpg", target_width=80)
