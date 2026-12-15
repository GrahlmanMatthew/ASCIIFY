"""Integration smoke tests: end-to-end pipeline via main()."""

import sys

import numpy as np
from PIL import Image


def test_single_file_text_output(tiny_png, tmp_path, capsys):
    from asciify.__main__ import main

    out_png = tmp_path / "out.png"
    sys.argv = [
        "asciify",
        tiny_png,
        "--output",
        str(out_png),
        "--outdir",
        str(tmp_path),
        "--width",
        "20",
    ]
    main()

    captured = capsys.readouterr()
    assert len(captured.out.strip()) > 0


def test_single_file_png_saved(tiny_png, tmp_path):
    from asciify.__main__ import main

    out_png = tmp_path / "out.png"
    sys.argv = [
        "asciify",
        tiny_png,
        "--output",
        str(out_png),
        "--outdir",
        str(tmp_path),
        "--width",
        "20",
    ]
    main()

    assert out_png.exists()
    img = Image.open(out_png)
    assert img.mode == "RGB"


def test_batch_directory_produces_one_file_per_image(tmp_path):
    from asciify.__main__ import main

    inputs_dir = tmp_path / "imgs"
    inputs_dir.mkdir()
    out_dir = tmp_path / "out"
    out_dir.mkdir()

    rng = np.random.default_rng(0)
    for name in ("alpha.png", "beta.png"):
        img = Image.fromarray(rng.integers(0, 255, (10, 10), dtype=np.uint8), mode="L")
        img.save(inputs_dir / name)

    sys.argv = ["asciify", str(inputs_dir), "--width", "10", "--outdir", str(out_dir)]
    main()

    pngs = {p.stem for p in out_dir.glob("*.png")}
    assert "alpha" in pngs
    assert "beta" in pngs
