"""Persistent countdown window displayed during break preparation."""

import math
from collections.abc import Callable
import logging
from typing import cast

import gi

from safeeyes.layer_shell import get_layer_shell
from safeeyes.model import BreakType
from safeeyes.translations import translate as _

gi.require_version("Gtk", "4.0")
from gi.repository import GLib, Gtk


class PreparationOverlay:
    """Display and collapse the scheduler's preparation countdown."""

    def __init__(
        self,
        break_type: BreakType,
        deadline: int,
        duration: int,
        on_take_break: Callable[["PreparationOverlay"], None],
        postpone_duration: int | None,
        on_postpone: Callable[["PreparationOverlay"], None],
    ) -> None:
        self.deadline = deadline
        self.duration = duration
        self._tick_id: int | None = None
        self.window = Gtk.Window(
            application=cast(Gtk.Application | None, Gtk.Application.get_default()),
            title=_("Safe Eyes — Break preparation"),
            resizable=False,
            deletable=False,
        )
        layer_shell = get_layer_shell()
        if layer_shell is not None:
            self.window.set_decorated(False)
            self.window.add_css_class("preparation_overlay")
            layer_shell.init_for_window(self.window)
            layer_shell.set_namespace(self.window, "safeeyes-preparation")
            layer_shell.set_layer(self.window, layer_shell.Layer.OVERLAY)
            layer_shell.set_keyboard_mode(self.window, layer_shell.KeyboardMode.NONE)
            layer_shell.set_exclusive_zone(self.window, 0)
            for edge in (layer_shell.Edge.BOTTOM, layer_shell.Edge.RIGHT):
                layer_shell.set_anchor(self.window, edge, True)
                layer_shell.set_margin(self.window, edge, 16)
        else:
            logging.debug("Layer shell unavailable; use a regular preparation window")

        self.stack = Gtk.Stack(hhomogeneous=False, vhomogeneous=False)
        self.window.set_child(self.stack)

        expanded = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=12)
        expanded.set_margin_top(16)
        expanded.set_margin_bottom(16)
        expanded.set_margin_start(16)
        expanded.set_margin_end(16)
        self.stack.add_named(expanded, "expanded")

        header = Gtk.Box(spacing=12)
        expanded.append(header)
        title = Gtk.Label(
            label=_("Upcoming short break")
            if break_type == BreakType.SHORT_BREAK
            else _("Upcoming long break"),
            hexpand=True,
            xalign=0,
        )
        title.add_css_class("heading")
        header.append(title)
        collapse = Gtk.Button(icon_name="window-minimize-symbolic")
        collapse.set_tooltip_text(_("Collapse countdown"))
        collapse.connect("clicked", lambda _: self._set_collapsed(True))
        header.append(collapse)

        self.countdown = Gtk.Label()
        expanded.append(self.countdown)
        self.progress = Gtk.ProgressBar()
        expanded.append(self.progress)

        take_break = Gtk.Button(label=_("Take a break now"))
        take_break.add_css_class("suggested-action")
        take_break.connect("clicked", lambda _: on_take_break(self))
        actions = Gtk.Box(spacing=8, homogeneous=True)
        if postpone_duration is not None:
            if postpone_duration % 60 == 0:
                label = _("Postpone %d min") % (postpone_duration // 60)
            else:
                label = _("Postpone %d sec") % postpone_duration
            postpone = Gtk.Button(label=label)
            postpone.connect("clicked", lambda _: on_postpone(self))
            actions.append(postpone)
        actions.append(take_break)
        expanded.append(actions)

        compact = Gtk.Button()
        compact.set_margin_top(6)
        compact.set_margin_bottom(6)
        compact.set_margin_start(6)
        compact.set_margin_end(6)
        compact.set_tooltip_text(_("Expand break countdown"))
        compact_content = Gtk.Box(spacing=8)
        compact_content.append(
            Gtk.Image.new_from_icon_name("io.github.slgobinath.SafeEyes-timer")
        )
        self.compact_countdown = Gtk.Label()
        compact_content.append(self.compact_countdown)
        compact_content.append(Gtk.Image.new_from_icon_name("view-restore-symbolic"))
        compact.set_child(compact_content)
        compact.connect("clicked", lambda _: self._set_collapsed(False))
        self.stack.add_named(compact, "compact")

        # Even a window-manager close request leaves an accessible timer.
        self.window.connect("close-request", self._on_close_request)
        self._set_collapsed(False)

    def _set_collapsed(self, collapsed: bool) -> None:
        self.stack.set_visible_child_name("compact" if collapsed else "expanded")
        self.window.set_default_size(1 if collapsed else 300, 1)

    def _on_close_request(self, _window: Gtk.Window) -> bool:
        self._set_collapsed(True)
        return True

    def _update_countdown(self) -> bool:
        # GLib's seconds-based scheduler may round its first timeout. Use its
        # actual ready time and cap the display at the configured warning length.
        remaining = min(
            self.duration,
            max(0.0, (self.deadline - GLib.get_monotonic_time()) / 1_000_000),
        )
        minutes, seconds = divmod(math.ceil(remaining), 60)
        text = f"{minutes:02d}:{seconds:02d}"
        self.countdown.set_markup(
            f'<span size="xx-large" weight="bold" font_family="monospace">{text}</span>'
        )
        self.compact_countdown.set_markup(f"<tt>{text}</tt>")
        self.progress.set_fraction(remaining / self.duration)
        return GLib.SOURCE_CONTINUE

    def show(self) -> None:
        """Show the timer and refresh both views from the same deadline."""
        self._update_countdown()
        self.window.set_visible(True)
        self._tick_id = GLib.timeout_add(200, self._update_countdown)

    def close(self) -> None:
        """Release the refresh timer and destroy the window."""
        if self._tick_id is not None:
            GLib.source_remove(self._tick_id)
            self._tick_id = None
        self.window.destroy()
