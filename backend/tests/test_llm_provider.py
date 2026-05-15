import pytest

from app.agents.provider import FakeLLMProvider, OpenAICompatibleLLMProvider, get_llm_provider
from app.core.config import settings


def test_default_llm_provider_is_fake(monkeypatch):
    monkeypatch.setattr(settings, "llm_provider", "fake")
    provider = get_llm_provider()
    assert isinstance(provider, FakeLLMProvider)


def test_openai_compatible_provider_requires_api_key(monkeypatch):
    monkeypatch.setattr(settings, "llm_provider", "openai_compatible")
    monkeypatch.setattr(settings, "llm_api_key", None)
    with pytest.raises(RuntimeError, match="IDEAFORGE_LLM_API_KEY"):
        get_llm_provider()


def test_openai_compatible_provider_factory(monkeypatch):
    monkeypatch.setattr(settings, "llm_provider", "openai_compatible")
    monkeypatch.setattr(settings, "llm_api_key", "test-key")
    monkeypatch.setattr(settings, "llm_model", "test-model")
    monkeypatch.setattr(settings, "llm_base_url", "https://example.test/v1")
    provider = get_llm_provider()
    assert isinstance(provider, OpenAICompatibleLLMProvider)
    assert provider.model == "test-model"
