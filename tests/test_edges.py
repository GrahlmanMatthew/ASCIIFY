import numpy as np

from asciify.model.edges import detect_edges


def test_flat_image_all_spaces():
    flat = np.full((20, 20), 128, dtype=np.uint8)
    result = detect_edges(flat)
    assert np.all(result == " ")


def test_vertical_edge_produces_vertical_chars():
    img = np.zeros((40, 40), dtype=np.uint8)
    img[:, 20:] = 255
    result = detect_edges(img)
    assert "|" in result


def test_horizontal_edge_produces_horizontal_chars():
    img = np.zeros((40, 40), dtype=np.uint8)
    img[20:, :] = 255
    result = detect_edges(img)
    assert "-" in result


def test_output_shape_matches_input(tiny_grey):
    result = detect_edges(tiny_grey)
    assert result.shape == tiny_grey.shape


def test_output_dtype_is_unicode(tiny_grey):
    result = detect_edges(tiny_grey)
    assert result.dtype.kind == "U"
