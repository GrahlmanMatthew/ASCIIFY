import cv2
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


def boost_colors(color_array: np.ndarray, min_brightness: int = 160) -> np.ndarray:
    """Stretch the HSV value channel so all characters are visible on a black background.

    Remaps V from [0, 255] to [min_brightness, 255], preserving hue and saturation.
    Returns (H, W, 3) uint8 RGB array.
    """
    hsv = cv2.cvtColor(color_array, cv2.COLOR_RGB2HSV).astype(np.float32)
    hsv[:, :, 2] = min_brightness + hsv[:, :, 2] * (255 - min_brightness) / 255.0
    hsv = np.clip(hsv, 0, 255).astype(np.uint8)
    return cv2.cvtColor(hsv, cv2.COLOR_HSV2RGB)


def render_to_image(
    char_grid: np.ndarray,
    invert: bool = False,
    font_size: int = FONT_SIZE,
    color_array: np.ndarray | None = None,
) -> Image.Image:
    """Render a (H, W) U1 character array to a PIL RGB Image.

    Uses font metrics (ascent + descent) for line height and getlength() for
    character advance so rows pack tightly with no dead black rows between them.
    color_array: optional (H, W, 3) uint8 RGB — colours each character with
    its original pixel colour (brightness-boosted so dark chars remain visible).
    Returns the image; does not write to disk.
    """
    font = _load_font(font_size)
    ascent, descent = font.getmetrics()
    line_h = ascent + descent
    char_w = round(font.getlength("X"))

    rows, cols = char_grid.shape
    bg = (255, 255, 255) if invert else (0, 0, 0)
    fg = (0, 0, 0) if invert else (255, 255, 255)

    visible_colors = boost_colors(color_array) if color_array is not None else None

    image = Image.new("RGB", (cols * char_w, rows * line_h), color=bg)
    draw = ImageDraw.Draw(image)

    for r in range(rows):
        y = r * line_h
        for c in range(cols):
            x = c * char_w
            fill = tuple(int(v) for v in visible_colors[r, c]) if visible_colors is not None else fg
            draw.text((x, y), char_grid[r, c], font=font, fill=fill)

    return image
