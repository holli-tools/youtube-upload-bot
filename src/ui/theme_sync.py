"""Invisible Components v2 observer syncing Streamlit's native Light/Dark theme."""

from __future__ import annotations

import logging
from typing import Any

import streamlit as st

from src.ui.theme_sync_js import THEME_SYNC_CSS, THEME_SYNC_HTML, THEME_SYNC_JS

logger = logging.getLogger(__name__)

ALLOWED_THEMES = frozenset({"light", "dark"})
_DEFAULT_THEME = "dark"
_COMPONENT_NAME = "ytbot_theme_sync_bridge"
_MOUNT_KEY = "ytbot_theme_sync_bridge"
_COMPONENT_RENDERER: Any = None


def normalize_theme(value: str | None) -> str:
    """Normalizes a theme label strictly against the allowed light/dark values."""
    if not isinstance(value, str):
        return _DEFAULT_THEME
    cleaned = value.strip().lower()
    return cleaned if cleaned in ALLOWED_THEMES else _DEFAULT_THEME


def _get_theme_sync_component() -> Any:
    global _COMPONENT_RENDERER
    if _COMPONENT_RENDERER is None and hasattr(st, "components") and hasattr(st.components, "v2"):
        _COMPONENT_RENDERER = st.components.v2.component(
            _COMPONENT_NAME,
            html=THEME_SYNC_HTML,
            css=THEME_SYNC_CSS,
            js=THEME_SYNC_JS,
            isolate_styles=False,
        )
    return _COMPONENT_RENDERER


def render_theme_sync_bridge() -> None:
    """Mounts the 0px theme sync observer once per page, before any auth gate."""
    try:
        component = _get_theme_sync_component()
        if component is None:
            return
        component(key=_MOUNT_KEY, data={"active": True}, height="content")
    except Exception as exc:
        logger.debug("Theme sync bridge could not be mounted: %s", exc)
