from app.agents.fixtures import fake_idea_discovery, fake_landing_page, fake_product_brief
from app.agents.schemas import IdeaDiscoveryOutput, LandingPageOutput, ProductBriefOutput


class FakeLLMProvider:
    def discover_ideas(self) -> IdeaDiscoveryOutput:
        return fake_idea_discovery()

    def create_product_brief(self, idea_title: str) -> ProductBriefOutput:
        return fake_product_brief(idea_title)

    def create_landing_page(self, idea_title: str) -> LandingPageOutput:
        return fake_landing_page(idea_title)
