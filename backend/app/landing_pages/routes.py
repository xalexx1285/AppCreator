import html
import re
from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlmodel import Session, select

from app.agents.provider import get_llm_provider
from app.analytics.models import AnalyticsEvent
from app.auth.dependencies import get_current_user
from app.core.database import get_session
from app.ideas.models import IdeaCandidate
from app.landing_pages.models import LandingPage, WaitlistSignup
from app.landing_pages.schemas import LandingPagePublic, LandingPageUpdate, SignupInput, SignupPublic
from app.product_briefs.models import ProductBrief
from app.users.models import User

router = APIRouter(tags=["landing-pages"])
SessionDep = Annotated[Session, Depends(get_session)]
CurrentUser = Annotated[User, Depends(get_current_user)]


@router.post("/ideas/{idea_id}/landing-page", response_model=LandingPagePublic, status_code=status.HTTP_201_CREATED)
def create_landing_page(idea_id: UUID, current_user: CurrentUser, session: SessionDep) -> LandingPage:
    idea = session.get(IdeaCandidate, idea_id)
    if idea is None or idea.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Idea not found")
    brief = session.exec(select(ProductBrief).where(ProductBrief.idea_id == idea_id)).first()
    if brief is None:
        raise HTTPException(status_code=400, detail="Product brief required")
    existing = session.exec(select(LandingPage).where(LandingPage.idea_id == idea_id)).first()
    if existing is not None:
        return existing
    output = get_llm_provider().create_landing_page(idea.title)
    landing_page = LandingPage(idea_id=idea_id, product_brief_id=brief.id, user_id=current_user.id, slug=unique_slug(session, idea.title), **output.model_dump())
    session.add(landing_page)
    session.commit()
    session.refresh(landing_page)
    return landing_page


@router.get("/landing-pages/{landing_page_id}", response_model=LandingPagePublic)
def get_landing_page(landing_page_id: UUID, current_user: CurrentUser, session: SessionDep) -> LandingPage:
    return get_owned_landing_page(session, landing_page_id, current_user)


@router.patch("/landing-pages/{landing_page_id}", response_model=LandingPagePublic)
def update_landing_page(landing_page_id: UUID, payload: LandingPageUpdate, current_user: CurrentUser, session: SessionDep) -> LandingPage:
    landing_page = get_owned_landing_page(session, landing_page_id, current_user)
    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(landing_page, key, value)
    session.add(landing_page)
    session.commit()
    session.refresh(landing_page)
    return landing_page


@router.get("/landing-pages/{landing_page_id}/preview", response_class=Response)
def preview_landing_page(landing_page_id: UUID, current_user: CurrentUser, session: SessionDep) -> Response:
    landing_page = get_owned_landing_page(session, landing_page_id, current_user)
    return Response(render_landing_page(landing_page), media_type="text/html")


@router.post("/landing-pages/{landing_page_id}/publish", response_model=LandingPagePublic)
def publish_landing_page(landing_page_id: UUID, current_user: CurrentUser, session: SessionDep) -> LandingPage:
    landing_page = get_owned_landing_page(session, landing_page_id, current_user)
    landing_page.is_published = True
    session.add(landing_page)
    session.commit()
    session.refresh(landing_page)
    return landing_page


@router.get("/l/{slug}", response_class=Response)
def public_landing_page(slug: str, session: SessionDep) -> Response:
    landing_page = session.exec(select(LandingPage).where(LandingPage.slug == slug)).first()
    if landing_page is None or not landing_page.is_published:
        raise HTTPException(status_code=404, detail="Landing page not found")
    session.add(AnalyticsEvent(landing_page_id=landing_page.id, event_type="page_view"))
    session.commit()
    return Response(render_landing_page(landing_page), media_type="text/html")


@router.post("/l/{slug}/signup", response_model=SignupPublic, status_code=status.HTTP_201_CREATED)
def signup(slug: str, payload: SignupInput, session: SessionDep) -> WaitlistSignup:
    landing_page = session.exec(select(LandingPage).where(LandingPage.slug == slug)).first()
    if landing_page is None or not landing_page.is_published:
        raise HTTPException(status_code=404, detail="Landing page not found")
    if not payload.consent:
        raise HTTPException(status_code=400, detail="Consent is required")
    existing = session.exec(select(WaitlistSignup).where(WaitlistSignup.landing_page_id == landing_page.id, WaitlistSignup.email == payload.email)).first()
    if existing is not None:
        return existing
    signup = WaitlistSignup(landing_page_id=landing_page.id, email=payload.email, consent=True)
    session.add(signup)
    session.add(AnalyticsEvent(landing_page_id=landing_page.id, event_type="signup_submit"))
    session.commit()
    session.refresh(signup)
    return signup


def get_owned_landing_page(session: Session, landing_page_id: UUID, current_user: User) -> LandingPage:
    landing_page = session.get(LandingPage, landing_page_id)
    if landing_page is None or landing_page.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Landing page not found")
    return landing_page


def slugify(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return slug or "landing-page"


def unique_slug(session: Session, title: str) -> str:
    base = slugify(title)
    slug = base
    counter = 2
    while session.exec(select(LandingPage).where(LandingPage.slug == slug)).first() is not None:
        slug = f"{base}-{counter}"
        counter += 1
    return slug


def render_landing_page(page: LandingPage) -> str:
    benefits = "".join(f"<li>{html.escape(benefit)}</li>" for benefit in page.benefits)
    return (
        "<!doctype html><html lang='de'><head><meta charset='utf-8'>"
        f"<title>{html.escape(page.seo_title)}</title>"
        f"<meta name='description' content='{html.escape(page.seo_description)}'></head>"
        f"<body><main><h1>{html.escape(page.headline)}</h1><p>{html.escape(page.subheadline)}</p>"
        f"<ul>{benefits}</ul><form method='post'><input type='email' name='email' placeholder='you@example.com'>"
        "<label><input type='checkbox' name='consent'> Ich stimme zu</label>"
        f"<button>{html.escape(page.cta_text)}</button></form></main></body></html>"
    )
