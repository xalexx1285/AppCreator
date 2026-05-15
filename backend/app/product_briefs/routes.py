from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select

from app.agents.provider import get_llm_provider
from app.auth.dependencies import get_current_user
from app.core.database import get_session
from app.ideas.models import IdeaCandidate
from app.product_briefs.models import ProductBrief
from app.product_briefs.schemas import ProductBriefPublic, ProductBriefUpdate
from app.users.models import User

router = APIRouter(tags=["product-briefs"])
SessionDep = Annotated[Session, Depends(get_session)]
CurrentUser = Annotated[User, Depends(get_current_user)]


@router.post("/ideas/{idea_id}/product-brief", response_model=ProductBriefPublic, status_code=status.HTTP_201_CREATED)
def create_product_brief(idea_id: UUID, current_user: CurrentUser, session: SessionDep) -> ProductBrief:
    idea = session.get(IdeaCandidate, idea_id)
    if idea is None or idea.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Idea not found")
    existing = session.exec(select(ProductBrief).where(ProductBrief.idea_id == idea_id)).first()
    if existing is not None:
        return existing
    output = get_llm_provider().create_product_brief(idea.title)
    brief = ProductBrief(idea_id=idea_id, user_id=current_user.id, **output.model_dump())
    session.add(brief)
    session.commit()
    session.refresh(brief)
    return brief


@router.get("/ideas/{idea_id}/product-brief", response_model=ProductBriefPublic)
def get_product_brief(idea_id: UUID, current_user: CurrentUser, session: SessionDep) -> ProductBrief:
    brief = session.exec(select(ProductBrief).where(ProductBrief.idea_id == idea_id)).first()
    if brief is None or brief.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Product brief not found")
    return brief


@router.patch("/product-briefs/{brief_id}", response_model=ProductBriefPublic)
def update_product_brief(brief_id: UUID, payload: ProductBriefUpdate, current_user: CurrentUser, session: SessionDep) -> ProductBrief:
    brief = session.get(ProductBrief, brief_id)
    if brief is None or brief.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Product brief not found")
    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(brief, key, value)
    session.add(brief)
    session.commit()
    session.refresh(brief)
    return brief
