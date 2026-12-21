"""Optional GTK4 layer-shell support for the preparation overlay."""

import ctypes
import importlib
import os

_preloaded = False


def preload_layer_shell() -> None:
    """Load the Wayland shim before GTK, when starting in a Wayland session."""
    global _preloaded
    if (
        "WAYLAND_DISPLAY" not in os.environ
        and os.environ.get("XDG_SESSION_TYPE") != "wayland"
    ):
        return
    try:
        # Fedora ships the versioned runtime library even without the -devel package.
        ctypes.CDLL("libgtk4-layer-shell.so.0", mode=ctypes.RTLD_GLOBAL)
    except OSError:
        return
    _preloaded = True


def get_layer_shell():
    """Return the optional introspection API if the compositor supports it."""
    if not _preloaded:
        return None

    import gi

    try:
        gi.require_version("Gtk4LayerShell", "1.0")
        layer_shell = importlib.import_module("gi.repository.Gtk4LayerShell")
    except (ImportError, ValueError):
        return None
    return layer_shell if layer_shell.is_supported() else None
