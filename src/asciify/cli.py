import argparse

from asciify.config.settings import (
    DEFAULT_CONTRAST,
    DEFAULT_GAMMA,
    DEFAULT_MODE,
    DEFAULT_STYLE,
    OUTPUT_WIDTH,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="asciify",
        description="Convert an image (or all images in a directory) to ASCII art.",
    )
    parser.add_argument("input", help="Path to a source image or a directory of images")
    parser.add_argument(
        "--width", type=int, default=OUTPUT_WIDTH, help="Output width in characters"
    )
    parser.add_argument(
        "--mode", choices=["image", "edge"], default=DEFAULT_MODE, help="Conversion mode"
    )
    parser.add_argument(
        "--style",
        choices=["classic", "detailed", "block", "halftone"],
        default=DEFAULT_STYLE,
        help="Character style (image mode only)",
    )
    parser.add_argument(
        "--contrast",
        choices=["gamma", "clahe"],
        default=DEFAULT_CONTRAST,
        help="Contrast enhancement method",
    )
    parser.add_argument(
        "--gamma", type=float, default=DEFAULT_GAMMA, help="Gamma value (gamma mode only)"
    )
    parser.add_argument(
        "--invert", action="store_true", help="Invert for light-background terminals/output"
    )
    parser.add_argument("--output", default=None, help="Output PNG path (single-file mode only)")
    parser.add_argument(
        "--outdir", default="output", help="Directory for output files (default: output/)"
    )
    return parser
