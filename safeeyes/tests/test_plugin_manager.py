import gettext
import importlib
from unittest import mock

import pytest

from safeeyes.configuration import Config
from safeeyes.context import API, Context
from safeeyes.model import Break, BreakType
from safeeyes.plugin_manager import LoadedPlugin, PluginManager


@pytest.mark.parametrize(
    "globally_enabled, exercise_plugins, expected_count",
    [
        (False, ["limitconsecutiveskipping"], 0),
        (True, ["otherplugin"], 1),
    ],
)
def test_stop_break_respects_exercise_plugin_overrides(
    monkeypatch, globally_enabled, exercise_plugins, expected_count
):
    limiter = importlib.import_module("limitconsecutiveskipping.plugin")
    monkeypatch.setattr(limiter, "session", None)
    monkeypatch.setattr(limiter, "no_of_skipped_breaks", 0)
    monkeypatch.setattr(limiter, "enabled", True)
    stats = {"no_of_skipped_breaks": 1}
    ctx = Context(
        mock.Mock(spec=API),
        gettext.NullTranslations(),
        "0.0.0",
        {"plugin": {"limitconsecutiveskipping": stats}},
    )
    manager = PluginManager()
    manager.init(
        ctx,
        Config(
            {
                "plugins": [
                    {"id": "limitconsecutiveskipping", "enabled": globally_enabled}
                ]
            },
            {},
        ),
    )
    break_obj = Break(BreakType.SHORT_BREAK, "exercise", 5, 15, None, exercise_plugins)
    manager.start_break(break_obj)
    manager.stop_break()
    assert stats["no_of_skipped_breaks"] == expected_count


def test_postpone_preparation_continues_after_failed_plugin(monkeypatch):
    manager = PluginManager()
    first = mock.Mock(spec=LoadedPlugin, id="first")
    first.call_plugin_method_break_obj.side_effect = RuntimeError("cleanup failed")
    second = mock.Mock(spec=LoadedPlugin, id="second")
    monkeypatch.setattr(
        manager, "_PluginManager__plugins", {"first": first, "second": second}
    )

    break_obj = mock.Mock(spec=Break)
    assert manager.postpone_preparation(break_obj)
    second.call_plugin_method_break_obj.assert_called_once_with(
        "on_postpone_preparation", 1, break_obj
    )
