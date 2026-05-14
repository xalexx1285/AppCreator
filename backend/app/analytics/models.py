from datetime import UTC, datetime
from uuid import UUID, uuid4

from sqlmodel import Field, SQLModel


def utc_now() -> datetime:
    return datetime.now(UTC)


class AnalyticsEvent(SQLModel, table=True):
    __tablename__ = "analytics_events"

    id: UUID = Field(default_factory=uuid4, primary_key=True)
    landing_page_id: UUID = Field(foreign_key="landing_pages.id", index=True)
    event_type: str = Field(index=True)
    created_at: datetime = Field(default_factory=utc_now, nullable=False)
