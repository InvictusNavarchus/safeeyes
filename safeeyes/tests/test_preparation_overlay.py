from unittest import mock

import pytest

from safeeyes.model import BreakType
from safeeyes.ui.preparation_overlay import GLib, PreparationOverlay
from gi.repository import Gdk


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


@pytest.mark.parametrize(
    "duration, label", [(None, None), (5, "Postpone 5 sec"), (300, "Postpone 5 min")]
)
def test_postpone_button_when_allowed(duration, label):
    if Gdk.Display.get_default() is None:
        pytest.skip("GTK display unavailable")
    on_take_break = mock.Mock()
    on_postpone = mock.Mock()
    overlay = PreparationOverlay(
        BreakType.SHORT_BREAK,
        GLib.get_monotonic_time() + 60_000_000,
        60,
        on_take_break,
        duration,
        on_postpone,
    )
    try:
        actions = overlay.stack.get_child_by_name("expanded").get_last_child()
        primary = actions.get_last_child()
        assert primary.get_label() == "Take a break now"
        if label is not None:
            secondary = actions.get_first_child()
            assert secondary.get_label() == label
            secondary.emit("clicked")
            on_postpone.assert_called_once_with(overlay)
        else:
            assert actions.get_first_child() is primary
            on_postpone.assert_not_called()
        primary.emit("clicked")
        on_take_break.assert_called_once_with(overlay)
    finally:
        overlay.close()
