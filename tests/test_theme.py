"""Unit and AppTest checks for native Light/Dark dual-theme support."""

from __future__ import annotations

import re
import tomllib
from pathlib import Path
from types import SimpleNamespace

import pytest
from src.config.settings import load_app_settings
from src.domain.models import DriveVideoFile, GoogleAccountRecord
from src.security.crypto import generate_encryption_key
from src.storage.repository import create_repository
from src.ui import app as ui_app
from src.ui import queue_dnd_css, styles, theme_sync, theme_sync_js
from streamlit.testing.v1 import AppTest


def _relative_luminance_hex(hex_color: str) -> float:
    clean = hex_color.strip().lstrip("#")
    assert len(clean) == 6, f"Expected #RRGGBB hex color, got {hex_color!r}"
    r = int(clean[0:2], 16) / 255.0
    g = int(clean[2:4], 16) / 255.0
    b = int(clean[4:6], 16) / 255.0
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def _parse_version_tuple(spec_line: str) -> tuple[int, ...]:
    match = re.search(r"streamlit>=([0-9]+(?:\.[0-9]+)*)", spec_line)
    assert match is not None, f"Could not parse streamlit version from {spec_line!r}"
    return tuple(int(part) for part in match.group(1).split("."))


def test_streamlit_config_dual_theme_and_dependencies() -> None:
    cfg = tomllib.loads(Path(".streamlit/config.toml").read_text(encoding="utf-8"))
    theme = cfg["theme"]
    assert theme.get("font") == "sans serif"
    for forbidden in (
        "base",
        "primaryColor",
        "backgroundColor",
        "secondaryBackgroundColor",
        "textColor",
        "linkColor",
    ):
        assert forbidden not in theme, f"[theme] must not define {forbidden!r}"

    required_keys = (
        "primaryColor",
        "backgroundColor",
        "secondaryBackgroundColor",
        "textColor",
        "linkColor",
    )
    for variant in ("dark", "light"):
        assert variant in theme, f"Missing [theme.{variant}] section"
        for key in required_keys:
            assert str(theme[variant].get(key, "")).startswith("#"), (
                f"[theme.{variant}].{key} must be a hex color"
            )

    assert _relative_luminance_hex(theme["dark"]["backgroundColor"]) < 0.2
    assert _relative_luminance_hex(theme["light"]["backgroundColor"]) > 0.85

    req_txt = Path("requirements.txt").read_text(encoding="utf-8")
    pyproject = Path("pyproject.toml").read_text(encoding="utf-8")
    assert _parse_version_tuple(req_txt) >= (1, 60, 0)
    assert _parse_version_tuple(pyproject) >= (1, 60, 0)


def test_css_tokens_shadow_dom_and_no_hardcoded_dark_inline_styles() -> None:
    css = styles._APP_CSS
    assert ":root {" in css
    assert ':root[data-app-theme="light"]' in css
    assert "--ytbot-link: #60A5FA;" in css
    assert "--ytbot-link: #0369A1;" in css
    for light_contrast_hex in ("#166534", "#92400E", "#991B1B"):
        assert light_contrast_hex in css
    assert "--ytq-card-bg:" in css
    assert 'button[kind="primary"] p' in css
    assert ".ytbot-theme-sync-bridge" in css
    assert "html.ytbot-theme-switching" in css
    # Do not override stApp background so luminance detection tracks Streamlit's native theme.
    assert '[data-testid="stApp"] {' not in css

    dnd_css = queue_dnd_css.QUEUE_DND_CSS
    for token_ref in (
        "var(--ytq-card-bg",
        "var(--ytq-text",
        "var(--ytq-sched-bg",
        "var(--ytq-today-bg",
        "var(--ytq-tomorrow-bg",
        "var(--ytq-btn-bg",
    ):
        assert token_ref in dnd_css

    inline_style_re = re.compile(r'style\s*=\s*["\'][^"\']*(#fff|#f8fafc|#e2e8f0|#94a3b8|rgba\()', re.IGNORECASE)
    offenders: list[str] = []
    for py_file in Path("src/ui").rglob("*.py"):
        if py_file.name in {"styles.py", "queue_dnd_css.py", "theme_sync_js.py"}:
            continue
        text = py_file.read_text(encoding="utf-8")
        for line_no, line in enumerate(text.splitlines(), start=1):
            if inline_style_re.search(line):
                offenders.append(f"{py_file}:{line_no}: {line.strip()}")
    assert offenders == []


def test_theme_sync_allowlist_js_hooks_and_defensive_mount(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert theme_sync.normalize_theme("light") == "light"
    assert theme_sync.normalize_theme(" LIGHT ") == "light"
    assert theme_sync.normalize_theme("dark") == "dark"
    assert theme_sync.normalize_theme("invalid") == "dark"
    assert theme_sync.normalize_theme(None) == "dark"

    js = theme_sync_js.THEME_SYNC_JS
    for required in (
        "MutationObserver",
        "colorScheme",
        "stActiveTheme-",
        "prefers-color-scheme",
        "dataset.appTheme",
        "requestAnimationFrame",
        "ytbot_theme_fallback",
    ):
        assert required in js

    app_src = Path("src/ui/app.py").read_text(encoding="utf-8")
    css_pos = app_src.index("inject_global_styles()")
    sync_pos = app_src.index("render_theme_sync_bridge()")
    auth_pos = app_src.index("enforce_google_authentication(")
    assert css_pos < sync_pos < auth_pos

    # Missing st.components.v2 must not raise.
    monkeypatch.setattr(theme_sync, "_COMPONENT_RENDERER", None)
    monkeypatch.setattr(theme_sync, "st", SimpleNamespace(components=SimpleNamespace()))
    theme_sync.render_theme_sync_bridge()

    # Raising component renderer must be caught cleanly.
    def _boom(**_kwargs: object) -> None:
        raise RuntimeError("component unavailable")

    monkeypatch.setattr(theme_sync, "_COMPONENT_RENDERER", _boom)
    theme_sync.render_theme_sync_bridge()


def test_theme_sync_apptest_login_and_authenticated_views(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    db_path = tmp_path / "theme_apptest.db"
    monkeypatch.setenv("LOCAL_DB_PATH", str(db_path))
    monkeypatch.delenv("TURSO_URL", raising=False)
    monkeypatch.setenv("GOOGLE_CLIENT_ID", "client-123.apps.googleusercontent.com")
    monkeypatch.setenv("GOOGLE_CLIENT_SECRET", "client-secret-xyz")
    monkeypatch.setenv("OAUTH_ENCRYPTION_KEY", generate_encryption_key())

    base = load_app_settings(yaml_path=Path("config/settings.yaml"), dotenv_path=None)
    repo = create_repository(base)
    try:
        acc = GoogleAccountRecord(
            account_id="acc_theme_1",
            email="theme@example.com",
            display_name="Theme User",
            youtube_channel_id="ch_theme_1",
            youtube_channel_title="Theme Channel",
            encrypted_refresh_token="enc_theme_1",
        )
        repo.upsert_google_account(acc, set_active=True)
        repo.upsert_staged_video(
            DriveVideoFile(
                drive_file_id="drv_theme_1",
                filename="theme_clip.mp4",
                mime_type="video/mp4",
                size_bytes=2048,
                width=1080,
                height=1920,
                duration_seconds=18.0,
            ),
            account_id=acc.account_id,
        )
    finally:
        repo.close()

    def _run_app() -> None:
        from src.ui.app import run_streamlit_app

        run_streamlit_app()

    # Login gate renders cleanly with theme sync bridge mounted before auth gate.
    ui_app._get_shared_repository.clear()
    login_app = AppTest.from_function(_run_app, default_timeout=20)
    login_app.run()
    assert not login_app.exception
    assert any("YouTube-Upload-Bot" in s.value for s in login_app.subheader)

    # All four authenticated views render cleanly.
    app = AppTest.from_function(_run_app, default_timeout=20)
    app.session_state["ytbot_logged_in_account_id"] = "acc_theme_1"
    for view_key in ("queue", "history", "manage", "settings"):
        app.query_params["view"] = view_key
        app.run()
        assert not app.exception, f"Exception on view={view_key}: {app.exception}"
    ui_app._get_shared_repository.clear()
