from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class UserRegister(BaseModel):
    email: str
    password: str = Field(min_length=8)
    name: str | None = None


class UserLogin(BaseModel):
    email: str
    password: str


class UserPublic(BaseModel):
    id: UUID
    email: str
    name: str | None
    auth_provider: str
    is_active: bool

    model_config = ConfigDict(from_attributes=True)


class AuthResponse(UserPublic):
    access_token: str
    token_type: str = "bearer"
    user: UserPublic
