import os

OUTPUT_WIDTH = int(os.environ.get("ASCIIFY_WIDTH", "120"))
DEFAULT_STYLE = os.environ.get("ASCIIFY_STYLE", "classic")
DEFAULT_CONTRAST = os.environ.get("ASCIIFY_CONTRAST", "clahe")
DEFAULT_GAMMA = float(os.environ.get("ASCIIFY_GAMMA", "1.0"))
DEFAULT_MODE = os.environ.get("ASCIIFY_MODE", "image")
