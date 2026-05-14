from pydantic import BaseModel, Field, field_validator


class IdeaOutput(BaseModel):
    title: str
    problem: str
    solution: str
    target_audience: str
    market_score: int = Field(ge=1, le=10)
    feasibility_score: int = Field(ge=1, le=10)
    monetization_score: int = Field(ge=1, le=10)
    total_score: int = Field(ge=3, le=30)


class IdeaDiscoveryOutput(BaseModel):
    ideas: list[IdeaOutput]

    @field_validator("ideas")
    @classmethod
    def exactly_ten_ideas(cls, ideas: list[IdeaOutput]) -> list[IdeaOutput]:
        if len(ideas) != 10:
            raise ValueError("Idea discovery must return exactly 10 ideas")
        return ideas


class ProductBriefOutput(BaseModel):
    name: str
    one_liner: str
    target_user: str
    problem: str
    solution: str
    mvp_features: list[str] = Field(min_length=3, max_length=7)
    monetization: str


class LandingPageOutput(BaseModel):
    headline: str
    subheadline: str
    cta_text: str
    benefits: list[str] = Field(min_length=3)
    seo_title: str
    seo_description: str = Field(max_length=160)
