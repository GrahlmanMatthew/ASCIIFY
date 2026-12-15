# ASCIIFY

Converts images into ASCII art using Python and OpenCV.

[![CI](https://github.com/GrahlmanMatthew/ASCIIFY/actions/workflows/ci.yml/badge.svg)](https://github.com/GrahlmanMatthew/ASCIIFY/actions/workflows/ci.yml)
![GitHub release](https://img.shields.io/github/v/release/GrahlmanMatthew/ASCIIFY)

<!-- Demo: add side-by-side comparison image here before opening the PR -->

## How it works

Each pixel's brightness is mapped to a character whose visual density matches it — dark areas use dense characters like `@` and `#`, light areas use sparse ones like `.` and space. A contrast step (gamma or CLAHE) spreads the brightness range across the full character ramp before mapping, so the full character set gets used even on flat images.

The image is resized to the target character width, with the height scaled by 0.5 to compensate for the fact that terminal characters are roughly twice as tall as they are wide.

Edge mode runs Canny detection, then picks directional characters (`/ \ | -`) from the Sobel gradient angle to draw a line-art outline.

## Prerequisites

- Python 3.12+
- [uv](https://github.com/astral-sh/uv)

## Installation and setup

```bash
git clone https://github.com/GrahlmanMatthew/ASCIIFY.git
cd ASCIIFY
uv venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
uv pip install -e ".[dev]"
```

## Usage

```bash
python -m asciify inputs/gus.jpg
python -m asciify inputs/gus.jpg --width 80 --style detailed
python -m asciify inputs/gus.jpg --mode edge
python -m asciify inputs/gus.jpg --invert --output output/gus_light.png
```

## Configuration

| Flag | Default | Description |
|---|---|---|
| `--width` | `120` | Output width in characters |
| `--mode` | `image` | `image` or `edge` |
| `--style` | `classic` | `classic`, `detailed`, `block`, `halftone` |
| `--contrast` | `gamma` | `gamma` or `clahe` |
| `--gamma` | `1.0` | Gamma value (gamma mode) |
| `--invert` | off | Flip ramp for light backgrounds |
| `--output` | `output/<stem>.png` | Custom PNG output path |

Environment variable overrides: `ASCIIFY_WIDTH`, `ASCIIFY_STYLE`, `ASCIIFY_CONTRAST`, `ASCIIFY_GAMMA`, `ASCIIFY_MODE`.

## Running the tests

```bash
source .venv/bin/activate  # Windows: .venv\Scripts\activate
ruff check . && ruff format --check .
pytest
```
