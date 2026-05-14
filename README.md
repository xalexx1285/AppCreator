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
- Fake agent provider with deterministic output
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

Build on a machine with Java, Gradle and Android SDK installed:

```bash
cd android
gradle assembleDebug
```

## Status

MVP implementation is present in source form. Backend tests pass in this environment. Android source structure is present; Android build requires Java/Gradle/Android SDK, which are not installed in this runner.
