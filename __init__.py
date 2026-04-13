"""Hide the stats block from Anki's deck browser main screen."""

from __future__ import annotations

from typing import Any

from aqt import gui_hooks
from aqt.deckbrowser import DeckBrowser


def _empty_stats(self: DeckBrowser, *args: Any, **kwargs: Any) -> str:
    """Return no HTML for Anki's built-in deck browser stats area."""
    return ""


def _clear_stats_content(deck_browser: DeckBrowser, content: Any) -> None:
    """Clear stats content assembled before the deck browser page is shown."""
    content.stats = ""


DeckBrowser._renderStats = _empty_stats

gui_hooks.deck_browser_will_render_content.append(_clear_stats_content)
