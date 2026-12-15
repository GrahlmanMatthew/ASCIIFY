# Preserved from original project (brightness ramp, sparse → dense)
ASCII_CLASSIC = '`^",:;Il!i~+_-?][}{1)(|\\/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$'

ASCII_DETAILED = " .'`^\",:;Il!i><~+_-?][}{1)(|\\/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$"

ASCII_BLOCK = "█▓▒░ "

ASCII_HALFTONE = "●◉◎○ "

STYLES = {
    "classic": ASCII_CLASSIC,
    "detailed": ASCII_DETAILED,
    "block": ASCII_BLOCK,
    "halftone": ASCII_HALFTONE,
}

EDGE_CHARS = {
    "vertical": "|",
    "horizontal": "-",
    "diagonal_fwd": "/",
    "diagonal_bck": "\\",
}

# Characters are ~2× taller than wide; shrink row count to compensate
HEIGHT_RATIO = 0.5

# ANSI colour palette — (R, G, B) tuples and matching escape codes (same order).
# Black excluded: invisible on a black background.
ANSI_PALETTE_RGB = (
    (153, 0, 0),      # red
    (0, 166, 0),      # green
    (153, 153, 0),    # yellow
    (0, 0, 178),      # blue
    (191, 191, 191),  # white
    (188, 64, 188),   # magenta
    (166, 178, 0),    # cyan
    (0, 0, 255),      # bright blue
    (0, 229, 229),    # bright cyan
    (0, 217, 0),      # bright green
    (229, 0, 229),    # bright magenta
    (229, 0, 0),      # bright red
    (229, 229, 229),  # bright white
    (230, 230, 0),    # bright yellow
)
ANSI_PALETTE_CODES = (
    "\033[31m",  # red
    "\033[32m",  # green
    "\033[33m",  # yellow
    "\033[34m",  # blue
    "\033[37m",  # white
    "\033[35m",  # magenta
    "\033[36m",  # cyan
    "\033[94m",  # bright blue
    "\033[96m",  # bright cyan
    "\033[92m",  # bright green
    "\033[95m",  # bright magenta
    "\033[91m",  # bright red
    "\033[97m",  # bright white
    "\033[93m",  # bright yellow
)

DEFAULT_FONT = "cour.ttf"
FALLBACK_FONT = "DejaVuSansMono.ttf"
FONT_SIZE = 14
