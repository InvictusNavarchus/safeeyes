import datetime

import pytest


@pytest.fixture
def healthstats_plugin(monkeypatch, time_machine):
    pytest.importorskip("croniter")
    from safeeyes.plugins.healthstats import plugin

    monkeypatch.setattr(plugin, "session", None)
    monkeypatch.setattr(plugin, "next_reset_time", None)
    monkeypatch.setattr(plugin, "start_time", None)
    time_machine.move_to(datetime.datetime(2026, 1, 2, 12), tick=False)
    return plugin


def test_restore_health_statistics(healthstats_plugin):
    ctx = {
        "session": {
            "plugin": {
                "healthstats": {
                    "breaks": 7,
                    "skipped_breaks": 2,
                    "screen_time": 3600,
                    "total_breaks": 20,
                    "next_reset_time": "2026-01-03 00:00:00",
                }
            }
        }
    }

    healthstats_plugin.init(ctx, {}, {})

    session = ctx["session"]["plugin"]["healthstats"]
    assert session["breaks"] == 7
    assert session["skipped_breaks"] == 2
    assert session["screen_time"] == 3600
    assert session["total_breaks"] == 20
    assert session["total_skipped_breaks"] == 0
    assert session["total_screen_time"] == 0
    assert session["total_resets"] == 0
    assert session["next_reset_time"] == "2026-01-03 00:00:00"


def test_restore_health_statistics_after_reset_time(healthstats_plugin):
    ctx = {
        "session": {
            "plugin": {
                "healthstats": {
                    "breaks": 7,
                    "skipped_breaks": 2,
                    "screen_time": 3600,
                    "total_breaks": 20,
                    "total_skipped_breaks": 3,
                    "total_screen_time": 7200,
                    "total_resets": 1,
                    "next_reset_time": "2026-01-02 00:00:00",
                }
            }
        }
    }

    healthstats_plugin.init(ctx, {}, {})

    session = ctx["session"]["plugin"]["healthstats"]
    assert session["breaks"] == 0
    assert session["skipped_breaks"] == 0
    assert session["screen_time"] == 0
    assert session["total_breaks"] == 27
    assert session["total_skipped_breaks"] == 5
    assert session["total_screen_time"] == 10800
    assert session["total_resets"] == 2
    assert session["next_reset_time"] == "2026-01-03 00:00:00"


def test_legacy_health_statistics(healthstats_plugin):
    ctx = {
        "session": {"plugin": {"healthstats": {"no_of_breaks": 7, "screen_time": 3600}}}
    }

    healthstats_plugin.init(ctx, {}, {})

    session = ctx["session"]["plugin"]["healthstats"]
    assert "no_of_breaks" not in session
    assert session["breaks"] == 0
    assert session["screen_time"] == 0


def test_invalid_reset_schedule_clears_saved_reset_time(healthstats_plugin):
    ctx = {
        "session": {
            "plugin": {"healthstats": {"next_reset_time": "2026-01-03 00:00:00"}}
        }
    }

    healthstats_plugin.init(ctx, {}, {"statistics_reset_cron": "invalid"})

    assert "next_reset_time" not in ctx["session"]["plugin"]["healthstats"]
    assert healthstats_plugin.next_reset_time is None
