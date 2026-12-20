from unittest import mock

import gi
import pytest

from safeeyes.model import BreakType


@pytest.fixture
def notification_plugin(monkeypatch):
    try:
        gi.require_version("Notify", "0.7")
    except ValueError:
        pytest.skip("Libnotify is unavailable")

    from safeeyes.plugins.notification import plugin

    monkeypatch.setattr(plugin, "notification", None)
    ctx = mock.Mock()
    plugin.init(ctx, {"pre_break_warning_time": 60}, {})
    warning = mock.Mock()
    monkeypatch.setattr(
        plugin.Notify.Notification, "new", mock.Mock(return_value=warning)
    )
    return plugin, ctx, warning


def test_notification_action(notification_plugin):
    plugin, ctx, warning = notification_plugin
    break_obj = mock.Mock(type=BreakType.SHORT_BREAK)
    plugin.on_pre_break(break_obj)

    warning.set_timeout.assert_called_once_with(60000)
    action, label, callback = warning.add_action.call_args.args
    assert label == "Take a break now"
    warning.show.assert_called_once_with()

    callback(warning, action)
    ctx.api.take_prepared_break.assert_called_once_with()

    plugin.on_start_break(break_obj)
    warning.close.assert_called_once_with()
    callback(warning, action)
    ctx.api.take_prepared_break.assert_called_once_with()


@pytest.mark.parametrize("cleanup", ["stop", "disable", "reschedule", "dismiss"])
def test_obsolete_notification_action(notification_plugin, cleanup):
    plugin, ctx, warning = notification_plugin
    break_obj = mock.Mock(type=BreakType.LONG_BREAK)
    plugin.on_pre_break(break_obj)
    action, _, callback = warning.add_action.call_args.args

    if cleanup == "stop":
        plugin.on_stop()
    elif cleanup == "disable":
        plugin.disable()
    elif cleanup == "reschedule":
        plugin.update_next_break(break_obj, None)
    else:
        signal, closed_callback = warning.connect.call_args.args
        assert signal == "closed"
        closed_callback(warning)

    assert plugin.notification is None
    callback(warning, action)
    ctx.api.take_prepared_break.assert_not_called()
