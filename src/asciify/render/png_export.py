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
    char_grid: np.ndarray, invert: bool = False, font_size: int = FONT_SIZE
) -> Image.Image:
    """Render a (H, W) U1 character array to a PIL RGB Image.

    Returns the image; does not write to disk.
    """
    font = _load_font(font_size)
    bbox = font.getbbox("X")
    cell_w = bbox[2] - bbox[0]
    cell_h = bbox[3] - bbox[1]

    rows, cols = char_grid.shape
    img_w = cols * cell_w
    img_h = rows * cell_h

    bg = (255, 255, 255) if invert else (0, 0, 0)
    fg = (0, 0, 0) if invert else (255, 255, 255)

    image = Image.new("RGB", (img_w, img_h), color=bg)
    draw = ImageDraw.Draw(image)

    for r in range(rows):
        for c in range(cols):
            x = c * cell_w
            y = r * cell_h
            draw.text((x, y), char_grid[r, c], font=font, fill=fg)

    return image
