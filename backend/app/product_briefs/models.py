from datetime import UTC, datetime
from uuid import UUID, uuid4

from sqlalchemy import Column, JSON
from sqlmodel import Field, SQLModel


def utc_now() -> datetime:
    return datetime.now(UTC)


class ProductBrief(SQLModel, table=True):
    __tablename__ = "product_briefs"

    id: UUID = Field(default_factory=uuid4, primary_key=True)
    idea_id: UUID = Field(foreign_key="idea_candidates.id", unique=True, index=True)
    user_id: UUID = Field(foreign_key="users.id", index=True)
    name: str
    one_liner: str
    target_user: str
    problem: str
    solution: str
    mvp_features: list[str] = Field(default_factory=list, sa_column=Column(JSON, nullable=False))
    monetization: str
    created_at: datetime = Field(default_factory=utc_now, nullable=False)
    updated_at: datetime = Field(default_factory=utc_now, nullable=False)
