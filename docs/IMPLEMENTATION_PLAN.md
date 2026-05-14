# IdeaForge AI MVP – Implementation Plan

> For Hermes: Use subagent-driven-development skill to implement this plan task-by-task when actual coding starts.

Goal: Build the first functional MVP of IdeaForge AI: an Android-first multi-agent product-validation app that generates scored app ideas, turns one idea into a product brief and landingpage, collects waitlist signups, and produces a validation report.

Architecture: Start with a monolithic FastAPI backend as the source of truth, using PostgreSQL for persistence and a FakeLLMProvider first. Build Android after backend API contracts are stable enough to consume. Keep agents as internal backend modules with strict JSON schemas, AgentRun logging, and human-in-the-loop checkpoints.

Tech Stack:
- Backend: Python 3.11+, FastAPI, PostgreSQL, SQLAlchemy/SQLModel, Alembic, Pydantic v2, pytest
- Agent layer: internal Python modules, FakeLLMProvider first, later real LLM provider
- Landingpages: FastAPI + Jinja2 MVP renderer
- Android: Kotlin, Jetpack Compose, Material 3, Navigation Compose, ViewModel, StateFlow, Retrofit, DataStore
- Later: Redis/RQ or Celery for async jobs

---

## 1. Implementation Strategy

The project should be built in this order:

1. Backend foundation
2. Backend data models and migrations
3. Fake agent provider and schema validation
4. End-to-end backend flow with fake data
5. Landingpage rendering and signup tracking
6. Validation metrics and reports
7. Android shell and navigation
8. Android auth/onboarding
9. Android idea flow
10. Android product brief and landingpage flow
11. Android validation dashboard
12. Real LLM provider integration
13. Beta hardening

Reasoning:
- The Android app depends on stable APIs.
- Agent outputs need schema validation before UI work.
- FakeLLMProvider allows full development without LLM costs.
- The first real end-to-end test should happen entirely on the backend.

---

## 2. Repository Layout

Recommended root layout:

```text
idea-forge-ai/
  docs/
    PRD.md
    BACKEND_SPEC.md
    ANDROID_SPEC.md
    AGENT_SPEC.md
    IMPLEMENTATION_PLAN.md
  backend/
    app/
    tests/
    alembic/
    pyproject.toml
    alembic.ini
    README.md
  android/
    app/
    build.gradle.kts
    settings.gradle.kts
    README.md
  .env.example
  README.md
```

Current planning files are already located in:

```text
/opt/data/idea-forge-ai/
```

When implementation starts, either continue in that directory or create a proper git repository there.

---

## 3. MVP Milestones

## Milestone 0: Project Setup

Outcome:
- Repository structure exists.
- Backend and Android folders are separated.
- Documentation is copied into docs/.
- Basic README explains project goal and local setup.

Done when:
- `backend/` exists
- `android/` exists
- `docs/` contains the planning files
- root README exists

---

## Milestone 1: Backend Foundation

Outcome:
- FastAPI app runs locally.
- Healthcheck endpoint works.
- Test suite runs.
- Configuration is environment-based.

Core endpoints:
- GET /health

Done when:
- `pytest` passes
- `GET /health` returns status ok

---

## Milestone 2: Database and Auth

Outcome:
- PostgreSQL connection works.
- Alembic migrations exist.
- User registration and login work.
- Authenticated routes can identify current user.

Core endpoints:
- POST /auth/register
- POST /auth/login
- GET /me
- PUT /me/profile

Done when:
- user can register
- user can log in
- token-authenticated GET /me works
- profile can be saved and read

---

## Milestone 3: Agent Schema Layer with FakeLLMProvider

Outcome:
- Agent output schemas exist.
- FakeLLMProvider returns deterministic valid outputs.
- AgentRun logging exists.
- Idea discovery can be tested without real LLM.

Done when:
- schema tests pass
- fake idea discovery produces exactly 10 valid ideas
- invalid schema cases fail correctly

---

## Milestone 4: Idea Runs Backend

Outcome:
- User can start an idea run.
- Backend stores 10 scored ideas.
- User can list and inspect ideas.
- User can select/favorite/hide an idea.

Core endpoints:
- POST /idea-runs
- GET /idea-runs
- GET /idea-runs/{id}
- GET /ideas/{id}
- PATCH /ideas/{id}

Done when:
- end-to-end idea run test passes with FakeLLMProvider

---

## Milestone 5: Product Brief Backend

Outcome:
- Selected idea can be turned into a product brief.
- Product brief is stored.
- Product brief can be edited.

Core endpoints:
- POST /ideas/{id}/product-brief
- GET /ideas/{id}/product-brief
- PATCH /product-briefs/{id}

Done when:
- selected idea generates product brief with 3–7 MVP features

---

## Milestone 6: Landingpage Backend

Outcome:
- Product brief can be turned into landingpage content.
- Landingpage can be previewed.
- Landingpage can be published.
- Public landingpage is served by FastAPI/Jinja2.

Core endpoints:
- POST /ideas/{id}/landing-page
- GET /landing-pages/{id}
- PATCH /landing-pages/{id}
- GET /landing-pages/{id}/preview
- POST /landing-pages/{id}/publish
- GET /l/{slug}

Done when:
- published landingpage renders in browser
- unpublished page is not publicly visible

---

## Milestone 7: Waitlist and Metrics

Outcome:
- Public users can submit waitlist email with consent.
- Pageviews and signups are tracked.
- Metrics endpoint returns visitors, CTA clicks, signups, conversion rate.

Core endpoints:
- POST /l/{slug}/signup
- GET /landing-pages/{id}/metrics

Done when:
- signup test passes
- conversion calculation test passes
- duplicate email for same page is handled cleanly

---

## Milestone 8: Validation Report Backend

Outcome:
- Backend calculates deterministic signal.
- ValidationAgent creates qualitative report.
- Report is stored and retrievable.

Core endpoints:
- POST /landing-pages/{id}/validation-report
- GET /landing-pages/{id}/validation-report

Done when:
- visitors < 30 gives insufficient_data
- conversion >= 8% gives strong, if enough visitors
- confidence caps are respected

---

## Milestone 9: Android Foundation

Outcome:
- Android project runs.
- Compose theme and navigation exist.
- Dummy screens exist for the whole MVP flow.
- API base configuration exists.

Done when:
- app launches
- navigation between dummy screens works

---

## Milestone 10: Android Auth and Onboarding

Outcome:
- User can register/login from Android.
- Token is stored securely.
- App routes user based on auth/profile state.
- User can complete onboarding.

Done when:
- fresh user can register and save profile
- app restart keeps session

---

## Milestone 11: Android Idea Flow

Outcome:
- User can start idea run.
- Idea list displays backend ideas.
- Idea detail displays scores and reasoning.
- User can select an idea.

Done when:
- Android user can go from dashboard to selected idea

---

## Milestone 12: Android Product Brief and Landingpage Flow

Outcome:
- User can generate product brief.
- User can generate landingpage.
- User can preview landingpage.
- User can publish landingpage and copy URL.

Done when:
- Android user can publish a landingpage end-to-end

---

## Milestone 13: Android Validation Dashboard

Outcome:
- Metrics are visible in Android.
- User can generate validation report.
- Report and next steps are displayed.

Done when:
- Android user can see conversion rate and recommendation

---

## Milestone 14: Real LLM Provider Integration

Outcome:
- FakeLLMProvider can be replaced by real provider via config.
- Prompts from AGENT_SPEC are used.
- JSON repair flow works.
- AgentRun logs model, prompt version, token usage if available.

Done when:
- one real idea run succeeds
- invalid JSON repair path is tested with mocked provider

---

## Milestone 15: Beta Hardening

Outcome:
- App is usable by first testers.
- Error handling is acceptable.
- Limits and safety checks exist.
- Basic privacy requirements are met.

Done when:
- complete backend E2E test passes
- complete Android manual E2E test passes
- no known critical security issue remains

---

# 4. Bite-Sized Backend Tasks

## Task B1: Create backend project skeleton

Objective: Create a minimal FastAPI backend structure.

Files:
- Create: `backend/pyproject.toml`
- Create: `backend/app/main.py`
- Create: `backend/app/core/config.py`
- Create: `backend/tests/test_health.py`

TDD:
1. Write `tests/test_health.py` expecting GET /health to return `{ "status": "ok" }`.
2. Run `pytest backend/tests/test_health.py -v`; expected failure because app does not exist.
3. Implement FastAPI app and health route.
4. Run test again; expected pass.

Verification:
- `pytest backend/tests -q`

---

## Task B2: Add settings and environment config

Objective: Centralize backend configuration.

Files:
- Modify: `backend/app/core/config.py`
- Create: `backend/tests/test_config.py`

TDD:
1. Test default app env and database URL parsing.
2. Verify failure.
3. Implement settings class.
4. Verify pass.

---

## Task B3: Add database session setup

Objective: Configure database engine/session dependency.

Files:
- Create: `backend/app/core/database.py`
- Create: `backend/tests/test_database_config.py`

TDD:
1. Test that database URL is loaded into engine config.
2. Verify failure.
3. Implement database setup.
4. Verify pass.

---

## Task B4: Add User and UserProfile models

Objective: Define persistence models for users and profiles.

Files:
- Create: `backend/app/users/models.py`
- Create: `backend/tests/test_user_models.py`

TDD:
1. Test User has email and created_at.
2. Test UserProfile defaults lists correctly.
3. Verify failure.
4. Implement models.
5. Verify pass.

---

## Task B5: Add password hashing utility

Objective: Securely hash and verify passwords.

Files:
- Create: `backend/app/core/security.py`
- Create: `backend/tests/test_security.py`

TDD:
1. Test password hash differs from plaintext.
2. Test verify_password accepts correct password.
3. Test verify_password rejects wrong password.
4. Implement hashing.

Recommended:
- passlib[bcrypt] or argon2-cffi

---

## Task B6: Implement auth register/login routes

Objective: Users can register and login.

Files:
- Create: `backend/app/auth/routes.py`
- Create: `backend/app/auth/service.py`
- Create: `backend/app/auth/schemas.py`
- Modify: `backend/app/main.py`
- Create: `backend/tests/test_auth_routes.py`

TDD:
1. Test register returns token and user.
2. Test duplicate register fails.
3. Test login returns token.
4. Test wrong password fails.
5. Implement minimal routes.

---

## Task B7: Implement current_user dependency

Objective: Private routes can identify authenticated users.

Files:
- Create: `backend/app/auth/dependencies.py`
- Create: `backend/tests/test_auth_dependencies.py`

TDD:
1. Test request without token returns 401.
2. Test request with valid token returns user.
3. Test invalid token returns 401.

---

## Task B8: Implement /me and profile routes

Objective: User can read account and save onboarding profile.

Files:
- Create: `backend/app/users/routes.py`
- Create: `backend/app/users/schemas.py`
- Create: `backend/app/users/service.py`
- Modify: `backend/app/main.py`
- Create: `backend/tests/test_user_profile_routes.py`

TDD:
1. Test GET /me requires auth.
2. Test PUT /me/profile saves interests and skills.
3. Test GET /me returns profile.

---

## Task B9: Add idea models

Objective: Persist idea runs and idea candidates.

Files:
- Create: `backend/app/ideas/models.py`
- Create: `backend/tests/test_idea_models.py`

TDD:
1. Test IdeaRun status defaults to pending/running depending design.
2. Test IdeaCandidate score fields accept valid values.
3. Test total score calculation helper.

---

## Task B10: Add agent schemas

Objective: Validate agent outputs with Pydantic.

Files:
- Create: `backend/app/agents/schemas.py`
- Create: `backend/tests/test_agent_schemas.py`

TDD:
1. Test valid IdeaDiscoveryOutput with 10 ideas passes.
2. Test 9 ideas fails.
3. Test invalid score range fails.
4. Test ProductBriefOutput rejects fewer than 3 MVP features.
5. Test LandingPageOutput rejects SEO description >160 chars.

---

## Task B11: Implement FakeLLMProvider

Objective: Return deterministic valid JSON outputs for development/tests.

Files:
- Create: `backend/app/agents/provider.py`
- Create: `backend/app/agents/fixtures.py`
- Create: `backend/tests/test_fake_llm_provider.py`

TDD:
1. Test fake provider returns idea_discovery fixture.
2. Test fixture validates against schema.

---

## Task B12: Implement AgentRun model and service

Objective: Log all agent executions.

Files:
- Create: `backend/app/agents/models.py`
- Create: `backend/app/agents/service.py`
- Create: `backend/tests/test_agent_run_service.py`

TDD:
1. Test create AgentRun pending.
2. Test mark running.
3. Test mark completed with output.
4. Test mark failed with error.

---

## Task B13: Implement IdeaDiscoveryAgent

Objective: Generate validated idea outputs through provider.

Files:
- Create: `backend/app/agents/idea_discovery.py`
- Create: `backend/tests/test_idea_discovery_agent.py`

TDD:
1. Test agent returns exactly 10 validated ideas with fake provider.
2. Test total_score is recalculated server-side.
3. Test invalid provider output raises controlled error.

---

## Task B14: Implement POST /idea-runs

Objective: API creates idea run and stores candidates.

Files:
- Create: `backend/app/ideas/routes.py`
- Create: `backend/app/ideas/service.py`
- Create: `backend/app/ideas/schemas.py`
- Modify: `backend/app/main.py`
- Create: `backend/tests/test_idea_run_routes.py`

TDD:
1. Test unauthenticated request returns 401.
2. Test authenticated user with profile creates idea_run.
3. Test response contains 10 ideas.
4. Test database contains 10 candidates.

---

## Task B15: Implement idea read/update routes

Objective: User can list, view, favorite, hide and select ideas.

Files:
- Modify: `backend/app/ideas/routes.py`
- Modify: `backend/app/ideas/service.py`
- Create: `backend/tests/test_idea_routes.py`

TDD:
1. Test GET /idea-runs lists own runs only.
2. Test GET /idea-runs/{id} includes candidates.
3. Test PATCH /ideas/{id} updates favorite/status.
4. Test user cannot access another user's idea.

---

## Task B16: Implement ProductBriefAgent and routes

Objective: Generate and persist product briefs.

Files:
- Create: `backend/app/product_briefs/models.py`
- Create: `backend/app/product_briefs/routes.py`
- Create: `backend/app/product_briefs/service.py`
- Create: `backend/app/product_briefs/schemas.py`
- Create: `backend/app/agents/product_brief.py`
- Create: `backend/tests/test_product_brief_flow.py`

TDD:
1. Test product brief generation requires selected/owned idea.
2. Test fake provider output validates.
3. Test stored product brief has 3–7 MVP features.
4. Test PATCH updates editable fields.

---

## Task B17: Implement LandingPageAgent and routes

Objective: Generate landingpage content and drafts.

Files:
- Create: `backend/app/landing_pages/models.py`
- Create: `backend/app/landing_pages/routes.py`
- Create: `backend/app/landing_pages/service.py`
- Create: `backend/app/landing_pages/schemas.py`
- Create: `backend/app/agents/landing_page.py`
- Create: `backend/tests/test_landing_page_generation.py`

TDD:
1. Test landingpage generation requires product brief.
2. Test slug normalization.
3. Test duplicate slug gets suffix.
4. Test output length rules.

---

## Task B18: Implement Jinja2 preview and publish

Objective: Render preview and public landingpage.

Files:
- Create: `backend/app/landing_pages/templates/minimal_clean.html`
- Modify: `backend/app/landing_pages/routes.py`
- Create: `backend/tests/test_landing_page_rendering.py`

TDD:
1. Test draft preview renders headline.
2. Test unpublished public route returns 404.
3. Test published public route returns 200 and contains CTA.
4. Test rendered HTML escapes unsafe content.

---

## Task B19: Implement waitlist signup

Objective: Collect emails from public landingpages.

Files:
- Modify: `backend/app/landing_pages/models.py`
- Modify: `backend/app/landing_pages/routes.py`
- Create: `backend/tests/test_waitlist_signup.py`

TDD:
1. Test signup without consent fails.
2. Test invalid email fails.
3. Test valid signup succeeds.
4. Test duplicate signup for same page is handled.

---

## Task B20: Implement events and metrics

Objective: Track pageviews, CTA clicks and signups.

Files:
- Create: `backend/app/analytics/models.py`
- Create: `backend/app/analytics/service.py`
- Modify: `backend/app/landing_pages/routes.py`
- Create: `backend/tests/test_metrics.py`

TDD:
1. Test page_view event recorded on public page load.
2. Test signup_submit event recorded on signup.
3. Test conversion rate calculation.
4. Test visitors < 1 does not divide by zero.

---

## Task B21: Implement ValidationAgent and routes

Objective: Produce validation report from metrics.

Files:
- Create: `backend/app/validation/models.py`
- Create: `backend/app/validation/routes.py`
- Create: `backend/app/validation/service.py`
- Create: `backend/app/agents/validation.py`
- Create: `backend/tests/test_validation_report.py`

TDD:
1. Test visitors < 30 gives insufficient_data.
2. Test conversion >= 8 with enough visitors gives strong.
3. Test confidence cap for insufficient data.
4. Test report is stored and retrievable.

---

## Task B22: Backend E2E test

Objective: Verify full backend MVP flow.

Files:
- Create: `backend/tests/test_e2e_mvp_flow.py`

TDD:
1. Register user.
2. Save profile.
3. Start idea run.
4. Select idea.
5. Generate product brief.
6. Generate landingpage.
7. Publish landingpage.
8. Load public page.
9. Submit waitlist signup.
10. Get metrics.
11. Generate validation report.

Expected:
- all steps pass with FakeLLMProvider.

---

# 5. Bite-Sized Android Tasks

## Task A1: Create Android project skeleton

Objective: Create single-activity Compose app.

Files:
- Create Android project in `android/`
- Create `MainActivity.kt`
- Create theme files

Verification:
- App builds and launches.

---

## Task A2: Add Navigation Compose routes

Objective: Define all MVP routes and dummy screens.

Files:
- Create: `core/navigation/Routes.kt`
- Create: `core/navigation/AppNavGraph.kt`
- Create dummy screens under `presentation/`

Verification:
- Manual navigation through dummy flow works.

---

## Task A3: Add API client and TokenStore

Objective: Prepare backend communication.

Files:
- Create: `core/network/ApiClient.kt`
- Create: `core/network/AuthInterceptor.kt`
- Create: `core/datastore/TokenStore.kt`

Tests:
- Unit test TokenStore if feasible.
- Unit test AuthInterceptor attaches token.

---

## Task A4: Implement Auth UI and API integration

Objective: Register/login from Android.

Files:
- `presentation/auth/LoginScreen.kt`
- `presentation/auth/RegisterScreen.kt`
- `presentation/auth/AuthViewModel.kt`
- `data/remote/api/AuthApi.kt`
- `data/repository/AuthRepositoryImpl.kt`

Verification:
- Login stores token.
- Invalid login shows error.

---

## Task A5: Implement onboarding

Objective: Save user profile from Android.

Files:
- Onboarding screens
- `OnboardingViewModel.kt`
- `UserApi.kt`
- `UserRepositoryImpl.kt`

Verification:
- User selects interests/skills/preferences and reaches dashboard.

---

## Task A6: Implement dashboard

Objective: Show entry point and recent idea runs.

Files:
- `DashboardScreen.kt`
- `DashboardViewModel.kt`
- `IdeaApi.kt`

Verification:
- New Idea Run CTA navigates correctly.

---

## Task A7: Implement new idea run screen

Objective: Start backend idea generation.

Files:
- `NewIdeaRunScreen.kt`
- `IdeaRunViewModel.kt`
- `StartIdeaRunUseCase.kt`

Verification:
- User starts run and lands on idea list.

---

## Task A8: Implement idea list and cards

Objective: Display 10 scored ideas.

Files:
- `IdeaListScreen.kt`
- `IdeaCard.kt`
- `ScoreBadge.kt`
- `IdeasViewModel.kt`

Verification:
- Ideas sort by score.
- Favorite button calls PATCH.

---

## Task A9: Implement idea detail

Objective: Show full scoring and select idea.

Files:
- `IdeaDetailScreen.kt`
- `IdeasViewModel.kt`

Verification:
- Select idea navigates to product brief.

---

## Task A10: Implement product brief screen

Objective: Generate and display product brief.

Files:
- `ProductBriefScreen.kt`
- `ProductBriefViewModel.kt`
- `ProductBriefApi.kt`

Verification:
- User can generate product brief and continue to landingpage editor.

---

## Task A11: Implement landingpage editor

Objective: Generate and edit landingpage fields.

Files:
- `LandingPageEditorScreen.kt`
- `LandingPageViewModel.kt`
- `LandingPageApi.kt`

Verification:
- User can generate landingpage and navigate to preview.

---

## Task A12: Implement landingpage preview

Objective: Show backend preview in WebView.

Files:
- `LandingPagePreviewScreen.kt`

Security:
- Only allow own backend preview/public URLs.
- Disable unsafe WebView settings.

Verification:
- Preview renders.

---

## Task A13: Implement publish screen

Objective: User explicitly confirms publication.

Files:
- `PublishLandingPageScreen.kt`

Verification:
- User checks confirmation and publishes.
- Published URL is shown and copyable.

---

## Task A14: Implement validation dashboard

Objective: Show metrics and report.

Files:
- `ValidationDashboardScreen.kt`
- `ValidationViewModel.kt`
- `ValidationApi.kt`

Verification:
- Metrics load.
- Report generation displays recommendation.

---

## Task A15: Android E2E manual beta test

Objective: Verify Android-to-backend MVP flow.

Steps:
1. Register
2. Complete onboarding
3. Start idea run
4. Open idea detail
5. Select idea
6. Generate product brief
7. Generate landingpage
8. Preview
9. Publish
10. Submit signup from browser
11. Open validation dashboard

Expected:
- Flow completes without crash.

---

# 6. Testing Strategy

## Backend Tests

Required:
- Unit tests for scoring, schemas, slug generation, validation signal logic
- Route tests for auth, profile, idea runs, product briefs, landingpages, signups, metrics
- Security tests for ownership isolation
- E2E test with FakeLLMProvider

Command:

```bash
cd backend
pytest tests -q
```

TDD rule:
- New backend behavior starts with failing pytest test.

## Android Tests

Minimum MVP:
- ViewModel unit tests for auth, onboarding, ideas, landingpage, validation
- Manual E2E test on emulator/device

Recommended later:
- Compose UI tests for critical screens
- MockWebServer tests for API integration

Command examples:

```bash
cd android
./gradlew test
./gradlew connectedAndroidTest
```

TDD rule:
- New non-trivial ViewModel/domain behavior starts with failing unit test.
- Pure UI layout can be verified manually in MVP, but navigation and state logic should be tested.

---

# 7. Beta Readiness Checklist

Backend:
- [ ] Full E2E test passes
- [ ] Auth works
- [ ] User isolation tested
- [ ] FakeLLMProvider can be swapped for real provider
- [ ] AgentRun logs all agent calls
- [ ] Landingpage publication requires explicit action
- [ ] Waitlist signup requires consent
- [ ] Basic rate limits exist
- [ ] No API keys in client

Android:
- [ ] Login/register works
- [ ] Onboarding works
- [ ] Idea generation works
- [ ] Idea selection works
- [ ] Product brief generation works
- [ ] Landingpage generation works
- [ ] Preview works
- [ ] Publish works
- [ ] Validation dashboard works
- [ ] 401 returns user to login
- [ ] Network errors are readable

Product:
- [ ] 10 test idea runs reviewed
- [ ] Idea quality acceptable
- [ ] Landingpage text does not overpromise
- [ ] First tester can complete flow without help

---

# 8. Suggested Development Timeline

Assuming one focused developer:

Week 1:
- Backend foundation
- Auth/profile
- agent schemas
- FakeLLMProvider

Week 2:
- idea runs
- product briefs
- landingpages
- waitlist
- metrics
- backend E2E

Week 3:
- Android foundation
- auth/onboarding
- idea list/detail

Week 4:
- Android product brief
- landingpage preview/publish
- validation dashboard
- beta hardening

If time is limited:
- Skip Room.
- Use one landingpage template.
- Use FakeLLMProvider longer.
- Add real LLM only after full E2E works.

---

# 9. Immediate Next Actions

The next actual build step should be:

1. Create project repository structure.
2. Move current docs into `docs/`.
3. Create backend FastAPI skeleton.
4. Write first failing healthcheck test.
5. Implement healthcheck.
6. Commit.

Recommended first commit sequence:

```bash
git init
mkdir -p docs backend android
cp /opt/data/idea-forge-ai/*.md docs/
git add docs README.md
git commit -m "docs: add MVP planning documents"
```

Then:

```bash
git checkout -b feat/backend-foundation
```

Start Task B1 using strict TDD.

---

# 10. Definition of Done for Step 5

Step 5 is complete when:

- implementation strategy is defined
- milestone order is clear
- backend tasks are broken down
- Android tasks are broken down
- TDD expectations are documented
- beta checklist exists
- immediate next build actions are clear

Status: fulfilled.
