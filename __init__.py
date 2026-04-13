"""Hide stats from Anki's deck browser main screen."""

from __future__ import annotations

import html
from typing import Any

import aqt
from aqt import gui_hooks
from aqt.deckbrowser import DeckBrowser
from aqt.qt import QKeySequence, QShortcut


_STATS_SHORTCUTS = {"t", "shift+t"}
_STATS_TOOLBAR_ID = 'id="stats"'
_VISIBLE_DECK_BROWSER_BUTTONS = {"create"}


def _deck_due_total(node: Any) -> int:
    return node.new_count + node.learn_count + node.review_count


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


def _render_minimal_deck_tree(self: DeckBrowser, top: Any) -> str:
    rows = "".join(_render_minimal_deck_node(child) for child in top.children)
    return f"""
<style>
.minimalist-deck-list {{
    display: flex;
    flex-direction: column;
    gap: 2px;
    margin: 1.5em auto 0;
    max-width: 48rem;
}}
.minimalist-deck-row {{
    align-items: center;
    display: flex;
    gap: 1rem;
    justify-content: space-between;
    min-height: 2rem;
}}
.minimalist-deck-name {{
    flex: 1 1 auto;
    overflow: hidden;
    text-align: left;
    text-overflow: ellipsis;
    white-space: nowrap;
}}
.minimalist-due-count {{
    flex: 0 0 auto;
    min-width: 3ch;
    text-align: right;
}}
</style>
<div class="minimalist-deck-list">
{rows}
</div>
"""


def _render_minimal_deck_node(node: Any) -> str:
    indent = max(node.level - 1, 0) * 1.25
    due_total = _deck_due_total(node)
    row = f"""
<div class="minimalist-deck-row">
    <a class="minimalist-deck-name" style="padding-left: {indent:.2f}rem;" href="#" onclick="return pycmd('open:{node.deck_id}')">{html.escape(node.name)}</a>
    <span class="minimalist-due-count">{due_total}</span>
</div>
"""

    children = "".join(_render_minimal_deck_node(child) for child in node.children)
    return row + children


DeckBrowser._renderStats = _empty_stats
DeckBrowser._renderDeckTree = _render_minimal_deck_tree
_hide_extra_deck_browser_buttons()

gui_hooks.deck_browser_will_render_content.append(_clear_stats_content)
gui_hooks.main_window_did_init.append(_disable_stats_shortcuts)
gui_hooks.top_toolbar_did_init_links.append(_hide_top_stats_button)
