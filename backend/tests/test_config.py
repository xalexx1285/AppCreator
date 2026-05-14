from app.core.config import Settings


def test_settings_has_default_database_url():
    settings = Settings()

    assert settings.database_url == "sqlite:///./ideaforge.db"


def test_settings_reads_database_url_from_environment(monkeypatch):
    monkeypatch.setenv(
        "IDEAFORGE_DATABASE_URL",
        "postgresql+psycopg://user:pass@localhost:5432/ideaforge",
    )

    settings = Settings()

    assert settings.database_url == "postgresql+psycopg://user:pass@localhost:5432/ideaforge"
