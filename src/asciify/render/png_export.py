import numpy as np
from PIL import Image, ImageDraw, ImageFont

from asciify.config.constants import DEFAULT_FONT, FALLBACK_FONT, FONT_SIZE


def _load_font(font_size: int) -> ImageFont.FreeTypeFont:
    for name in (DEFAULT_FONT, FALLBACK_FONT):
        try:
            return ImageFont.truetype(name, font_size)
        except OSError:
            continue
    return ImageFont.load_default()


def render_to_image(
    char_grid: np.ndarray,
    invert: bool = False,
    font_size: int = FONT_SIZE,
    color_array: np.ndarray | None = None,
) -> Image.Image:
    """Render a (H, W) U1 character array to a PIL RGB Image.

    color_array: optional (H, W, 3) uint8 RGB — colours each character with
    its original pixel colour. When None, uses white-on-black (or inverted).
    Returns the image; does not write to disk.
    """
    font = _load_font(font_size)
    bbox = font.getbbox("X")
    cell_w = bbox[2] - bbox[0]
    cell_h = bbox[3] - bbox[1]

    rows, cols = char_grid.shape
    bg = (255, 255, 255) if invert else (0, 0, 0)
    fg = (0, 0, 0) if invert else (255, 255, 255)

    image = Image.new("RGB", (cols * cell_w, rows * cell_h), color=bg)
    draw = ImageDraw.Draw(image)

    for r in range(rows):
        for c in range(cols):
            if color_array is not None:
                fill = tuple(int(v) for v in color_array[r, c])
            else:
                fill = fg
            draw.text((c * cell_w, r * cell_h), char_grid[r, c], font=font, fill=fill)

    return image
