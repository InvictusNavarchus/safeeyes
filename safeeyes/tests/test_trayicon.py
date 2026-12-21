import gettext
from unittest import mock

from safeeyes.context import API, Context
from safeeyes.model import State
from safeeyes.plugins.trayicon import plugin


def test_prepare_break_menu_action(monkeypatch):
    api = mock.Mock(spec=API)
    api.has_breaks.return_value = True
    context = Context(api, gettext.NullTranslations(), "0.0.0", {})
    context.state = State.WAITING

    monkeypatch.setattr(plugin.Gio, "dbus_address_get_for_bus_sync", mock.Mock())
    monkeypatch.setattr(plugin.Gio.DBusConnection, "new_for_address_sync", mock.Mock())
    monkeypatch.setattr(plugin, "StatusNotifierItemService", mock.Mock())

    tray = plugin.TrayIcon(
        context,
        {
            "allow_disabling": True,
            "disable_options": [{"time": 30, "unit": "minute"}],
        },
    )
    items = tray.get_items()
    prepare_item = next(
        item for item in items if item.get("label") == "Prepare for a break now"
    )
    assert prepare_item["enabled"]

    flat_items = plugin.DBusMenuService.getItemsFlat(items, {})
    assert flat_items[prepare_item["id"]] is prepare_item
    disable_item = next(
        item for item in items if item.get("label") == "Disable Safe Eyes"
    )
    disable_option = disable_item["children"][0]
    assert flat_items[disable_option["id"]] is disable_option

    prepare_item["callback"]()
    api.prepare_break.assert_called_once_with()
    api.take_break.assert_not_called()

    context.state = State.PRE_BREAK
    prepare_item = next(
        item
        for item in tray.get_items()
        if item.get("label") == "Prepare for a break now"
    )
    assert not prepare_item["enabled"]


def test_postponed_preparation_restores_tray_state(monkeypatch):
    tray = mock.Mock()
    monkeypatch.setattr(plugin, "tray_icon", tray, raising=False)
    plugin.on_postpone_preparation(mock.Mock())
    tray.stop_animation.assert_called_once_with()
    tray.unlock_menu.assert_called_once_with()
