from uuid import UUID

from pydantic import BaseModel, ConfigDict

from app.auth.schemas import UserPublic


class UserProfileInput(BaseModel):
    interests: list[str] = []
    skills: list[str] = []
    target_goal: str
    market_preference: str = "any"
    complexity_preference: str = "medium"
    monetization_preference: str = "unknown"
    excluded_markets: list[str] = []
    preferred_language: str = "de"


class UserProfilePublic(UserProfileInput):
    id: UUID
    user_id: UUID | None
    model_config = ConfigDict(from_attributes=True)


class MeResponse(BaseModel):
    user: UserPublic
    profile: UserProfilePublic | None = None
