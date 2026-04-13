"""Top toolbar customizations."""

from __future__ import annotations

from typing import Any

from aqt import gui_hooks


_STATS_TOOLBAR_ID = 'id="stats"'
_installed = False


def setup_top_toolbar() -> None:
    global _installed

    if _installed:
        return

    # Toolbar links are generated as HTML strings, so filter the stock Stats
    # link by its stable id while leaving Decks/Add/Browse/Sync untouched.
    gui_hooks.top_toolbar_did_init_links.append(_hide_stats_button)
    _installed = True


def _hide_stats_button(links: list[str], toolbar: Any) -> None:
    links[:] = [link for link in links if _STATS_TOOLBAR_ID not in link]
