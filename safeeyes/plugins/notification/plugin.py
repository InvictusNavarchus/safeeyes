# Safe Eyes is a utility to remind you to take break frequently
# to protect your eyes from eye strain.

# Copyright (C) 2017  Gobinath

# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.

# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.

# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <http://www.gnu.org/licenses/>.

import logging

import gi
from safeeyes.ui.preparation_overlay import PreparationOverlay

gi.require_version("GLib", "2.0")
from gi.repository import GLib

"""
Safe Eyes Notification plugin
"""

overlay: PreparationOverlay | None = None
pending_show_id: int | None = None
context = None
warning_time = 10


def init(ctx, safeeyes_config, plugin_config):
    """Initialize the plugin."""
    global context
    global warning_time
    logging.debug("Initialize Notification plugin")
    _close_overlay()
    context = ctx
    warning_time = safeeyes_config.get("pre_break_warning_time")


def on_pre_break(break_obj):
    """Show preparation only after the scheduler has armed its timeout."""
    global pending_show_id
    _close_overlay()
    if warning_time > 0:
        # Other pre-break hooks may still veto the break. Wait until they finish
        # and the scheduler has either armed the timeout or advanced the queue.
        pending_show_id = GLib.idle_add(_show_overlay, break_obj)


def _show_overlay(break_obj):
    global pending_show_id, overlay
    pending_show_id = None
    deadline = context.api.get_preparation_deadline()
    if deadline is None or deadline <= GLib.get_monotonic_time():
        return GLib.SOURCE_REMOVE

    try:
        overlay = PreparationOverlay(
            break_obj.type,
            deadline,
            warning_time,
            _take_break_now,
            context.api.get_preparation_postpone_duration(),
            _postpone_break,
        )
        overlay.show()
    except Exception:
        logging.exception("Failed to show the preparation overlay")
        _close_overlay()
    return GLib.SOURCE_REMOVE


def _take_break_now(current_overlay):
    if overlay is current_overlay:
        context.api.take_prepared_break()


def _postpone_break(current_overlay):
    if overlay is current_overlay:
        context.api.postpone_prepared_break()


def _close_overlay():
    global pending_show_id, overlay
    if pending_show_id is not None:
        GLib.source_remove(pending_show_id)
        pending_show_id = None
    if overlay is not None:
        current_overlay = overlay
        overlay = None
        current_overlay.close()


def on_start_break(break_obj):
    """Close the preparation overlay."""
    _close_overlay()


def on_postpone_preparation(break_obj):
    """Close the overlay immediately when the user postpones."""
    _close_overlay()


def update_next_break(break_obj, break_time):
    """Close an obsolete warning when the scheduler moves to another break."""
    _close_overlay()


def on_stop():
    _close_overlay()


def disable():
    _close_overlay()


def on_exit():
    """Release the preparation window and its refresh timer."""
    logging.debug("Stop Notification plugin")
    _close_overlay()
