"""Top toolbar customizations."""

from __future__ import annotations

from typing import Any

from aqt import gui_hooks


_STATS_TOOLBAR_ID = 'id="stats"'


def setup_top_toolbar() -> None:
    gui_hooks.top_toolbar_did_init_links.append(_hide_stats_button)


def _hide_stats_button(links: list[str], toolbar: Any) -> None:
    links[:] = [link for link in links if _STATS_TOOLBAR_ID not in link]
