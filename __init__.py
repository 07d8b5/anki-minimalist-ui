"""Minimalist Anki main screen customizations."""

from __future__ import annotations

from .deck_browser import setup_deck_browser
from .shortcuts import setup_shortcuts
from .top_toolbar import setup_top_toolbar


setup_deck_browser()
setup_shortcuts()
setup_top_toolbar()
