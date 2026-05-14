# IdeaForge AI – Backend Specification MVP

## 1. Zweck dieses Dokuments

Dieses Dokument konkretisiert Schritt 2 der Projektplanung: Datenmodelle und Backend-Struktur für den MVP von IdeaForge AI.

Ziel ist eine realistische, implementierbare Backend-Spezifikation für folgenden Kernprozess:

Nutzerprofil → Ideenlauf → bewertete Ideen → Nutzerauswahl → Produktbrief → Landingpage → Warteliste → Validierungsreport

---

## 2. Backend-Ziele im MVP

Das Backend soll:

1. Nutzer authentifizieren.
2. Nutzerprofile speichern.
3. KI-Agentenläufe kontrolliert ausführen.
4. Ideenläufe speichern.
5. Ideen mit Scores persistieren.
6. Produktbriefe generieren und speichern.
7. Landingpage-Inhalte generieren und veröffentlichen.
8. öffentliche Landingpages ausliefern.
9. Wartelisten-Anmeldungen speichern.
10. einfache Events und Metriken erfassen.
11. Validierungsberichte erzeugen.
12. LLM-Aufrufe serverseitig kapseln.
13. Kosten, Fehler und Agentenoutputs protokollieren.

Nicht-Ziel im MVP:
- keine vollständige App-Codegenerierung
- keine komplexen autonomen Agentenketten
- kein Multi-Tenant-Team-System
- keine Zahlungsintegration
- kein A/B-Testing
- keine eigene Domainverwaltung

---

## 3. Empfohlener Backend-Stack

### Kernstack

- Python 3.11+
- FastAPI
- PostgreSQL
- SQLModel oder SQLAlchemy 2.x
- Alembic für Migrationen
- Pydantic v2 für Request-/Response-Schemas
- Redis für Queues und Rate Limits
- RQ oder Celery für Hintergrundjobs
- Uvicorn/Gunicorn für Deployment

### KI/Agenten

- LLM-Aufrufe ausschließlich im Backend
- Provider-Abstraktion für OpenAI / Anthropic / OpenRouter
- strukturierte JSON-Ausgabe mit Pydantic-Validierung
- AgentRun-Tabelle für Logging

### Landingpages

MVP-Empfehlung:
- FastAPI + Jinja2 Templates
- öffentliche Route: GET /l/{slug}
- Formular: POST /l/{slug}/signup

Warum Jinja2 im MVP:
- schnell
- wenig Infrastruktur
- gute Kontrolle
- kein separater Web-Frontend-Stack nötig

Später möglich:
- Next.js Landingpage Renderer
- statische HTML-Generierung
- eigene Domains
- A/B-Testing

---

## 4. High-Level-Architektur

Android App
↓ HTTPS
FastAPI Backend
↓
PostgreSQL
↓
Redis Queue
↓
Agent Worker
↓
LLM Provider

Öffentliche Landingpages:
Browser
↓
GET /l/{slug}
↓
FastAPI Jinja2 Renderer
↓
PostgreSQL LandingPage + Events + Signups

---

## 5. Modulstruktur Backend

Empfohlene Projektstruktur:

backend/
  app/
    main.py
    core/
      config.py
      security.py
      database.py
      rate_limit.py
      exceptions.py
    auth/
      routes.py
      service.py
      schemas.py
      dependencies.py
    users/
      models.py
      routes.py
      schemas.py
      service.py
    ideas/
      models.py
      routes.py
      schemas.py
      service.py
    product_briefs/
      models.py
      routes.py
      schemas.py
      service.py
    landing_pages/
      models.py
      routes.py
      schemas.py
      service.py
      templates/
        minimal_clean.html
    validation/
      routes.py
      schemas.py
      service.py
    agents/
      orchestrator.py
      base.py
      prompts.py
      schemas.py
      provider.py
      idea_discovery.py
      product_brief.py
      landing_page.py
      validation.py
    jobs/
      queue.py
      workers.py
    analytics/
      models.py
      service.py
    migrations/
  tests/
  alembic.ini
  pyproject.toml
  README.md

---

## 6. Datenbanktabellen MVP

### 6.1 users

Speichert Nutzerkonten.

Felder:
- id: UUID, primary key
- email: text, unique, not null
- password_hash: text, nullable wenn externe Auth genutzt wird
- name: text, nullable
- auth_provider: text, default 'local'
- is_active: boolean, default true
- created_at: timestamp
- updated_at: timestamp

Indexes:
- unique(email)

Hinweis:
Wenn Supabase Auth genutzt wird, kann users als Profilspiegel dienen und auth_user_id ergänzen.

---

### 6.2 user_profiles

Speichert Kontext für Ideengenerierung.

Felder:
- id: UUID, primary key
- user_id: UUID, foreign key users.id, unique
- interests: jsonb, not null default []
- skills: jsonb, not null default []
- target_goal: text, not null
- market_preference: text, not null default 'any'
- complexity_preference: text, not null default 'medium'
- monetization_preference: text, not null default 'unknown'
- excluded_markets: jsonb, not null default []
- preferred_language: text, default 'de'
- created_at: timestamp
- updated_at: timestamp

Enums/Values:
- target_goal: side_project, startup, agency_client, learning, research
- market_preference: b2c, b2b, both, any
- complexity_preference: low, medium, high
- monetization_preference: subscription, one_time, freemium, ads, affiliate, unknown

---

### 6.3 idea_runs

Ein Ideengenerierungsdurchlauf.

Felder:
- id: UUID, primary key
- user_id: UUID, foreign key users.id
- status: text, not null
- title: text, nullable
- input_brief: jsonb, not null
- error_message: text, nullable
- created_at: timestamp
- completed_at: timestamp, nullable

Status:
- pending
- running
- completed
- failed
- cancelled

Indexes:
- user_id
- status
- created_at

---

### 6.4 idea_candidates

Eine erzeugte App-Idee.

Felder:
- id: UUID, primary key
- idea_run_id: UUID, foreign key idea_runs.id
- user_id: UUID, foreign key users.id
- title: text, not null
- short_description: text, not null
- target_audience: text, not null
- problem: text, not null
- solution: text, not null
- monetization_model: jsonb, not null default []
- demand_score: integer, not null
- pain_score: integer, not null
- monetization_score: integer, not null
- competition_score: integer, not null
- feasibility_score: integer, not null
- differentiation_score: integer, not null
- growth_score: integer, not null
- total_score: integer, not null
- score_reasoning: text, not null
- key_assumption: text, nullable
- biggest_risk: text, nullable
- uncertainty_level: text, not null default 'medium'
- risks: jsonb, not null default []
- tags: jsonb, not null default []
- status: text, not null default 'active'
- is_favorite: boolean, default false
- priority: integer, nullable
- created_at: timestamp
- updated_at: timestamp

Status:
- active
- hidden
- selected
- archived

Constraints:
- demand_score 0–20
- pain_score 0–20
- monetization_score 0–15
- competition_score 0–15
- feasibility_score 0–15
- differentiation_score 0–10
- growth_score 0–5
- total_score 0–100

Indexes:
- user_id
- idea_run_id
- total_score
- status

---

### 6.5 product_briefs

Strukturierter Produktplan für eine ausgewählte Idee.

Felder:
- id: UUID, primary key
- idea_candidate_id: UUID, foreign key idea_candidates.id, unique
- user_id: UUID, foreign key users.id
- product_name: text, not null
- target_audience: text, not null
- core_problem: text, not null
- value_proposition: text, not null
- mvp_features: jsonb, not null default []
- non_mvp_features: jsonb, not null default []
- premium_features: jsonb, not null default []
- monetization_model: jsonb, not null default []
- differentiation: text, nullable
- validation_hypothesis: text, not null
- risks: jsonb, not null default []
- editable_notes: text, nullable
- created_at: timestamp
- updated_at: timestamp

Indexes:
- user_id
- idea_candidate_id

---

### 6.6 landing_pages

Speichert Landingpage-Inhalte und Veröffentlichungsstatus.

Felder:
- id: UUID, primary key
- idea_candidate_id: UUID, foreign key idea_candidates.id
- product_brief_id: UUID, foreign key product_briefs.id
- user_id: UUID, foreign key users.id
- slug: text, unique, not null
- status: text, not null default 'draft'
- template_name: text, not null default 'minimal_clean'
- seo_title: text, not null
- seo_description: text, not null
- headline: text, not null
- subheadline: text, not null
- problem_section: text, not null
- solution_section: text, not null
- benefit_bullets: jsonb, not null default []
- audience_section: text, nullable
- cta_text: text, not null
- faq: jsonb, not null default []
- privacy_notice: text, nullable
- published_url: text, nullable
- created_at: timestamp
- updated_at: timestamp
- published_at: timestamp, nullable

Status:
- draft
- preview
- published
- unpublished
- archived

Indexes:
- user_id
- slug
- status

---

### 6.7 waitlist_signups

Speichert Wartelisten-Anmeldungen.

Felder:
- id: UUID, primary key
- landing_page_id: UUID, foreign key landing_pages.id
- email: text, not null
- source: text, nullable
- utm_source: text, nullable
- utm_medium: text, nullable
- utm_campaign: text, nullable
- consent: boolean, not null default false
- ip_hash: text, nullable
- user_agent_hash: text, nullable
- feedback: text, nullable
- created_at: timestamp

Constraints:
- unique(landing_page_id, email)
- consent must be true

Indexes:
- landing_page_id
- created_at
- utm_source

---

### 6.8 landing_page_events

Einfache Event-Erfassung.

Felder:
- id: UUID, primary key
- landing_page_id: UUID, foreign key landing_pages.id
- event_type: text, not null
- session_id_hash: text, nullable
- source: text, nullable
- metadata: jsonb, not null default {}
- created_at: timestamp

Event Types MVP:
- page_view
- cta_click
- signup_submit

Indexes:
- landing_page_id
- event_type
- created_at

---

### 6.9 validation_reports

KI-basierte Validierungsauswertung.

Felder:
- id: UUID, primary key
- landing_page_id: UUID, foreign key landing_pages.id
- user_id: UUID, foreign key users.id
- visitors: integer, not null default 0
- cta_clicks: integer, not null default 0
- signups: integer, not null default 0
- conversion_rate: numeric, not null default 0
- signal_strength: text, not null
- recommendation: text, not null
- confidence_score: integer, not null
- reasoning: text, not null
- next_steps: jsonb, not null default []
- created_at: timestamp

Signal Strength:
- weak
- medium
- strong
- insufficient_data

Indexes:
- landing_page_id
- user_id
- created_at

---

### 6.10 agent_runs

Logging und Nachvollziehbarkeit aller Agentenläufe.

Felder:
- id: UUID, primary key
- user_id: UUID, foreign key users.id
- agent_type: text, not null
- related_entity_type: text, nullable
- related_entity_id: UUID, nullable
- status: text, not null
- model_used: text, nullable
- input_payload: jsonb, not null
- output_payload: jsonb, nullable
- prompt_version: text, nullable
- token_input: integer, nullable
- token_output: integer, nullable
- cost_estimate_usd: numeric, nullable
- error_message: text, nullable
- created_at: timestamp
- completed_at: timestamp, nullable

Agent Types:
- idea_discovery
- idea_scoring
- product_brief
- landing_page
- validation

Status:
- pending
- running
- completed
- failed

Indexes:
- user_id
- agent_type
- status
- created_at

---

## 7. Pydantic/JSON-Schemas für Agentenoutputs

### 7.1 IdeaDiscoveryOutput

```json
{
  "ideas": [
    {
      "title": "string",
      "short_description": "string",
      "target_audience": "string",
      "problem": "string",
      "solution": "string",
      "monetization_model": ["subscription", "freemium"],
      "demand_score": 0,
      "pain_score": 0,
      "monetization_score": 0,
      "competition_score": 0,
      "feasibility_score": 0,
      "differentiation_score": 0,
      "growth_score": 0,
      "total_score": 0,
      "score_reasoning": "string",
      "key_assumption": "string",
      "biggest_risk": "string",
      "uncertainty_level": "low|medium|high",
      "risks": ["string"],
      "tags": ["string"]
    }
  ]
}
```

Validierungsregeln:
- genau 10 Ideen im MVP
- total_score muss Summe der Teilscore-Werte sein
- keine Idee ohne Zielgruppe
- keine Idee ohne Risiko
- uncertainty_level verpflichtend

---

### 7.2 ProductBriefOutput

```json
{
  "product_name": "string",
  "target_audience": "string",
  "core_problem": "string",
  "value_proposition": "string",
  "mvp_features": [
    {"name": "string", "description": "string", "priority": "must|should|could"}
  ],
  "non_mvp_features": ["string"],
  "premium_features": ["string"],
  "monetization_model": ["string"],
  "differentiation": "string",
  "validation_hypothesis": "string",
  "risks": ["string"]
}
```

Validierungsregeln:
- maximal 7 MVP-Features
- mindestens 3 MVP-Features
- validation_hypothesis muss messbar sein

---

### 7.3 LandingPageOutput

```json
{
  "slug_suggestion": "string",
  "seo_title": "string",
  "seo_description": "string",
  "headline": "string",
  "subheadline": "string",
  "problem_section": "string",
  "solution_section": "string",
  "benefit_bullets": ["string"],
  "audience_section": "string",
  "cta_text": "string",
  "faq": [
    {"question": "string", "answer": "string"}
  ],
  "privacy_notice": "string"
}
```

Validierungsregeln:
- Headline maximal 90 Zeichen
- SEO description maximal 160 Zeichen
- 3 bis 5 Benefit Bullets
- 3 bis 6 FAQ-Einträge
- CTA muss eine Warteliste erwähnen

---

### 7.4 ValidationReportOutput

```json
{
  "signal_strength": "weak|medium|strong|insufficient_data",
  "recommendation": "string",
  "confidence_score": 0,
  "reasoning": "string",
  "next_steps": ["string"]
}
```

Validierungsregeln:
- confidence_score 0–100
- bei weniger als 30 Besuchern: signal_strength meistens insufficient_data
- Empfehlung muss konkret sein

---

## 8. API-Spezifikation MVP

### 8.1 Auth

#### POST /auth/register

Request:
```json
{
  "email": "user@example.com",
  "password": "secure-password",
  "name": "Max"
}
```

Response:
```json
{
  "access_token": "jwt",
  "token_type": "bearer",
  "user": {"id": "uuid", "email": "user@example.com", "name": "Max"}
}
```

#### POST /auth/login

Request:
```json
{
  "email": "user@example.com",
  "password": "secure-password"
}
```

Response:
```json
{
  "access_token": "jwt",
  "token_type": "bearer"
}
```

---

### 8.2 User Profile

#### GET /me

Auth: required

Response:
```json
{
  "id": "uuid",
  "email": "user@example.com",
  "name": "Max",
  "profile": {}
}
```

#### PUT /me/profile

Request:
```json
{
  "interests": ["ai", "fitness", "productivity"],
  "skills": ["android", "marketing"],
  "target_goal": "side_project",
  "market_preference": "b2c",
  "complexity_preference": "medium",
  "monetization_preference": "subscription",
  "excluded_markets": ["gambling"],
  "preferred_language": "de"
}
```

Response:
```json
{"status": "ok"}
```

---

### 8.3 Idea Runs

#### POST /idea-runs

Startet einen Ideenlauf.

Request:
```json
{
  "title": "Neue App-Ideen für KI und Produktivität",
  "additional_context": "Ich möchte kleine Apps bauen, die als Nebenprojekt realistisch sind."
}
```

Response synchroner MVP:
```json
{
  "idea_run_id": "uuid",
  "status": "completed",
  "ideas": []
}
```

Response bei Hintergrundjob:
```json
{
  "idea_run_id": "uuid",
  "status": "pending"
}
```

Empfehlung:
Für den ersten Prototyp synchron, später Queue-basiert.

#### GET /idea-runs

Listet Ideenläufe des Nutzers.

#### GET /idea-runs/{id}

Gibt Lauf inklusive Ideen zurück.

---

### 8.4 Ideas

#### GET /ideas/{id}

Gibt eine Idee zurück.

#### PATCH /ideas/{id}

Request:
```json
{
  "status": "selected",
  "is_favorite": true,
  "priority": 1
}
```

Response:
```json
{"status": "ok"}
```

---

### 8.5 Product Briefs

#### POST /ideas/{id}/product-brief

Erzeugt Produktbrief für Idee.

Response:
```json
{
  "product_brief_id": "uuid",
  "status": "completed",
  "product_brief": {}
}
```

#### GET /ideas/{id}/product-brief

Lädt Produktbrief.

#### PATCH /product-briefs/{id}

Bearbeitet Nutzerfelder.

---

### 8.6 Landing Pages

#### POST /ideas/{id}/landing-page

Erzeugt Landingpage aus Idee und Produktbrief.

Response:
```json
{
  "landing_page_id": "uuid",
  "status": "draft",
  "preview_url": "/landing-pages/uuid/preview"
}
```

#### GET /landing-pages/{id}

Lädt Landingpage-Daten.

#### PATCH /landing-pages/{id}

Bearbeitet Inhalte.

#### GET /landing-pages/{id}/preview

Gibt gerenderte Preview aus.

#### POST /landing-pages/{id}/publish

Veröffentlicht Landingpage.

Response:
```json
{
  "status": "published",
  "published_url": "https://domain.com/l/example-slug"
}
```

#### GET /l/{slug}

Öffentliche Landingpage.

#### POST /l/{slug}/signup

Request:
```json
{
  "email": "person@example.com",
  "consent": true,
  "feedback": "Optionales Feedback"
}
```

Response:
```json
{"status": "ok"}
```

---

### 8.7 Metrics and Validation

#### GET /landing-pages/{id}/metrics

Response:
```json
{
  "visitors": 120,
  "cta_clicks": 24,
  "signups": 13,
  "conversion_rate": 10.83
}
```

#### POST /landing-pages/{id}/validation-report

Erzeugt KI-Validierungsreport.

Response:
```json
{
  "validation_report_id": "uuid",
  "signal_strength": "strong",
  "recommendation": "MVP weiterentwickeln"
}
```

#### GET /landing-pages/{id}/validation-report

Lädt neuesten Report.

---

## 9. Agent-Orchestrator

### 9.1 Aufgaben

Der Orchestrator:
- erstellt AgentRun-Einträge
- baut Input-Payloads
- ruft LLM Provider auf
- validiert JSON-Ausgabe
- speichert normalisierte Ergebnisse
- behandelt Fehler und Retries
- gibt klare API-Antworten zurück

### 9.2 Ablauf Ideengenerierung

1. Nutzer startet POST /idea-runs.
2. Backend lädt UserProfile.
3. idea_runs Eintrag wird erstellt.
4. agent_runs Eintrag mit agent_type idea_discovery wird erstellt.
5. LLM wird mit System Prompt + Profil + Scoring-Schema aufgerufen.
6. JSON wird validiert.
7. Ideen werden in idea_candidates gespeichert.
8. idea_run.status wird completed.
9. API gibt Ideen zurück.

### 9.3 Fehlerbehandlung

Wenn JSON ungültig:
- einmal Reparatur-Prompt versuchen
- falls weiter ungültig: agent_run failed
- idea_run failed
- Nutzer erhält verständliche Fehlermeldung

Wenn LLM Timeout:
- Retry maximal 1x
- dann failed

Wenn Teilscore inkonsistent:
- total_score serverseitig neu berechnen

---

## 10. Prompts und Prompt-Versionierung

Alle Prompts brauchen Versionen.

Beispiele:
- idea_discovery_v1
- product_brief_v1
- landing_page_v1
- validation_v1

AgentRun speichert prompt_version.

Grundregel:
Prompts erzeugen keine freien Fließtextantworten, sondern JSON nach Schema.

---

## 11. Sicherheitsanforderungen

### 11.1 Auth

- JWT Access Tokens
- Passwort-Hashing mit Argon2 oder bcrypt
- HTTPS erzwingen
- Rate Limit bei Login

### 11.2 Mandantentrennung

Jede private Route filtert nach current_user.id.

Beispiel:
Ein Nutzer darf nur eigene idea_runs, ideas, product_briefs und landing_pages sehen.

### 11.3 LLM-Sicherheit

- Keine API Keys im Android Client
- LLM Provider Keys nur als Server-ENV
- Input-Länge begrenzen
- Output-Schema validieren
- keine ungeprüfte Veröffentlichung ohne Nutzeraktion

### 11.4 Landingpage-Sicherheit

- Slugs validieren
- HTML escaping im Template
- keine rohen Nutzereingaben ungeescaped rendern
- Signup Rate Limit
- Honeypot-Feld optional

### 11.5 Datenschutz

- E-Mail mit Consent speichern
- IP nur gehasht speichern
- User-Agent optional hashen
- Export- und Löschfunktion später vorbereiten
- Agent Logs nicht öffentlich anzeigen

---

## 12. Rate Limits und Kostenkontrolle

MVP-interne Limits:

- max. 5 Ideenläufe pro Nutzer pro Tag
- max. 10 Ideen pro Ideenlauf
- max. 3 Produktbrief-Generierungen pro Idee
- max. 3 Landingpage-Generierungen pro Idee
- max. 50 öffentliche Signups pro Minute pro Landingpage-IP-Bereich

AgentRun speichert Token und Kostenschätzung.

Später:
- sichtbares Credit-System
- Monatslimits
- Pro-Plan

---

## 13. Validierungslogik ohne KI

Vor dem Validation Agent sollte es eine deterministische Basislogik geben.

Regeln:

- visitors < 30 → insufficient_data
- conversion_rate < 2 % → weak
- conversion_rate >= 2 % und < 8 % → medium
- conversion_rate >= 8 % → strong

Der Validation Agent bekommt diese Werte und formuliert daraus eine qualitative Empfehlung.

---

## 14. MVP-Migrationsreihenfolge

1. users
2. user_profiles
3. idea_runs
4. idea_candidates
5. agent_runs
6. product_briefs
7. landing_pages
8. waitlist_signups
9. landing_page_events
10. validation_reports

---

## 15. Teststrategie Backend

### Unit Tests

- Score-Berechnung
- Slug-Generierung
- Pydantic Schema Validierung
- Conversion Rate Berechnung
- Signal Strength Logik

### Integration Tests

- Registrierung/Login
- Profil speichern
- Ideenlauf mit gemocktem LLM
- Produktbrief mit gemocktem LLM
- Landingpage-Veröffentlichung
- Signup-Formular
- Metrics API

### Security Tests MVP

- Nutzer A kann Daten von Nutzer B nicht lesen
- ungültiger Slug wird abgelehnt
- Signup ohne Consent wird abgelehnt
- ungültige E-Mail wird abgelehnt
- private Endpunkte ohne Auth geben 401 zurück

---

## 16. Beispiel-End-to-End-Testfall

1. User registriert sich.
2. User speichert Profil.
3. User startet Ideenlauf.
4. Mock-LLM gibt 10 Ideen zurück.
5. Backend speichert Ideen.
6. User markiert eine Idee als selected.
7. Backend generiert Produktbrief.
8. Backend generiert Landingpage.
9. User veröffentlicht Landingpage.
10. Besucher öffnet /l/{slug}.
11. Event page_view wird gespeichert.
12. Besucher trägt E-Mail ein.
13. WaitlistSignup wird gespeichert.
14. Metrics zeigen visitors=1, signups=1, conversion_rate=100.
15. ValidationReport wird erzeugt.

---

## 17. Konkrete nächste Implementierungsschritte

### Schritt 2.1 Backend-Projekt anlegen

- backend/ Ordner erstellen
- pyproject.toml erstellen
- FastAPI installieren
- app/main.py mit Healthcheck erstellen

### Schritt 2.2 Datenbank anbinden

- PostgreSQL konfigurieren
- SQLModel/SQLAlchemy Setup
- Alembic einrichten

### Schritt 2.3 Kernmodelle implementieren

- User
- UserProfile
- IdeaRun
- IdeaCandidate
- AgentRun

### Schritt 2.4 Auth implementieren

- Register
- Login
- current_user Dependency
- Passwort-Hashing

### Schritt 2.5 Profil-API implementieren

- GET /me
- PUT /me/profile

### Schritt 2.6 Agent Provider Mock

- FakeLLMProvider erstellen
- feste JSON-Antwort für Tests
- Schema-Validierung testen

### Schritt 2.7 IdeaRun API implementieren

- POST /idea-runs
- GET /idea-runs
- GET /idea-runs/{id}

### Schritt 2.8 ProductBrief + LandingPage APIs

- ProductBrief Agent Mock
- LandingPage Agent Mock
- Preview und Publish

### Schritt 2.9 Öffentliche Landingpage

- Jinja2 Template
- GET /l/{slug}
- POST /l/{slug}/signup

### Schritt 2.10 Metrics und Validation

- Event Tracking
- Conversion Rate
- Validation Report

---

## 18. Architekturentscheidung für den MVP

Empfohlene Entscheidung:

Backend zunächst monolithisch mit FastAPI bauen.
Agenten sind interne Module.
Jobs können erst synchron laufen und später in Redis/RQ ausgelagert werden.
Landingpages werden zunächst über FastAPI/Jinja2 gerendert.

Begründung:
- schnell implementierbar
- wenig DevOps
- gute Testbarkeit
- ausreichende Skalierbarkeit für MVP
- später sauber aufteilbar

---

## 19. Definition of Done für Schritt 2

Schritt 2 ist abgeschlossen, wenn:

- Datenbanktabellen fachlich definiert sind
- API-Endpunkte für den MVP definiert sind
- Agentenoutput-Schemas definiert sind
- Sicherheitsanforderungen beschrieben sind
- Implementierungsreihenfolge klar ist
- offene Architekturentscheidungen reduziert sind

Status dieses Dokuments: erfüllt.
