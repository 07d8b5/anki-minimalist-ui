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
    buf = self._topLevelDragRow()
    current_deck_id = self._render_data.current_deck_id

    for child in top.children:
        buf += _render_minimal_deck_node(child, current_deck_id)

    return buf


def _render_minimal_deck_node(node: Any, current_deck_id: int) -> str:
    prefix = "+" if node.collapsed else "-"
    collapse = (
        f"<a class=collapse href=# onclick='return pycmd(\"collapse:{node.deck_id}\")'>{prefix}</a>"
        if node.children
        else "<span class=collapse></span>"
    )
    current_class = "deck current" if node.deck_id == current_deck_id else "deck"
    filtered_class = "filtered" if node.filtered else ""
    indent = "&nbsp;" * 6 * (node.level - 1)
    due_total = _deck_due_total(node)
    due_class = "zero-count" if not due_total else "review-count"

    row = (
        f"<tr class='{current_class}' id='{node.deck_id}' "
        f"onclick='if(event.shiftKey) return pycmd(\"select:{node.deck_id}\")'>"
        f"<td class=decktd colspan=5>{indent}{collapse}"
        f"<a class=\"deck {filtered_class}\" href=# "
        f"onclick=\"return pycmd('open:{node.deck_id}')\">"
        f"{html.escape(node.name)}</a></td>"
        f"<td align=end colspan=3><span class=\"{due_class}\">{due_total}</span></td>"
        f"<td align=center class=opts><a onclick='return pycmd(\"opts:{node.deck_id}\");'>"
        f"<img src='/_anki/imgs/gears.svg' class=gears></a></td></tr>"
    )

    if node.collapsed:
        return row

    children = "".join(
        _render_minimal_deck_node(child, current_deck_id) for child in node.children
    )
    return row + children


DeckBrowser._renderStats = _empty_stats
DeckBrowser._renderDeckTree = _render_minimal_deck_tree
_hide_extra_deck_browser_buttons()

gui_hooks.deck_browser_will_render_content.append(_clear_stats_content)
gui_hooks.main_window_did_init.append(_disable_stats_shortcuts)
gui_hooks.top_toolbar_did_init_links.append(_hide_top_stats_button)
