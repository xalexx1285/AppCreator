from datetime import UTC, datetime
from uuid import UUID, uuid4

from sqlmodel import Field, SQLModel


def utc_now() -> datetime:
    return datetime.now(UTC)


class IdeaRun(SQLModel, table=True):
    __tablename__ = "idea_runs"

    id: UUID = Field(default_factory=uuid4, primary_key=True)
    user_id: UUID = Field(foreign_key="users.id", index=True)
    status: str = Field(default="pending", nullable=False)
    created_at: datetime = Field(default_factory=utc_now, nullable=False)
    updated_at: datetime = Field(default_factory=utc_now, nullable=False)


class IdeaCandidate(SQLModel, table=True):
    __tablename__ = "idea_candidates"

    id: UUID = Field(default_factory=uuid4, primary_key=True)
    idea_run_id: UUID = Field(foreign_key="idea_runs.id", index=True)
    user_id: UUID = Field(foreign_key="users.id", index=True)
    title: str
    problem: str
    solution: str
    target_audience: str
    market_score: int
    feasibility_score: int
    monetization_score: int
    total_score: int
    is_favorite: bool = Field(default=False, nullable=False)
    status: str = Field(default="new", nullable=False)
    created_at: datetime = Field(default_factory=utc_now, nullable=False)
    updated_at: datetime = Field(default_factory=utc_now, nullable=False)
