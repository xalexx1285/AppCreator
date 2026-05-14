from datetime import UTC, datetime
from uuid import UUID, uuid4

from sqlmodel import Field, SQLModel


def utc_now() -> datetime:
    return datetime.now(UTC)


class ValidationReport(SQLModel, table=True):
    __tablename__ = "validation_reports"

    id: UUID = Field(default_factory=uuid4, primary_key=True)
    landing_page_id: UUID = Field(foreign_key="landing_pages.id", unique=True, index=True)
    user_id: UUID = Field(foreign_key="users.id", index=True)
    signal: str
    confidence: float
    recommendation: str
    created_at: datetime = Field(default_factory=utc_now, nullable=False)
