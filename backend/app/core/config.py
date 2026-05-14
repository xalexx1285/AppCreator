from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "IdeaForge AI Backend"
    app_env: str = "development"
    database_url: str = "sqlite:///./ideaforge.db"
    secret_key: str = "dev-only-change-me-dev-only-change-me-32bytes"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 60 * 24

    model_config = SettingsConfigDict(env_prefix="IDEAFORGE_")


settings = Settings()
