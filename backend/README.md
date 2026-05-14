# IdeaForge AI Backend

FastAPI backend for the IdeaForge AI MVP.

## Implemented MVP API

- `GET /health`
- `POST /auth/register`
- `POST /auth/login`
- `GET /me`
- `PUT /me/profile`
- `POST /idea-runs`
- `GET /idea-runs`
- `GET /idea-runs/{id}`
- `GET /ideas/{id}`
- `PATCH /ideas/{id}`
- `POST /ideas/{id}/product-brief`
- `GET /ideas/{id}/product-brief`
- `PATCH /product-briefs/{id}`
- `POST /ideas/{id}/landing-page`
- `GET /landing-pages/{id}`
- `PATCH /landing-pages/{id}`
- `GET /landing-pages/{id}/preview`
- `POST /landing-pages/{id}/publish`
- `GET /l/{slug}`
- `POST /l/{slug}/signup`
- `GET /landing-pages/{id}/metrics`
- `POST /landing-pages/{id}/validation-report`
- `GET /landing-pages/{id}/validation-report`

## Local development

```bash
cd backend
uv run --extra dev pytest tests -q
uv run uvicorn app.main:app --reload
```

The backend uses SQLite by default for local development and can be configured with `IDEAFORGE_DATABASE_URL`.

Important environment variables:

- `IDEAFORGE_DATABASE_URL`
- `IDEAFORGE_SECRET_KEY`
- `IDEAFORGE_ACCESS_TOKEN_EXPIRE_MINUTES`
