import logging
import os
from pathlib import Path

from asciify import VERSION
from asciify.cli import build_parser
from asciify.model.contrast import adjust_contrast
from asciify.model.edges import detect_edges
from asciify.model.loader import load_color, load_image
from asciify.render.ascii_map import map_to_chars
from asciify.render.png_export import render_to_image
from asciify.render.terminal import format_colored_rows

logging.basicConfig(
    level=logging.DEBUG if os.environ.get("DEBUG") else logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    datefmt="%Y-%m-%dT%H:%M:%S",
)
logger = logging.getLogger(__name__)

APP_NAME = "asciify"
_IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png"}


def _resolve_inputs(input_path: str) -> list[Path]:
    """Return a sorted list of image paths from a file or directory."""
    p = Path(input_path)
    if p.is_dir():
        return sorted(f for f in p.iterdir() if f.suffix.lower() in _IMAGE_EXTENSIONS)
    return [p]


def _convert(path: Path, args, out_dir: Path) -> None:
    grey = load_image(str(path), args.width)
    grey = adjust_contrast(grey, args.contrast, gamma=args.gamma)
    color = load_color(str(path), args.width)

    if args.mode == "edge":
        char_grid = detect_edges(grey)
    else:
        char_grid = map_to_chars(grey, style=args.style, invert=args.invert)

    rows = format_colored_rows(char_grid, color)
    for line in rows:
        print(line)

    plain_rows = ["".join(row) for row in char_grid]
    txt_path = out_dir / f"{path.stem}.txt"
    txt_path.write_text("\n".join(plain_rows), encoding="utf-8")
    logger.info("Text saved to %s", txt_path)

    png_path = (
        Path(args.output)
        if (args.output and not Path(args.input).is_dir())
        else out_dir / f"{path.stem}.png"
    )
    image = render_to_image(char_grid, invert=args.invert, color_array=color)
    image.save(png_path)
    logger.info("PNG saved to %s", png_path)


def main() -> None:
    logger.info("Starting %s v%s", APP_NAME, VERSION)

    parser = build_parser()
    args = parser.parse_args()

    out_dir = Path(args.outdir)
    out_dir.mkdir(exist_ok=True)

    inputs = _resolve_inputs(args.input)
    if not inputs:
        logger.warning("No images found at %s", args.input)
        return

    for path in inputs:
        logger.info("Converting %s", path.name)
        _convert(path, args, out_dir)


if __name__ == "__main__":
    main()
