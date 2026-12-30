"""Tests für die Schutzschichten gegen Testdaten in der Produktiv-Turso-DB."""

from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path
from typing import Any

import pytest
from src.config import settings as settings_module
from src.config.settings import load_app_settings
from src.domain.exceptions import StorageConnectionError, StorageError
from src.domain.models import GoogleAccountRecord
from src.security.crypto import (
    encrypt_secret,
    generate_encryption_key,
    has_valid_encrypted_token_format,
)
from src.security.sanitization import is_reserved_test_email
from src.storage.executor import StatementResult
from src.storage.repository import SqlBotRepository
from src.storage.turso_executor import TursoExecutor

_YAML = Path("config/settings.yaml")
_SECRETS_WITH_TURSO = {
    "TURSO_URL": "libsql://prod-db.turso.io",
    "TURSO_KEY": "prod-token",
}


def _load_with_secrets(monkeypatch: pytest.MonkeyPatch) -> Any:
    monkeypatch.setattr(
        settings_module, "_read_streamlit_secrets", lambda: dict(_SECRETS_WITH_TURSO)
    )
    return load_app_settings(yaml_path=_YAML, dotenv_path=None)


# --- Schicht 1: Config-Isolation ---


def test_pytest_runtime_forces_local_db_despite_secrets(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    # PYTEST_CURRENT_TEST ist während des Testlaufs gesetzt.
    settings = _load_with_secrets(monkeypatch)
    assert settings.turso_url == ""
    assert settings.turso_key == ""
    assert settings.has_turso_configured is False


@pytest.mark.parametrize(
    "env",
    [
        {"YTBOT_FORCE_LOCAL_DB": "1"},
        {"TURSO_URL": ""},
        {"LOCAL_DB_PATH": "preview.db"},
    ],
)
def test_explicit_local_signals_disable_turso(
    monkeypatch: pytest.MonkeyPatch, env: dict[str, str]
) -> None:
    monkeypatch.delenv("PYTEST_CURRENT_TEST", raising=False)
    for key, value in env.items():
        monkeypatch.setenv(key, value)
    settings = _load_with_secrets(monkeypatch)
    assert settings.turso_url == ""
    assert settings.turso_key == ""


def test_explicit_turso_url_keeps_remote_db(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("PYTEST_CURRENT_TEST", raising=False)
    monkeypatch.setenv("LOCAL_DB_PATH", "preview.db")
    monkeypatch.setenv("TURSO_URL", "libsql://prod-db.turso.io")
    monkeypatch.setenv("TURSO_KEY", "prod-token")
    settings = _load_with_secrets(monkeypatch)
    assert settings.turso_url == "libsql://prod-db.turso.io"
    assert settings.has_turso_configured is True


def test_pytest_skips_default_dotenv_and_streamlit_secrets(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    calls: list[Any] = []
    monkeypatch.setattr(
        settings_module, "load_dotenv", lambda *a, **kw: calls.append((a, kw)) or True
    )
    load_app_settings(yaml_path=_YAML)  # Default: dotenv_path=".env"
    assert calls == []
    assert settings_module.is_pytest_runtime() is True


# --- Schicht 2: Pytest-Netzwerk-Blocker ---


def test_turso_executor_blocks_unmocked_http_under_pytest() -> None:
    executor = TursoExecutor("libsql://prod-db.turso.io", "prod-token")
    try:
        with pytest.raises(StorageConnectionError, match="Pytest"):
            executor.execute("SELECT 1")
    finally:
        executor.close()


def test_turso_executor_allows_mocked_http_under_pytest(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    class FakeResp:
        status_code = 200

        @staticmethod
        def json() -> dict:
            return {
                "results": [
                    {
                        "type": "ok",
                        "response": {
                            "type": "execute",
                            "result": {
                                "cols": [{"name": "cnt"}],
                                "rows": [[{"type": "integer", "value": "1"}]],
                                "affected_row_count": 0,
                            },
                        },
                    }
                ]
            }

    executor = TursoExecutor("libsql://prod-db.turso.io", "prod-token")
    monkeypatch.setattr(executor._session, "post", lambda *a, **kw: FakeResp())
    try:
        assert executor.execute("SELECT 1 AS cnt").rows == [{"cnt": 1}]
    finally:
        executor.close()


# --- Schicht 3: Repository-Schreibschutz ---


class _FakeRemoteExecutor:
    """Remote-Executor-Attrappe: zeichnet Schreibzugriffe nur auf."""

    backend_name = "Turso Cloud (LibSQL)"
    is_remote = True

    def __init__(self) -> None:
        self.calls: list[tuple[str, Sequence[Any]]] = []

    def execute(self, sql: str, params: Sequence[Any] = ()) -> StatementResult:
        self.calls.append((sql, params))
        return StatementResult(rows=[], affected_rows=1)

    def execute_batch(
        self, statements: Sequence[tuple[str, Sequence[Any]]]
    ) -> list[StatementResult]:
        self.calls.extend(statements)
        return [StatementResult(rows=[], affected_rows=1) for _ in statements]

    def close(self) -> None:
        pass


def _remote_repo() -> tuple[SqlBotRepository, _FakeRemoteExecutor]:
    executor = _FakeRemoteExecutor()
    return SqlBotRepository(executor, initialize=False), executor  # type: ignore[arg-type]


def _account(email: str, token: str, account_id: str = "acc_real") -> GoogleAccountRecord:
    return GoogleAccountRecord(
        account_id=account_id,
        email=email,
        encrypted_refresh_token=token,
    )


def test_reserved_test_email_detection() -> None:
    for email in (
        "user@example.com",
        "user@sub.example.org",
        "user@foo.test",
        "user@bar.localhost",
        "user@localhost",
        "user@x.invalid",
        "USER@EXAMPLE.NET",
    ):
        assert is_reserved_test_email(email), email
    for email in ("user@gmail.com", "user@example-company.de", "keine-mail", ""):
        assert not is_reserved_test_email(email), email


def test_encrypted_token_format_check() -> None:
    blob = encrypt_secret("refresh-token", generate_encryption_key())
    assert has_valid_encrypted_token_format(blob)
    for bad in ("", "plaintext-token", "v1:kurz:kurz", "v2:AAAAAAAAAAAAAAAA:AAAAAAAAAAAAAAAAAAAAAA"):
        assert not has_valid_encrypted_token_format(bad), bad


def test_remote_upsert_blocks_test_email_and_plain_token() -> None:
    repo, executor = _remote_repo()
    valid_blob = encrypt_secret("refresh-token", generate_encryption_key())

    with pytest.raises(StorageError, match="Test-/Platzhalter"):
        repo.upsert_google_account(_account("seed@example.com", valid_blob))
    with pytest.raises(StorageError, match="unverschlüsseltes"):
        repo.upsert_google_account(_account("real@gmail.com", "plain-refresh-token"))
    with pytest.raises(StorageError, match="account_id"):
        repo.upsert_google_account(_account("real@gmail.com", valid_blob, account_id=" "))
    assert executor.calls == []

    repo.upsert_google_account(_account("real@gmail.com", valid_blob))
    assert executor.calls  # gültiges Konto geht durch


def test_remote_settings_block_test_email_to() -> None:
    repo, executor = _remote_repo()

    with pytest.raises(StorageError, match="Test-/Platzhalter"):
        repo.set_setting("email_to", "preview@example.com")
    with pytest.raises(StorageError, match="Test-/Platzhalter"):
        repo.save_runtime_settings(
            {"email_to": "preview@foo.test"}, account_id="acc_real"
        )
    assert executor.calls == []

    repo.set_setting("email_to", "real@gmail.com")
    repo.save_runtime_settings({"email_to": "real@gmail.com"}, account_id="acc_real")
    # Allowlist-Verhalten bleibt unverändert (kein Block auf diesem Schlüssel).
    repo.save_runtime_settings({"allowed_google_emails": "only-me@example.com"})
    assert executor.calls


def test_local_backend_allows_test_data(tmp_path: Path) -> None:
    from src.storage.sqlite_executor import SqliteExecutor

    repo = SqlBotRepository(SqliteExecutor(str(tmp_path / "local.db")))
    try:
        assert repo.is_remote is False
        repo.upsert_google_account(_account("seed@example.com", "plain-token"))
        repo.set_setting("email_to", "preview@example.com")
        assert repo.get_setting("email_to") == "preview@example.com"
    finally:
        repo.close()
