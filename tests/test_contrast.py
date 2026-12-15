import numpy as np
import pytest

from asciify.model.contrast import adjust_contrast


def test_gamma_identity(tiny_grey):
    result = adjust_contrast(tiny_grey, mode="gamma", gamma=1.0)
    np.testing.assert_array_equal(result, tiny_grey)


def test_gamma_darkens(tiny_grey):
    # gamma=0.5 → applies x^2 curve → pushes values toward 0
    result = adjust_contrast(tiny_grey, mode="gamma", gamma=0.5)
    assert result.mean() < tiny_grey.mean()


def test_gamma_brightens(tiny_grey):
    # gamma=2.0 → applies sqrt curve → pulls values toward 255
    result = adjust_contrast(tiny_grey, mode="gamma", gamma=2.0)
    assert result.mean() > tiny_grey.mean()


def test_clahe_returns_uint8(tiny_grey):
    result = adjust_contrast(tiny_grey, mode="clahe")
    assert result.dtype == np.uint8
    assert result.shape == tiny_grey.shape


def test_unknown_mode_raises(tiny_grey):
    with pytest.raises(ValueError, match="Unknown contrast mode"):
        adjust_contrast(tiny_grey, mode="invalid")
