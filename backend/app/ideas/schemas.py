from uuid import UUID

from pydantic import BaseModel, ConfigDict


class IdeaCandidatePublic(BaseModel):
    id: UUID
    idea_run_id: UUID
    title: str
    problem: str
    solution: str
    target_audience: str
    market_score: int
    feasibility_score: int
    monetization_score: int
    total_score: int
    is_favorite: bool
    status: str
    model_config = ConfigDict(from_attributes=True)


class IdeaRunPublic(BaseModel):
    id: UUID
    status: str
    ideas: list[IdeaCandidatePublic]
    model_config = ConfigDict(from_attributes=True)


class IdeaUpdate(BaseModel):
    is_favorite: bool | None = None
    status: str | None = None
