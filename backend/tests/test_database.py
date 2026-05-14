from collections.abc import Generator

from sqlalchemy.engine import Engine
from sqlmodel import Session

from app.core.config import Settings
from app.core.database import create_database_engine, get_session


def test_create_database_engine_uses_settings_database_url():
    settings = Settings(database_url="sqlite:///./test.db")

    engine = create_database_engine(settings)

    assert isinstance(engine, Engine)
    assert str(engine.url) == "sqlite:///./test.db"


def test_sqlite_engine_sets_check_same_thread_false():
    settings = Settings(database_url="sqlite:///./test.db")

    engine = create_database_engine(settings)

    assert engine.url.get_backend_name() == "sqlite"
    assert engine.dialect.connect_args == {"check_same_thread": False}


def test_get_session_yields_sqlmodel_session():
    session_generator = get_session()

    assert isinstance(session_generator, Generator)

    session = next(session_generator)

    try:
        assert isinstance(session, Session)
    finally:
        try:
            next(session_generator)
        except StopIteration:
            pass
