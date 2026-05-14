from uuid import UUID

from pydantic import BaseModel, ConfigDict


class ProductBriefPublic(BaseModel):
    id: UUID
    idea_id: UUID
    name: str
    one_liner: str
    target_user: str
    problem: str
    solution: str
    mvp_features: list[str]
    monetization: str
    model_config = ConfigDict(from_attributes=True)


class ProductBriefUpdate(BaseModel):
    name: str | None = None
    one_liner: str | None = None
    mvp_features: list[str] | None = None
