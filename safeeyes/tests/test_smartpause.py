import datetime
from unittest import mock

from safeeyes.plugins.smartpause import plugin


def test_postponed_preparation_restores_normal_idle_monitoring(monkeypatch):
    monitor = mock.Mock()
    monkeypatch.setattr(plugin, "idle_monitor", monitor)
    monkeypatch.setattr(plugin, "idle_monitor_is_pre_break", True)
    monkeypatch.setattr(plugin, "pre_break_idle_start_time", datetime.datetime.now())
    monkeypatch.setattr(plugin, "idle_time", 5)
    plugin.on_postpone_preparation(mock.Mock())
    monitor.configuration_changed.assert_called_once_with(
        plugin._on_idle, plugin._on_resumed, 5
    )
    assert not plugin.idle_monitor_is_pre_break
    assert plugin.pre_break_idle_start_time is None
