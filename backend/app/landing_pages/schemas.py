from uuid import UUID

from pydantic import BaseModel, ConfigDict


class LandingPagePublic(BaseModel):
    id: UUID
    idea_id: UUID
    product_brief_id: UUID
    slug: str
    headline: str
    subheadline: str
    cta_text: str
    benefits: list[str]
    seo_title: str
    seo_description: str
    is_published: bool
    model_config = ConfigDict(from_attributes=True)


class LandingPageUpdate(BaseModel):
    headline: str | None = None
    subheadline: str | None = None
    cta_text: str | None = None
    benefits: list[str] | None = None


class SignupInput(BaseModel):
    email: str
    consent: bool


class SignupPublic(BaseModel):
    id: UUID
    email: str
    consent: bool
    model_config = ConfigDict(from_attributes=True)
