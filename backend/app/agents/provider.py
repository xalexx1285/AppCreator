import json
import urllib.request
from typing import Protocol, TypeVar

from pydantic import BaseModel

from app.agents.fixtures import fake_idea_discovery, fake_landing_page, fake_product_brief
from app.agents.schemas import IdeaDiscoveryOutput, LandingPageOutput, ProductBriefOutput
from app.core.config import settings


class LLMProvider(Protocol):
    def discover_ideas(self) -> IdeaDiscoveryOutput: ...

    def create_product_brief(self, idea_title: str) -> ProductBriefOutput: ...

    def create_landing_page(self, idea_title: str) -> LandingPageOutput: ...


class FakeLLMProvider:
    def discover_ideas(self) -> IdeaDiscoveryOutput:
        return fake_idea_discovery()

    def create_product_brief(self, idea_title: str) -> ProductBriefOutput:
        return fake_product_brief(idea_title)

    def create_landing_page(self, idea_title: str) -> LandingPageOutput:
        return fake_landing_page(idea_title)


OutputT = TypeVar("OutputT", bound=BaseModel)


class OpenAICompatibleLLMProvider:
    """Small OpenAI-compatible JSON provider without an SDK dependency."""

    def __init__(self, api_key: str, model: str, base_url: str, timeout_seconds: int = 60) -> None:
        self.api_key = api_key
        self.model = model
        self.base_url = base_url.rstrip("/")
        self.timeout_seconds = timeout_seconds

    def discover_ideas(self) -> IdeaDiscoveryOutput:
        return self._complete_json(
            IdeaDiscoveryOutput,
            """
            Generate exactly 10 realistic Android-first app ideas for a solo builder.
            Respond in German. Score each idea from 1-10 for market_score,
            feasibility_score, monetization_score, and set total_score to their sum.
            Avoid generic todo/chatbot ideas; prefer concrete niches and testable demand.
            """,
        )

    def create_product_brief(self, idea_title: str) -> ProductBriefOutput:
        return self._complete_json(
            ProductBriefOutput,
            f"""
            Create a concise MVP product brief in German for this app idea: {idea_title}.
            Include 3-7 MVP features and a realistic monetization approach.
            """,
        )

    def create_landing_page(self, idea_title: str) -> LandingPageOutput:
        return self._complete_json(
            LandingPageOutput,
            f"""
            Create German landing-page copy for this app idea: {idea_title}.
            Keep seo_description under 160 characters. Benefits must be concrete.
            """,
        )

    def _complete_json(self, output_model: type[OutputT], prompt: str) -> OutputT:
        schema = output_model.model_json_schema()
        body = {
            "model": self.model,
            "temperature": 0.7,
            "response_format": {"type": "json_object"},
            "messages": [
                {
                    "role": "system",
                    "content": (
                        "You generate only valid JSON matching the provided JSON Schema. "
                        "No markdown, no commentary, no extra keys."
                    ),
                },
                {
                    "role": "user",
                    "content": f"JSON Schema:\n{json.dumps(schema, ensure_ascii=False)}\n\nTask:\n{prompt.strip()}",
                },
            ],
        }
        request = urllib.request.Request(
            f"{self.base_url}/chat/completions",
            data=json.dumps(body).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
            },
            method="POST",
        )
        with urllib.request.urlopen(request, timeout=self.timeout_seconds) as response:
            payload = json.loads(response.read().decode("utf-8"))
        content = payload["choices"][0]["message"]["content"]
        return output_model.model_validate_json(content)


def get_llm_provider() -> LLMProvider:
    if settings.llm_provider == "openai_compatible":
        if not settings.llm_api_key:
            raise RuntimeError("IDEAFORGE_LLM_API_KEY is required when IDEAFORGE_LLM_PROVIDER=openai_compatible")
        return OpenAICompatibleLLMProvider(
            api_key=settings.llm_api_key,
            model=settings.llm_model,
            base_url=settings.llm_base_url,
            timeout_seconds=settings.llm_timeout_seconds,
        )
    return FakeLLMProvider()
