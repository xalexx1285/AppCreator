from contextlib import asynccontextmanager
from collections.abc import AsyncIterator

from fastapi import FastAPI
from sqlmodel import SQLModel

from app.agents import models as agent_models  # noqa: F401
from app.analytics import models as analytics_models  # noqa: F401
from app.analytics.routes import router as analytics_router
from app.auth.routes import router as auth_router
from app.core.config import settings
from app.core.database import engine
from app.ideas import models as idea_models  # noqa: F401
from app.ideas.routes import router as ideas_router
from app.landing_pages import models as landing_page_models  # noqa: F401
from app.landing_pages.routes import router as landing_pages_router
from app.product_briefs import models as product_brief_models  # noqa: F401
from app.product_briefs.routes import router as product_briefs_router
from app.users import models as user_models  # noqa: F401
from app.users.routes import router as users_router
from app.validation import models as validation_models  # noqa: F401
from app.validation.routes import router as validation_router

@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    SQLModel.metadata.create_all(engine)
    yield


app = FastAPI(title=settings.app_name, lifespan=lifespan)
app.include_router(auth_router)
app.include_router(users_router)
app.include_router(ideas_router)
app.include_router(product_briefs_router)
app.include_router(landing_pages_router)
app.include_router(analytics_router)
app.include_router(validation_router)


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}
