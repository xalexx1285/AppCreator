# IdeaForge AI

IdeaForge AI is an Android-first AI product-validation MVP.

MVP flow:

User profile -> scored app ideas -> human selection -> product brief -> landingpage -> waitlist -> metrics -> validation report.

## Repository structure

```text
docs/      Product and technical planning documents
backend/   FastAPI + SQLModel backend MVP
android/   Android Kotlin/Jetpack Compose client
```

## Backend

Implemented backend capabilities:

- FastAPI app and `/health`
- Environment settings
- SQLModel database/session setup
- User and UserProfile models
- Argon2 password hashing via pwdlib
- JWT access tokens
- Auth endpoints: `POST /auth/register`, `POST /auth/login`
- Authenticated user endpoints: `GET /me`, `PUT /me/profile`
- Configurable agent provider: deterministic fake provider by default, OpenAI-compatible JSON provider when configured
- Idea run generation and idea update routes
- Product brief generation
- Landingpage generation, preview and publish
- Public landingpage rendering under `/l/{slug}`
- Waitlist signup
- Metrics endpoint
- Validation report endpoint
- Backend E2E test for the full MVP flow

Run locally:

```bash
cd backend
uv run --extra dev pytest tests -q
uv run uvicorn app.main:app --reload
```

Enable a real OpenAI-compatible LLM provider:

```bash
export IDEAFORGE_LLM_PROVIDER=openai_compatible
export IDEAFORGE_LLM_API_KEY=your-api-key
export IDEAFORGE_LLM_MODEL=gpt-4o-mini
export IDEAFORGE_LLM_BASE_URL=https://api.openai.com/v1
```

Deployment:

- `Dockerfile` builds the backend API container.
- `render.yaml` provides a Render Blueprint; set `IDEAFORGE_DATABASE_URL` and `IDEAFORGE_LLM_API_KEY` in Render.

## Android

Implemented Android source project:

- Kotlin
- Jetpack Compose / Material 3
- Retrofit API client
- kotlinx.serialization DTOs
- Main MVP flow screen:
  - register/login
  - generate idea run
  - select idea
  - generate product brief
  - generate landingpage
  - publish landingpage
  - generate validation report

Default backend URL for Android emulator:

```text
http://10.0.2.2:8000/
```

Build on a machine with Java and Android SDK installed:

```bash
cd android
./gradlew assembleDebug
```

Build an APK against a deployed HTTPS API:

```bash
cd android
IDEAFORGE_API_BASE_URL=https://your-api.example.com/ ./gradlew assembleDebug
```

## Status

MVP implementation is present in source form. Backend tests and Android debug build pass in this environment.
