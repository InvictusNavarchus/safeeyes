from unittest import mock
import pytest

from safeeyes.model import BreakType
from safeeyes.plugins.notification import plugin


@pytest.fixture
def notification_plugin(monkeypatch):
    monkeypatch.setattr(plugin, "overlay", None)
    monkeypatch.setattr(plugin, "pending_show_id", None)
    ctx = mock.Mock()
    ctx.api.get_preparation_deadline.return_value = 61_000_000
    ctx.api.get_preparation_postpone_duration.return_value = None
    monkeypatch.setattr(plugin.GLib, "get_monotonic_time", lambda: 1_000_000)
    monkeypatch.setattr(plugin.GLib, "idle_add", mock.Mock(return_value=123))
    monkeypatch.setattr(plugin.GLib, "source_remove", mock.Mock())
    plugin.init(ctx, {"pre_break_warning_time": 60}, {})
    overlay = mock.Mock()
    monkeypatch.setattr(plugin, "PreparationOverlay", mock.Mock(return_value=overlay))
    return ctx, overlay


def show_pending_overlay():
    callback, break_obj = plugin.GLib.idle_add.call_args.args
    assert callback(break_obj) == plugin.GLib.SOURCE_REMOVE


def test_preparation_overlay_action(notification_plugin):
    ctx, overlay = notification_plugin
    break_obj = mock.Mock(type=BreakType.SHORT_BREAK)
    plugin.on_pre_break(break_obj)

    plugin.PreparationOverlay.assert_not_called()
    show_pending_overlay()
    (break_type, deadline, duration, callback, postpone_duration, _) = (
        plugin.PreparationOverlay.call_args.args
    )
    assert break_type == BreakType.SHORT_BREAK
    assert deadline == 61_000_000
    assert duration == 60
    assert postpone_duration is None
    overlay.show.assert_called_once_with()

    callback(overlay)
    ctx.api.take_prepared_break.assert_called_once_with()

    plugin.on_start_break(break_obj)
    overlay.close.assert_called_once_with()
    callback(overlay)
    ctx.api.take_prepared_break.assert_called_once_with()


def test_postpone_prepared_break_action(notification_plugin):
    ctx, overlay = notification_plugin
    ctx.api.get_preparation_postpone_duration.return_value = 300
    break_obj = mock.Mock(type=BreakType.SHORT_BREAK)
    plugin.on_pre_break(break_obj)
    show_pending_overlay()
    _, _, _, _, duration, postpone = plugin.PreparationOverlay.call_args.args
    assert duration == 300
    postpone(overlay)
    ctx.api.postpone_prepared_break.assert_called_once_with()

    plugin.on_postpone_preparation(break_obj)
    overlay.close.assert_called_once_with()
    postpone(overlay)
    ctx.api.postpone_prepared_break.assert_called_once_with()


@pytest.mark.parametrize(
    "cleanup", ["stop", "disable", "reschedule", "exit", "start", "postpone"]
)
@pytest.mark.parametrize("shown", [False, True])
def test_preparation_overlay_cleanup(notification_plugin, cleanup, shown):
    ctx, overlay = notification_plugin
    break_obj = mock.Mock(type=BreakType.LONG_BREAK)
    plugin.on_pre_break(break_obj)
    if shown:
        show_pending_overlay()

    if cleanup == "stop":
        plugin.on_stop()
    elif cleanup == "disable":
        plugin.disable()
    elif cleanup == "reschedule":
        plugin.update_next_break(break_obj, None)
    elif cleanup == "exit":
        plugin.on_exit()
    elif cleanup == "postpone":
        plugin.on_postpone_preparation(break_obj)
    else:
        plugin.on_start_break(break_obj)

    assert plugin.overlay is None
    assert plugin.pending_show_id is None
    if shown:
        overlay.close.assert_called_once_with()
        take_break = plugin.PreparationOverlay.call_args.args[3]
        postpone = plugin.PreparationOverlay.call_args.args[5]
        take_break(overlay)
        postpone(overlay)
    else:
        plugin.GLib.source_remove.assert_called_once_with(123)
        plugin.PreparationOverlay.assert_not_called()
    ctx.api.take_prepared_break.assert_not_called()
    ctx.api.postpone_prepared_break.assert_not_called()


@pytest.mark.parametrize("deadline", [None, 1_000_000])
def test_no_overlay_when_preparation_does_not_proceed(notification_plugin, deadline):
    ctx, _ = notification_plugin
    ctx.api.get_preparation_deadline.return_value = deadline
    plugin.on_pre_break(mock.Mock(type=BreakType.SHORT_BREAK))
    show_pending_overlay()
    plugin.PreparationOverlay.assert_not_called()


def test_no_overlay_when_warning_disabled(notification_plugin):
    ctx, _ = notification_plugin
    plugin.init(ctx, {"pre_break_warning_time": 0}, {})
    plugin.on_pre_break(mock.Mock(type=BreakType.SHORT_BREAK))
    plugin.GLib.idle_add.assert_not_called()
