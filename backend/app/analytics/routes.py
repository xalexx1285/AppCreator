from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select

from app.analytics.models import AnalyticsEvent
from app.analytics.schemas import LandingPageMetrics
from app.auth.dependencies import get_current_user
from app.core.database import get_session
from app.landing_pages.models import LandingPage, WaitlistSignup
from app.users.models import User

router = APIRouter(tags=["analytics"])
SessionDep = Annotated[Session, Depends(get_session)]
CurrentUser = Annotated[User, Depends(get_current_user)]


@router.get("/landing-pages/{landing_page_id}/metrics", response_model=LandingPageMetrics)
def landing_page_metrics(landing_page_id: UUID, current_user: CurrentUser, session: SessionDep) -> LandingPageMetrics:
    landing_page = session.get(LandingPage, landing_page_id)
    if landing_page is None or landing_page.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Landing page not found")
    pageviews = len(session.exec(select(AnalyticsEvent).where(AnalyticsEvent.landing_page_id == landing_page_id, AnalyticsEvent.event_type == "page_view")).all())
    signups = len(session.exec(select(WaitlistSignup).where(WaitlistSignup.landing_page_id == landing_page_id)).all())
    conversion_rate = round((signups / pageviews) * 100, 2) if pageviews else 0.0
    return LandingPageMetrics(pageviews=pageviews, signups=signups, conversion_rate=conversion_rate)
