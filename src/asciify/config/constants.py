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

DEFAULT_FONT = "cour.ttf"
FALLBACK_FONT = "DejaVuSansMono.ttf"
FONT_SIZE = 14
