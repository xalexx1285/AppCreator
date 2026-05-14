from datetime import UTC, datetime
from uuid import UUID, uuid4

from sqlalchemy import Column, JSON
from sqlmodel import Field, SQLModel


def utc_now() -> datetime:
    return datetime.now(UTC)


class LandingPage(SQLModel, table=True):
    __tablename__ = "landing_pages"

    id: UUID = Field(default_factory=uuid4, primary_key=True)
    idea_id: UUID = Field(foreign_key="idea_candidates.id", index=True)
    product_brief_id: UUID = Field(foreign_key="product_briefs.id", index=True)
    user_id: UUID = Field(foreign_key="users.id", index=True)
    slug: str = Field(index=True, unique=True)
    headline: str
    subheadline: str
    cta_text: str
    benefits: list[str] = Field(default_factory=list, sa_column=Column(JSON, nullable=False))
    seo_title: str
    seo_description: str
    is_published: bool = Field(default=False, nullable=False)
    created_at: datetime = Field(default_factory=utc_now, nullable=False)
    updated_at: datetime = Field(default_factory=utc_now, nullable=False)


class WaitlistSignup(SQLModel, table=True):
    __tablename__ = "waitlist_signups"

    id: UUID = Field(default_factory=uuid4, primary_key=True)
    landing_page_id: UUID = Field(foreign_key="landing_pages.id", index=True)
    email: str = Field(index=True)
    consent: bool = Field(default=False, nullable=False)
    created_at: datetime = Field(default_factory=utc_now, nullable=False)
