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

    gui_hooks.main_window_did_init.append(_disable_stats_shortcuts)
    _installed = True


def _shortcut_text(shortcut: QShortcut) -> str:
    try:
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
