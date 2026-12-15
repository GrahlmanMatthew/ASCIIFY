"""Smoke test: package imports without error."""

import asciify


def test_package_version() -> None:
    assert asciify.VERSION == "1.0.0"
