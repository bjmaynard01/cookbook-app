"""Test-only database engine configuration."""
from __future__ import annotations

from sqlalchemy.pool import NullPool

from cookbook import db


_create_async_engine = db.create_async_engine


def _create_async_engine_without_cross_loop_connections(url: str, **kwargs):
    """Prevent asyncmy connections from being reused across test event loops.

    Many database tests wrap their coroutine in ``asyncio.run()``, which closes
    its loop after each test. A pooled asyncmy connection belongs to the loop
    that opened it, so a later test can otherwise fail with "Future attached to
    a different loop". Keep this change in pytest's root conftest so production
    engine pooling remains unchanged.
    """
    kwargs.pop("pool_size", None)
    kwargs.pop("max_overflow", None)
    kwargs["poolclass"] = NullPool
    return _create_async_engine(url, **kwargs)


db.create_async_engine = _create_async_engine_without_cross_loop_connections
