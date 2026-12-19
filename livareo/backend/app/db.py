"""Accès PostgreSQL/PostGIS via SQLAlchemy 2."""
from collections.abc import Iterator

from sqlalchemy import create_engine, text
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from .config import get_settings


class Base(DeclarativeBase):
    pass


_engine = None
_SessionLocal: sessionmaker[Session] | None = None


def engine():
    global _engine, _SessionLocal
    if _engine is None:
        url = get_settings().database_url
        kwargs = {"connect_args": {"check_same_thread": False}} if url.startswith("sqlite") else {"pool_pre_ping": True}
        _engine = create_engine(url, **kwargs)
        _SessionLocal = sessionmaker(_engine, expire_on_commit=False)
    return _engine


def get_db() -> Iterator[Session]:
    engine()
    assert _SessionLocal is not None
    with _SessionLocal() as s:
        yield s


def init_db() -> None:
    """Crée les tables ; sur PostgreSQL, ajoute la colonne géographique PostGIS indexée."""
    from . import models  # noqa: F401  (enregistre les tables)

    eng = engine()
    if eng.dialect.name == "postgresql":
        with eng.begin() as c:
            c.execute(text("CREATE EXTENSION IF NOT EXISTS postgis"))
    Base.metadata.create_all(eng)
    if eng.dialect.name == "postgresql":
        with eng.begin() as c:
            c.execute(text(
                "ALTER TABLE stops ADD COLUMN IF NOT EXISTS geom geography(Point, 4326) "
                "GENERATED ALWAYS AS (CASE WHEN lat IS NOT NULL AND lng IS NOT NULL "
                "THEN ST_SetSRID(ST_MakePoint(lng, lat), 4326)::geography END) STORED"
            ))
            c.execute(text("CREATE INDEX IF NOT EXISTS stops_geom_idx ON stops USING GIST (geom)"))
