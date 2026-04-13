"""Hide stats from Anki's deck browser main screen."""

from __future__ import annotations

from typing import Any

import aqt
from aqt import gui_hooks
from aqt.deckbrowser import DeckBrowser
from aqt.qt import QKeySequence, QShortcut


_STATS_SHORTCUTS = {"t", "shift+t"}
_STATS_TOOLBAR_ID = 'id="stats"'
_VISIBLE_DECK_BROWSER_BUTTONS = {"create"}


def _empty_stats(self: DeckBrowser, *args: Any, **kwargs: Any) -> str:
    """Return no HTML for Anki's built-in deck browser stats area."""
    return ""


def _clear_stats_content(deck_browser: DeckBrowser, content: Any) -> None:
    """Clear stats content assembled before the deck browser page is shown."""
    content.stats = ""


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


def _hide_extra_deck_browser_buttons() -> None:
    DeckBrowser.drawLinks = [
        link
        for link in DeckBrowser.drawLinks
        if len(link) > 1 and link[1] in _VISIBLE_DECK_BROWSER_BUTTONS
    ]


def _hide_top_stats_button(links: list[str], toolbar: Any) -> None:
    links[:] = [link for link in links if _STATS_TOOLBAR_ID not in link]


DeckBrowser._renderStats = _empty_stats
_hide_extra_deck_browser_buttons()

gui_hooks.deck_browser_will_render_content.append(_clear_stats_content)
gui_hooks.main_window_did_init.append(_disable_stats_shortcuts)
gui_hooks.top_toolbar_did_init_links.append(_hide_top_stats_button)
