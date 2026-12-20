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
from safeeyes.model import BreakType
from safeeyes.translations import translate as _

gi.require_version("Notify", "0.7")
from gi.repository import Notify

"""
Safe Eyes Notification plugin
"""

APPINDICATOR_ID = "safeeyes"
notification = None
context = None
warning_time = 10

Notify.init(APPINDICATOR_ID)


def init(ctx, safeeyes_config, plugin_config):
    """Initialize the plugin."""
    global context
    global warning_time
    logging.debug("Initialize Notification plugin")
    context = ctx
    warning_time = safeeyes_config.get("pre_break_warning_time")


def on_pre_break(break_obj):
    """Show the notification."""
    # Construct the message based on the type of the next break
    global notification
    _close_notification()
    logging.info("Show the notification")
    message = "\n"
    if break_obj.type == BreakType.SHORT_BREAK:
        message += _("Ready for a short break in %s seconds") % warning_time
    else:
        message += _("Ready for a long break in %s seconds") % warning_time

    notification = Notify.Notification.new(
        "Safe Eyes", message, icon="io.github.slgobinath.SafeEyes-enabled"
    )
    notification.set_timeout(warning_time * 1000)
    notification.add_action("take-break", _("Take a break now"), _take_break_now)
    notification.connect("closed", _on_closed)
    try:
        notification.show()
    except BaseException:
        notification = None
        logging.error("Failed to show the notification")


def _take_break_now(action_notification, action, user_data=None):
    if notification is action_notification:
        context.api.take_prepared_break()


def _on_closed(closed_notification):
    global notification
    if notification is closed_notification:
        notification = None


def _close_notification():
    global notification
    if notification is not None:
        current_notification = notification
        notification = None
        logging.info("Close pre-break notification")
        try:
            current_notification.close()
        except BaseException:
            # Some operating systems automatically close the notification.
            pass


def on_start_break(break_obj):
    """Close the notification."""
    _close_notification()


def update_next_break(break_obj, break_time):
    """Close an obsolete warning when the scheduler moves to another break."""
    _close_notification()


def on_stop():
    _close_notification()


def disable():
    _close_notification()


def on_exit():
    """Uninitialize the registered notification."""
    logging.debug("Stop Notification plugin")
    _close_notification()
    Notify.uninit()
