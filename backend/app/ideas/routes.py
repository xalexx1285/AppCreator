from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select

from app.agents.models import AgentRun
from app.agents.provider import get_llm_provider
from app.auth.dependencies import get_current_user
from app.core.database import get_session
from app.ideas.models import IdeaCandidate, IdeaRun
from app.ideas.schemas import IdeaCandidatePublic, IdeaRunPublic, IdeaUpdate
from app.users.models import User

router = APIRouter(tags=["ideas"])
SessionDep = Annotated[Session, Depends(get_session)]
CurrentUser = Annotated[User, Depends(get_current_user)]


def ideas_for_run(session: Session, idea_run_id: UUID) -> list[IdeaCandidate]:
    return list(session.exec(select(IdeaCandidate).where(IdeaCandidate.idea_run_id == idea_run_id).order_by(IdeaCandidate.total_score.desc())).all())


@router.post("/idea-runs", response_model=IdeaRunPublic, status_code=status.HTTP_201_CREATED)
def create_idea_run(current_user: CurrentUser, session: SessionDep) -> IdeaRunPublic:
    provider = get_llm_provider()
    agent_run = AgentRun(user_id=current_user.id, agent_name="IdeaDiscoveryAgent", status="running", input_data={})
    idea_run = IdeaRun(user_id=current_user.id, status="running")
    session.add(agent_run)
    session.add(idea_run)
    session.commit()
    session.refresh(idea_run)
    output = provider.discover_ideas()
    for idea in output.ideas:
        session.add(IdeaCandidate(idea_run_id=idea_run.id, user_id=current_user.id, **idea.model_dump()))
    idea_run.status = "completed"
    agent_run.status = "completed"
    agent_run.output_data = output.model_dump()
    session.add(idea_run)
    session.add(agent_run)
    session.commit()
    session.refresh(idea_run)
    return IdeaRunPublic(id=idea_run.id, status=idea_run.status, ideas=ideas_for_run(session, idea_run.id))


@router.get("/idea-runs", response_model=list[IdeaRunPublic])
def list_idea_runs(current_user: CurrentUser, session: SessionDep) -> list[IdeaRunPublic]:
    runs = session.exec(select(IdeaRun).where(IdeaRun.user_id == current_user.id)).all()
    return [IdeaRunPublic(id=run.id, status=run.status, ideas=ideas_for_run(session, run.id)) for run in runs]


@router.get("/idea-runs/{idea_run_id}", response_model=IdeaRunPublic)
def get_idea_run(idea_run_id: UUID, current_user: CurrentUser, session: SessionDep) -> IdeaRunPublic:
    run = session.get(IdeaRun, idea_run_id)
    if run is None or run.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Idea run not found")
    return IdeaRunPublic(id=run.id, status=run.status, ideas=ideas_for_run(session, run.id))


@router.get("/ideas/{idea_id}", response_model=IdeaCandidatePublic)
def get_idea(idea_id: UUID, current_user: CurrentUser, session: SessionDep) -> IdeaCandidate:
    return get_owned_idea(session, idea_id, current_user)


@router.patch("/ideas/{idea_id}", response_model=IdeaCandidatePublic)
def update_idea(idea_id: UUID, payload: IdeaUpdate, current_user: CurrentUser, session: SessionDep) -> IdeaCandidate:
    idea = get_owned_idea(session, idea_id, current_user)
    if payload.is_favorite is not None:
        idea.is_favorite = payload.is_favorite
    if payload.status is not None:
        idea.status = payload.status
    session.add(idea)
    session.commit()
    session.refresh(idea)
    return idea


def get_owned_idea(session: Session, idea_id: UUID, current_user: User) -> IdeaCandidate:
    idea = session.get(IdeaCandidate, idea_id)
    if idea is None or idea.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Idea not found")
    return idea
