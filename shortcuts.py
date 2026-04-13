"""Shortcut customizations."""

from __future__ import annotations

import aqt
from aqt import gui_hooks
from aqt.qt import QKeySequence, QShortcut


_STATS_SHORTCUTS = {"t", "shift+t"}
_installed = False


def setup_shortcuts() -> None:
    global _installed

    if _installed:
        return

    # Global shortcuts are created before add-ons are loaded, so wait until the
    # main window is ready and disable the matching QShortcut objects in place.
    gui_hooks.main_window_did_init.append(_disable_stats_shortcuts)
    _installed = True


def _shortcut_text(shortcut: QShortcut) -> str:
    try:
        # PyQt6 exposes the enum under SequenceFormat; older bindings keep the
        # value directly on QKeySequence.
        text = shortcut.key().toString(QKeySequence.SequenceFormat.PortableText)
    except AttributeError:
        text = shortcut.key().toString(QKeySequence.PortableText)

    return text.lower()


def _disable_stats_shortcuts() -> None:
    if not aqt.mw:
        return

    for shortcut in aqt.mw.findChildren(QShortcut):
        if _shortcut_text(shortcut) in _STATS_SHORTCUTS:
            shortcut.setEnabled(False)
