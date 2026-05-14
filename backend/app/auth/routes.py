from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select

from app.auth.schemas import AuthResponse, UserLogin, UserRegister
from app.core.database import get_session
from app.core.security import create_access_token, get_password_hash, verify_password
from app.users.models import User

router = APIRouter(prefix="/auth", tags=["auth"])
SessionDep = Annotated[Session, Depends(get_session)]


@router.post("/register", response_model=AuthResponse, status_code=status.HTTP_201_CREATED)
def register_user(payload: UserRegister, session: SessionDep) -> AuthResponse:
    existing_user = session.exec(select(User).where(User.email == payload.email)).first()
    if existing_user is not None:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email already registered")

    user = User(email=payload.email, name=payload.name, password_hash=get_password_hash(payload.password))
    session.add(user)
    session.commit()
    session.refresh(user)
    return AuthResponse(
        id=user.id,
        email=user.email,
        name=user.name,
        auth_provider=user.auth_provider,
        is_active=user.is_active,
        access_token=create_access_token(user.id),
        user=user,
    )


@router.post("/login", response_model=AuthResponse)
def login_user(payload: UserLogin, session: SessionDep) -> AuthResponse:
    user = session.exec(select(User).where(User.email == payload.email)).first()
    if user is None or user.password_hash is None or not verify_password(payload.password, user.password_hash):
        raise_invalid_credentials()
    return AuthResponse(
        id=user.id,
        email=user.email,
        name=user.name,
        auth_provider=user.auth_provider,
        is_active=user.is_active,
        access_token=create_access_token(user.id),
        user=user,
    )


def raise_invalid_credentials() -> None:
    raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password")
