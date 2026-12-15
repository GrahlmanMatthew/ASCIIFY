import numpy as np
import pytest
from PIL import Image

from asciify.cli import build_parser


@pytest.fixture()
def parser():
    return build_parser()


def test_defaults(parser, tmp_path):
    args = parser.parse_args([str(tmp_path / "img.jpg")])
    assert args.width == 120
    assert args.style == "classic"
    assert args.invert is False
    assert args.mode == "image"
    assert args.contrast == "gamma"


def test_invert_flag(parser, tmp_path):
    args = parser.parse_args([str(tmp_path / "img.jpg"), "--invert"])
    assert args.invert is True


def test_style_block(parser, tmp_path):
    args = parser.parse_args([str(tmp_path / "img.jpg"), "--style", "block"])
    assert args.style == "block"


def test_width(parser, tmp_path):
    args = parser.parse_args([str(tmp_path / "img.jpg"), "--width", "80"])
    assert args.width == 80


def test_mode_edge(parser, tmp_path):
    args = parser.parse_args([str(tmp_path / "img.jpg"), "--mode", "edge"])
    assert args.mode == "edge"


def test_batch_directory_resolves_images(tmp_path):
    from asciify.__main__ import _resolve_inputs

    for name in ("a.jpg", "b.png"):
        img = Image.fromarray(np.zeros((4, 4), dtype=np.uint8), mode="L")
        img.save(tmp_path / name)
    (tmp_path / "skip.txt").write_bytes(b"")

    results = _resolve_inputs(str(tmp_path))
    names = [p.name for p in results]
    assert "a.jpg" in names
    assert "b.png" in names
    assert "skip.txt" not in names
    assert len(results) == 2
