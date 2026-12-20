"""Tests for the user-facing installed version."""

from pathlib import Path

import pytest

from safeeyes import safeeyes


@pytest.mark.parametrize("personal_version", ["0.1.0", "0.1.0-4-g20cef74a-dirty"])
def test_display_personal_version(tmp_path, monkeypatch, personal_version):
    monkeypatch.setattr(safeeyes, "__file__", str(tmp_path / "safeeyes.py"))
    (tmp_path / "_personal_version.txt").write_text(
        personal_version + "\n", encoding="utf-8"
    )

    assert safeeyes._display_version("3.7.0") == (
        f"{personal_version}\nBased on upstream 3.7.0"
    )


def test_display_upstream_version(tmp_path: Path, monkeypatch):
    monkeypatch.setattr(safeeyes, "__file__", str(tmp_path / "safeeyes.py"))

    assert safeeyes._display_version("3.7.0") == "3.7.0"
