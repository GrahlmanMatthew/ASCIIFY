import logging
import os
from pathlib import Path

from asciify import VERSION
from asciify.cli import build_parser
from asciify.model.contrast import adjust_contrast
from asciify.model.edges import detect_edges
from asciify.model.loader import load_image
from asciify.render.ascii_map import map_to_chars
from asciify.render.png_export import render_to_image

logging.basicConfig(
    level=logging.DEBUG if os.environ.get("DEBUG") else logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    datefmt="%Y-%m-%dT%H:%M:%S",
)
logger = logging.getLogger(__name__)

APP_NAME = "asciify"


def main() -> None:
    logger.info("Starting %s v%s", APP_NAME, VERSION)

    parser = build_parser()
    args = parser.parse_args()

    grey = load_image(args.input, args.width)
    grey = adjust_contrast(grey, args.contrast, gamma=args.gamma)

    if args.mode == "edge":
        char_grid = detect_edges(grey)
    else:
        char_grid = map_to_chars(grey, style=args.style, invert=args.invert)

    rows = ["".join(row) for row in char_grid]
    for line in rows:
        print(line)

    stem = Path(args.input).stem
    out_dir = Path("output")
    out_dir.mkdir(exist_ok=True)

    txt_path = out_dir / f"{stem}.txt"
    txt_path.write_text("\n".join(rows), encoding="utf-8")
    logger.info("Text saved to %s", txt_path)

    png_path = Path(args.output) if args.output else out_dir / f"{stem}.png"
    image = render_to_image(char_grid, invert=args.invert)
    image.save(png_path)
    logger.info("PNG saved to %s", png_path)


if __name__ == "__main__":
    main()
