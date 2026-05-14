from typing import Annotated

from fastapi import APIRouter, Depends
from sqlmodel import Session, select

from app.auth.dependencies import get_current_user
from app.core.database import get_session
from app.users.models import User, UserProfile
from app.users.schemas import MeResponse, UserProfileInput, UserProfilePublic

router = APIRouter(tags=["users"])
SessionDep = Annotated[Session, Depends(get_session)]
CurrentUser = Annotated[User, Depends(get_current_user)]


@router.get("/me", response_model=MeResponse)
def get_me(current_user: CurrentUser, session: SessionDep) -> MeResponse:
    profile = session.exec(select(UserProfile).where(UserProfile.user_id == current_user.id)).first()
    return MeResponse(user=current_user, profile=profile)


@router.put("/me/profile", response_model=UserProfilePublic)
def upsert_profile(payload: UserProfileInput, current_user: CurrentUser, session: SessionDep) -> UserProfile:
    profile = session.exec(select(UserProfile).where(UserProfile.user_id == current_user.id)).first()
    if profile is None:
        profile = UserProfile(user_id=current_user.id, target_goal=payload.target_goal)
    for key, value in payload.model_dump().items():
        setattr(profile, key, value)
    session.add(profile)
    session.commit()
    session.refresh(profile)
    return profile
