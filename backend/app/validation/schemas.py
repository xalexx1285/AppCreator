from uuid import UUID

from pydantic import BaseModel, ConfigDict


class ValidationReportPublic(BaseModel):
    id: UUID
    landing_page_id: UUID
    signal: str
    confidence: float
    recommendation: str
    model_config = ConfigDict(from_attributes=True)
