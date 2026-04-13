"""Deck browser main-screen customizations."""

from __future__ import annotations

import html
from typing import Any

from aqt import gui_hooks
from aqt.deckbrowser import DeckBrowser


_VISIBLE_DECK_BROWSER_BUTTONS = {"create"}
_installed = False


def setup_deck_browser() -> None:
    global _installed

    if _installed:
        return

    DeckBrowser._renderStats = _empty_stats
    DeckBrowser._renderDeckTree = _render_minimal_deck_tree
    _hide_extra_deck_browser_buttons()

    gui_hooks.deck_browser_will_render_content.append(_clear_stats_content)
    _installed = True


def _deck_due_total(node: Any) -> int:
    return node.new_count + node.learn_count + node.review_count


def _empty_stats(self: DeckBrowser, *args: Any, **kwargs: Any) -> str:
    """Return no HTML for Anki's built-in deck browser stats area."""
    return ""


def _clear_stats_content(deck_browser: DeckBrowser, content: Any) -> None:
    """Clear stats content assembled before the deck browser page is shown."""
    content.stats = ""


def _hide_extra_deck_browser_buttons() -> None:
    DeckBrowser.drawLinks = [
        link
        for link in DeckBrowser.drawLinks
        if len(link) > 1 and link[1] in _VISIBLE_DECK_BROWSER_BUTTONS
    ]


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
    due_html = (
        f'<span class="zero-count">{due_total}</span>' if not due_total else str(due_total)
    )

    # Keep Anki's native row markup so drag, collapse, current-row, and options
    # styling continue to behave like the stock deck browser.
    row = (
        f"<tr class='{current_class}' id='{node.deck_id}' "
        f"onclick='if(event.shiftKey) return pycmd(\"select:{node.deck_id}\")'>"
        f"<td class=decktd colspan=5>{indent}{collapse}"
        f"<a class=\"deck {filtered_class}\" href=# "
        f"onclick=\"return pycmd('open:{node.deck_id}')\">"
        f"{html.escape(node.name)}</a></td>"
        f"<td align=end colspan=3>{due_html}</td>"
        f"<td align=center class=opts><a onclick='return pycmd(\"opts:{node.deck_id}\");'>"
        f"<img src='/_anki/imgs/gears.svg' class=gears></a></td></tr>"
    )

    if node.collapsed:
        return row

    children = "".join(
        _render_minimal_deck_node(child, current_deck_id) for child in node.children
    )
    return row + children
