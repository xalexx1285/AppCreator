from app.agents.schemas import IdeaDiscoveryOutput, LandingPageOutput, ProductBriefOutput


def fake_idea_discovery() -> IdeaDiscoveryOutput:
    ideas = []
    for index in range(1, 11):
        market = 7 + (index % 3)
        feasibility = 6 + (index % 4)
        monetization = 6 + (index % 5)
        ideas.append({
            "title": f"IdeaForge Idea {index}",
            "problem": "Indie builders need validated app ideas before spending months building.",
            "solution": f"A focused validation workflow for niche app idea {index}.",
            "target_audience": "Android-first indie makers and small product teams",
            "market_score": market,
            "feasibility_score": feasibility,
            "monetization_score": monetization,
            "total_score": market + feasibility + monetization,
        })
    return IdeaDiscoveryOutput(ideas=ideas)


def fake_product_brief(idea_title: str) -> ProductBriefOutput:
    return ProductBriefOutput(
        name=idea_title,
        one_liner=f"{idea_title} turns fuzzy ideas into validated product decisions.",
        target_user="Indie builders who want evidence before building",
        problem="Builders waste time on ideas with unclear demand.",
        solution="Generate a scoped MVP, landingpage, waitlist and validation report in one flow.",
        mvp_features=["Idea scoring", "Product brief generator", "Landingpage draft", "Waitlist capture"],
        monetization="Freemium with paid validation runs",
    )


def fake_landing_page(idea_title: str) -> LandingPageOutput:
    return LandingPageOutput(
        headline=f"Validate {idea_title} before you build",
        subheadline="Launch a focused test page and collect real demand signals in minutes.",
        cta_text="Join the waitlist",
        benefits=["Reduce wasted build time", "Collect waitlist demand", "Get a clear go/no-go signal"],
        seo_title=f"{idea_title} validation",
        seo_description="Validate your next app idea with a focused landingpage and waitlist workflow.",
    )
