from collections.abc import Generator

from sqlmodel import Session, create_engine
from sqlalchemy.engine import Engine

from app.core.config import Settings, settings


def create_database_engine(app_settings: Settings) -> Engine:
    connect_args = {}
    if app_settings.database_url.startswith("sqlite"):
        connect_args = {"check_same_thread": False}

    engine = create_engine(app_settings.database_url, connect_args=connect_args)
    # Keep the effective connect args inspectable in tests and diagnostics.
    engine.dialect.connect_args = connect_args
    return engine


engine = create_database_engine(settings)


def get_session() -> Generator[Session, None, None]:
    with Session(engine) as session:
        yield session
