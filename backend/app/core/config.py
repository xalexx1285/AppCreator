from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "IdeaForge AI Backend"
    app_env: str = "development"
    database_url: str = "sqlite:///./ideaforge.db"
    secret_key: str = "dev-only-change-me-dev-only-change-me-32bytes"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 60 * 24
    llm_provider: str = "fake"
    llm_api_key: str | None = None
    llm_model: str = "gpt-4o-mini"
    llm_base_url: str = "https://api.openai.com/v1"
    llm_timeout_seconds: int = 60

    model_config = SettingsConfigDict(env_prefix="IDEAFORGE_")


settings = Settings()
