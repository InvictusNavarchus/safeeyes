from unittest import mock

import pytest

from safeeyes.ui.preparation_overlay import GLib, PreparationOverlay


@pytest.mark.parametrize(
    "elapsed, expected, fraction",
    [(0, "01:00", 1.0), (12.2, "00:48", 47.8 / 60), (65, "00:00", 0.0)],
)
def test_countdown_displays_scheduler_deadline(
    monkeypatch, elapsed, expected, fraction
):
    overlay = PreparationOverlay.__new__(PreparationOverlay)
    overlay.deadline = 61_000_000
    overlay.duration = 60
    overlay.countdown = mock.Mock()
    overlay.compact_countdown = mock.Mock()
    overlay.progress = mock.Mock()
    monkeypatch.setattr(
        GLib, "get_monotonic_time", lambda: 1_000_000 + elapsed * 1_000_000
    )

    assert overlay._update_countdown() == GLib.SOURCE_CONTINUE
    assert expected in overlay.countdown.set_markup.call_args.args[0]
    assert expected in overlay.compact_countdown.set_markup.call_args.args[0]
    assert overlay.progress.set_fraction.call_args.args[0] == pytest.approx(fraction)


def test_close_request_collapses_and_can_be_restored():
    overlay = PreparationOverlay.__new__(PreparationOverlay)
    overlay.stack = mock.Mock()
    overlay.window = mock.Mock()

    assert overlay._on_close_request(overlay.window)
    overlay.stack.set_visible_child_name.assert_called_with("compact")
    overlay.window.set_default_size.assert_called_with(1, 1)
    overlay.window.destroy.assert_not_called()

    overlay._set_collapsed(False)
    overlay.stack.set_visible_child_name.assert_called_with("expanded")
    overlay.window.set_default_size.assert_called_with(300, 1)


def test_close_releases_the_countdown_source(monkeypatch):
    overlay = PreparationOverlay.__new__(PreparationOverlay)
    overlay._tick_id = 42
    overlay.window = mock.Mock()
    remove = mock.Mock()
    monkeypatch.setattr(GLib, "source_remove", remove)

    overlay.close()
    remove.assert_called_once_with(42)
    overlay.window.destroy.assert_called_once()
    assert overlay._tick_id is None
