import os

import numpy as np
import pytest
from PIL import Image

os.environ.setdefault("MPLBACKEND", "Agg")
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")


@pytest.fixture()
def tiny_grey() -> np.ndarray:
    """20×20 uint8 greyscale array with a gradient."""
    arr = np.tile(np.linspace(0, 255, 20, dtype=np.uint8), (20, 1))
    return arr


@pytest.fixture()
def tiny_png(tmp_path) -> str:
    """20×20 PNG on disk for loader tests."""
    img = Image.fromarray(np.tile(np.linspace(0, 255, 20, dtype=np.uint8), (20, 1)), mode="L")
    path = tmp_path / "tiny.png"
    img.save(path)
    return str(path)
