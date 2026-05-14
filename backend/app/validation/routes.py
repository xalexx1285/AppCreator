from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select

from app.analytics.models import AnalyticsEvent
from app.auth.dependencies import get_current_user
from app.core.database import get_session
from app.landing_pages.models import LandingPage, WaitlistSignup
from app.users.models import User
from app.validation.models import ValidationReport
from app.validation.schemas import ValidationReportPublic

router = APIRouter(tags=["validation"])
SessionDep = Annotated[Session, Depends(get_session)]
CurrentUser = Annotated[User, Depends(get_current_user)]


@router.post("/landing-pages/{landing_page_id}/validation-report", response_model=ValidationReportPublic, status_code=status.HTTP_201_CREATED)
def create_validation_report(landing_page_id: UUID, current_user: CurrentUser, session: SessionDep) -> ValidationReport:
    landing_page = session.get(LandingPage, landing_page_id)
    if landing_page is None or landing_page.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Landing page not found")
    existing = session.exec(select(ValidationReport).where(ValidationReport.landing_page_id == landing_page_id)).first()
    if existing is not None:
        return existing
    pageviews = len(session.exec(select(AnalyticsEvent).where(AnalyticsEvent.landing_page_id == landing_page_id, AnalyticsEvent.event_type == "page_view")).all())
    signups = len(session.exec(select(WaitlistSignup).where(WaitlistSignup.landing_page_id == landing_page_id)).all())
    conversion = (signups / pageviews) * 100 if pageviews else 0
    if pageviews < 30:
        signal, confidence = "insufficient_data", min(0.3, pageviews / 100)
        recommendation = "Mehr Traffic sammeln, bevor eine harte Produktentscheidung getroffen wird."
    elif conversion >= 8:
        signal, confidence = "strong", 0.85
        recommendation = "Signal ist stark: MVP priorisieren und bezahlte Tests vorbereiten."
    elif conversion >= 3:
        signal, confidence = "promising", 0.65
        recommendation = "Signal ist vielversprechend: Positionierung und CTA weiter testen."
    else:
        signal, confidence = "weak", 0.55
        recommendation = "Signal ist schwach: Problem, Zielgruppe oder Angebot überarbeiten."
    report = ValidationReport(landing_page_id=landing_page_id, user_id=current_user.id, signal=signal, confidence=confidence, recommendation=recommendation)
    session.add(report)
    session.commit()
    session.refresh(report)
    return report


@router.get("/landing-pages/{landing_page_id}/validation-report", response_model=ValidationReportPublic)
def get_validation_report(landing_page_id: UUID, current_user: CurrentUser, session: SessionDep) -> ValidationReport:
    report = session.exec(select(ValidationReport).where(ValidationReport.landing_page_id == landing_page_id)).first()
    if report is None or report.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Validation report not found")
    return report
