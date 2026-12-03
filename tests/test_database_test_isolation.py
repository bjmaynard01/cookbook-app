from __future__ import annotations

from types import SimpleNamespace

from sqlalchemy.pool import NullPool

from cookbook import db


def test_database_engine_uses_null_pool_in_pytest(monkeypatch) -> None:
    """Test connections must not outlive the short asyncio.run() loops."""
    db.get_session.cache_clear()
    db.get_engine.cache_clear()
    monkeypatch.setattr(
        db,
        "get_settings",
        lambda: SimpleNamespace(
            database_url="mysql+asyncmy://cookbook@127.0.0.1/cookbook"
        ),
    )

    engine = db.get_engine()
    try:
        assert isinstance(engine.pool, NullPool)
    finally:
        db.get_session.cache_clear()
        db.get_engine.cache_clear()
