import numpy as np

from asciify.render.terminal import format_colored_rows


def test_ansi_contains_rgb_escape():
    chars = np.array([["X"]], dtype="U1")
    colors = np.array([[[255, 0, 0]]], dtype=np.uint8)
    lines = format_colored_rows(chars, colors)
    assert "\033[38;2;255;0;0m" in lines[0]


def test_ansi_contains_character():
    chars = np.array([["@"]], dtype="U1")
    colors = np.array([[[0, 255, 0]]], dtype=np.uint8)
    lines = format_colored_rows(chars, colors)
    assert "@" in lines[0]


def test_ansi_reset_at_end_of_row():
    chars = np.array([["X"]], dtype="U1")
    colors = np.array([[[0, 0, 255]]], dtype=np.uint8)
    lines = format_colored_rows(chars, colors)
    assert lines[0].endswith("\033[0m")


def test_returns_one_string_per_row():
    chars = np.full((3, 5), ".", dtype="U1")
    colors = np.zeros((3, 5, 3), dtype=np.uint8)
    lines = format_colored_rows(chars, colors)
    assert len(lines) == 3
