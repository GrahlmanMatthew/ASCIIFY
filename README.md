# ASCIIFY

Converts images into ASCII art using Python and OpenCV.

[![CI](https://github.com/GrahlmanMatthew/ASCIIFY/actions/workflows/ci.yml/badge.svg)](https://github.com/GrahlmanMatthew/ASCIIFY/actions/workflows/ci.yml)
![GitHub release](https://img.shields.io/github/v/release/GrahlmanMatthew/ASCIIFY)

## Output

<table>
  <tr>
    <th>Original</th>
    <th>ASCII art</th>
  </tr>
  <tr>
    <td><img src="inputs/gus.jpg" width="400"/></td>
    <td><img src="output/gus.png" width="400"/></td>
  </tr>
  <tr>
    <td><img src="inputs/gizmo.jpg" width="400"/></td>
    <td><img src="output/gizmo.png" width="400"/></td>
  </tr>
</table>

## How it works

Each pixel's brightness is mapped to a character whose visual density matches it — dark areas use dense characters like `@` and `#`, light areas use sparse ones like `.` and space. A contrast step (CLAHE by default) spreads the brightness range across the full character ramp before mapping, so the full character set gets used even on flat images.

The image is resized to the target character width, with the height scaled by 0.5 to compensate for the fact that terminal characters are roughly twice as tall as they are wide. Character colours are drawn from the original image using true-colour ANSI codes in the terminal and direct RGB in the PNG.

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

**Single image** — prints coloured ASCII art to the terminal and saves a PNG to `output/`:

```bash
python -m asciify inputs/gus.jpg
```

**Custom width and style:**

```bash
python -m asciify inputs/gus.jpg --width 160 --style detailed
```

**Batch directory** — converts every image in a folder, one PNG per image:

```bash
python -m asciify inputs/
```

Output goes to `output/` by default; override with `--outdir`:

```bash
python -m asciify inputs/ --outdir results/
```

**Other options:**

```bash
python -m asciify inputs/gus.jpg --mode edge           # line-art outline
python -m asciify inputs/gus.jpg --invert              # light background
python -m asciify inputs/gus.jpg --output my_cat.png   # custom output path
```

## Configuration

| Flag | Default | Description |
|---|---|---|
| `--width` | `120` | Output width in characters |
| `--mode` | `image` | `image` or `edge` |
| `--style` | `classic` | `classic`, `detailed`, `block`, `halftone` |
| `--contrast` | `clahe` | `gamma` or `clahe` |
| `--gamma` | `1.0` | Gamma value (gamma mode only) |
| `--invert` | off | Flip ramp for light backgrounds |
| `--output` | `output/<stem>.png` | Custom PNG path (single image only) |
| `--outdir` | `output` | Output directory (single or batch) |

Environment variable overrides: `ASCIIFY_WIDTH`, `ASCIIFY_STYLE`, `ASCIIFY_CONTRAST`, `ASCIIFY_GAMMA`, `ASCIIFY_MODE`.

## Running the tests

```bash
source .venv/bin/activate  # Windows: .venv\Scripts\activate
ruff check . && ruff format --check .
pytest
```
