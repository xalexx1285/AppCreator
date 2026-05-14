# IdeaForge AI – MVP Product Requirements Document

## 1. Arbeitstitel

IdeaForge AI

Alternative Namen:
- AppFoundry AI
- VentureForge AI
- LaunchPilot AI

Empfohlener MVP-Name: IdeaForge AI

Begründung: Der Name beschreibt klar den Kernnutzen: Aus rohen Ideen werden strukturierte, validierbare Produktchancen geformt.

---

## 2. Kurzbeschreibung

IdeaForge AI ist eine Android-App, die Solo-Entwicklern, Gründern und Produktteams hilft, neue App-Ideen systematisch zu finden, zu bewerten, zu planen und über eine Coming-Soon-Landingpage zu validieren.

Die App nutzt mehrere KI-Agenten, aber im MVP werden diese als kontrollierte Pipeline umgesetzt, nicht als frei kommunizierendes autonomes System.

MVP-Kernprozess:

Nutzerprofil → Ideengenerierung → Ideenbewertung → Nutzerauswahl → Produktbrief → Landingpage → Warteliste → Validierungsreport

---

## 3. Produktvision

IdeaForge AI soll eine mobile KI-Produktwerkstatt werden, mit der Nutzer aus Marktannahmen und Interessen konkrete, testbare App-Konzepte entwickeln können.

Langfristige Vision:

Eine Android-first Plattform, die digitale Produktideen nicht nur generiert, sondern bis zur frühen Marktnachfrage validiert und später in Richtung MVP-Spezifikation, Code-Startpunkt und Launch-Plan weiterführt.

---

## 4. MVP-Ziel

Das MVP soll beweisen, dass Nutzer bereit sind, eine mobile KI-App zu verwenden, um App-Ideen strukturiert zu entdecken und über Landingpages zu testen.

Der MVP ist erfolgreich, wenn ein Nutzer ohne manuelle Recherche:

1. ein Profil anlegt,
2. 10 bewertete App-Ideen generiert,
3. eine Idee auswählt,
4. daraus einen Produktbrief erzeugt,
5. eine Coming-Soon-Landingpage erstellt,
6. diese veröffentlichen oder als Preview anzeigen kann,
7. Wartelisten-Anmeldungen misst,
8. eine einfache Validierungsempfehlung erhält.

---

## 5. Kernproblem

Viele Entwickler und Gründer bauen Apps aus Bauchgefühl, ohne vorher genug Nachfrage zu prüfen.

Typische Probleme:

- Ideen sind zu generisch.
- Zielgruppen sind unscharf.
- Konkurrenz wird nicht geprüft.
- MVP-Scope ist zu groß.
- Monetarisierung ist unklar.
- Landingpages werden zu spät oder gar nicht erstellt.
- Entscheidungen basieren auf Meinung statt auf Signalen.

IdeaForge AI löst dieses Problem durch einen geführten Prozess von Idee zu Validierung.

---

## 6. Zielgruppe

### Primäre Zielgruppe

Solo-App-Entwickler und Indie Hacker, die profitable App- oder Micro-SaaS-Ideen finden und schnell testen wollen.

Eigenschaften:
- technisch interessiert
- oft begrenzte Zeit
- sucht Nebenprojekte oder Startup-Ideen
- möchte nicht monatelang an falschen Ideen bauen
- akzeptiert KI-Unterstützung
- bevorzugt schnelle, praktische Ergebnisse

### Sekundäre Zielgruppen

- Gründer in der Frühphase
- Produktmanager
- kleine Agenturen
- No-Code-Builder
- Studierende mit Startup-Interesse
- Creator mit digitalen Produktideen

### Nicht-Zielgruppe im MVP

- große Enterprise-Teams
- Nutzer ohne technisches oder unternehmerisches Interesse
- Nutzer, die eine komplett fertige App per Knopfdruck erwarten
- Nutzer, die sofort Play-Store-ready Code wollen

---

## 7. Nutzenversprechen

Hauptversprechen:

Von einer groben Interessenlage zu einer validierbaren App-Idee mit Landingpage in wenigen Minuten.

Sekundäre Nutzen:

- bessere Ideen durch strukturierte Bewertung
- weniger Zeitverschwendung
- schnellere Produktvalidierung
- klare MVP-Abgrenzung
- messbare Nachfrage über Wartelisten
- bessere Entscheidungsgrundlage vor der eigentlichen Entwicklung

---

## 8. MVP-Scope

### Enthalten im MVP

1. Android-App mit Login
2. Nutzerprofil / Interessenabfrage
3. KI-basierte Ideengenerierung
4. Scoring jeder Idee von 1–100
5. Ideenliste mit Auswahlfunktion
6. Produktbrief für ausgewählte Idee
7. Landingpage-Generator
8. Landingpage-Preview
9. einfache Veröffentlichung über Backend-Subdomain oder Preview-Link
10. Wartelistenformular
11. Speicherung von E-Mail-Anmeldungen
12. Validierungsdashboard mit Conversion Rate
13. KI-basierte Empfehlung: weiterverfolgen, anpassen oder verwerfen

### Nicht enthalten im MVP

- automatische Entwicklung der eigentlichen App
- vollständige Codegenerierung
- Play-Store- oder App-Store-Scraping in Tiefe
- komplexes A/B-Testing
- eigene Domain-Verwaltung
- Zahlungsintegration
- Team-Funktionen
- Rollen/Rechte-System
- CRM-Integration
- Werbekampagnen-Automatisierung
- vollautonome Agenten ohne Nutzerfreigabe

---

## 9. Hauptfunktionen

### 9.1 Onboarding und Nutzerprofil

Ziel:
Der Nutzer gibt genug Kontext, damit die KI nicht generische Ideen erzeugt.

Eingaben:
- Interessenbereiche
- technische Fähigkeiten
- Business-Fähigkeiten
- gewünschter App-Typ
- Ziel: Nebenprojekt, Startup, Kundenprojekt, Lernprojekt
- gewünschter Markt: B2C, B2B oder egal
- maximale technische Komplexität
- bevorzugtes Monetarisierungsmodell

MVP-Felder:
- interests: Liste von Kategorien
- skills: Liste von Fähigkeiten
- target_goal: Enum
- market_preference: Enum
- complexity_preference: low / medium / high
- monetization_preference: subscription / one-time / freemium / ads / unknown

---

### 9.2 Ideengenerierung

Ziel:
Der Nutzer erhält eine Liste realistischer App-Ideen.

Output pro Idee:
- Titel
- Kurzbeschreibung
- Zielgruppe
- Problem
- Lösung
- Monetarisierungsmodell
- technische Schwierigkeit
- Risiken
- Score 1–100
- Score-Begründung

MVP-Regel:
Pro Lauf werden 10 Ideen generiert.

Später erweiterbar auf 20+ Ideen.

---

### 9.3 Ideenbewertung

Ziel:
Ideen sollen nachvollziehbar bewertet werden.

Scoring-Kriterien:

- Nachfrage: 0–20
- Problemstärke: 0–20
- Monetarisierung: 0–15
- Konkurrenzlage: 0–15
- technische Machbarkeit: 0–15
- Differenzierung: 0–10
- Wachstumspotenzial: 0–5

Gesamt: 100

Jede Bewertung muss enthalten:
- Score
- kurze Begründung
- wichtigste Annahme
- größtes Risiko
- Unsicherheitsgrad: low / medium / high

---

### 9.4 Ideen-Dashboard

Ziel:
Der Nutzer kann Ideen vergleichen und auswählen.

Funktionen:
- Ideen als Karten anzeigen
- nach Score sortieren
- Detailansicht öffnen
- Idee löschen
- Idee favorisieren
- Idee zur Produktplanung freigeben

MVP-Beschränkung:
Pro Ideenlauf kann zunächst eine Idee zur Landingpage-Phase weitergeführt werden.

---

### 9.5 Produktbrief-Agent

Ziel:
Aus einer Idee wird ein klarer Produktplan.

Output:
- Produktname
- Zielgruppe
- Kernproblem
- Nutzenversprechen
- MVP-Funktionen
- Nicht-MVP-Funktionen
- Premium-Funktionen
- Monetarisierungsmodell
- Differenzierung
- Hauptrisiken
- Validierungshypothese

Validierungshypothese-Beispiel:
"Wenn mindestens 8 % der Landingpage-Besucher ihre E-Mail eintragen, ist die Nachfrage stark genug für einen MVP-Prototyp."

---

### 9.6 Landingpage-Generator

Ziel:
Eine Coming-Soon-Landingpage zur Nachfragevalidierung erstellen.

Output:
- SEO-Titel
- SEO-Beschreibung
- Headline
- Subheadline
- Problemabschnitt
- Lösungsabschnitt
- 3–5 Nutzenpunkte
- Zielgruppenabschnitt
- CTA-Text
- Wartelistenformular
- FAQ
- Datenschutz-Hinweisplatzhalter

MVP-Templates:
- Minimal Clean
- SaaS Dark
- Mobile App Bright

Im MVP reicht auch ein einzelnes sauberes Template, wenn Zeit knapp ist.

---

### 9.7 Landingpage-Preview und Veröffentlichung

Ziel:
Der Nutzer kann die Seite prüfen und freigeben.

MVP-Funktionen:
- Preview in der Android-App über WebView oder serverseitigen Preview-Link
- Button: Veröffentlichung freigeben
- öffentlicher Slug, z. B. /l/ai-meal-planner
- Wartelistenformular speichert E-Mails

Wichtige Regel:
Keine Veröffentlichung ohne explizite Nutzerfreigabe.

---

### 9.8 Validierungsdashboard

Ziel:
Der Nutzer sieht, ob die Idee Nachfrage erzeugt.

MVP-Metriken:
- Besucher
- Wartelisten-Anmeldungen
- Conversion Rate
- Zeitraum
- Top-Traffic-Quelle, falls vorhanden

Validierungsstatus:
- schwaches Signal
- mittleres Signal
- starkes Signal

Basislogik:
- unter 2 % Conversion: schwach
- 2–8 % Conversion: mittel
- über 8 % Conversion: stark

KI-Empfehlung:
- weiterentwickeln
- Positionierung ändern
- Zielgruppe ändern
- Landingpage verbessern
- Idee verwerfen

---

## 10. Multi-Agent-Struktur für den MVP

Im MVP werden die Agenten als Backend-Module mit klaren Prompts und JSON-Schemas umgesetzt.

### 10.1 Orchestrator-Agent

Verantwortung:
- Workflow steuern
- Input validieren
- Agentenläufe starten
- Ergebnisse speichern
- Fehler behandeln
- Nutzerfreigaben respektieren

### 10.2 Idea Discovery Agent

Verantwortung:
- 10 App-Ideen erzeugen
- Nutzerprofil berücksichtigen
- Marktannahmen formulieren
- Zielgruppen und Probleme definieren

### 10.3 Idea Scoring Agent

Verantwortung:
- Ideen nach Scoring-Modell bewerten
- Score begründen
- Risiken und Unsicherheiten markieren

Hinweis:
Im ersten MVP kann Discovery + Scoring in einem LLM-Aufruf kombiniert werden. Später sollten sie getrennt werden.

### 10.4 Product Brief Agent

Verantwortung:
- ausgewählte Idee zu Produktkonzept ausarbeiten
- MVP-Scope begrenzen
- Monetarisierung und Validierungshypothese definieren

### 10.5 Landingpage Agent

Verantwortung:
- Landingpage-Texte erstellen
- SEO-Daten generieren
- CTA und FAQ formulieren
- Text an Template-Struktur anpassen

### 10.6 Validation Agent

Verantwortung:
- Metriken bewerten
- Conversion interpretieren
- Empfehlung geben
- nächste Schritte vorschlagen

---

## 11. Human-in-the-Loop-Punkte

### Punkt 1: Onboarding
Nutzer definiert Interessen, Fähigkeiten und Ziel.

### Punkt 2: Ideenauswahl
Nutzer entscheidet, welche Idee weitergeführt wird.

### Punkt 3: Produktbrief-Prüfung
Nutzer kann Produktbrief akzeptieren oder bearbeiten.

### Punkt 4: Landingpage-Freigabe
Nutzer muss Veröffentlichung explizit bestätigen.

### Punkt 5: Validierungsentscheidung
Nutzer entscheidet anhand der Empfehlung, ob die Idee weiterentwickelt wird.

---

## 12. Datenmodelle auf Produktebene

### User
- id
- email
- name
- created_at

### UserProfile
- id
- user_id
- interests
- skills
- target_goal
- market_preference
- complexity_preference
- monetization_preference
- created_at
- updated_at

### IdeaRun
- id
- user_id
- status
- input_brief
- created_at
- completed_at

### IdeaCandidate
- id
- idea_run_id
- title
- description
- target_audience
- problem
- solution
- monetization_model
- demand_score
- pain_score
- monetization_score
- competition_score
- feasibility_score
- differentiation_score
- growth_score
- total_score
- uncertainty_level
- risks
- status
- created_at

### ProductBrief
- id
- idea_candidate_id
- product_name
- target_audience
- core_problem
- value_proposition
- mvp_features
- non_mvp_features
- premium_features
- monetization_model
- differentiation
- validation_hypothesis
- risks
- created_at

### LandingPage
- id
- idea_candidate_id
- slug
- seo_title
- seo_description
- headline
- subheadline
- sections
- faq
- cta_text
- template_name
- status
- published_url
- created_at
- published_at

### WaitlistSignup
- id
- landing_page_id
- email
- source
- consent
- ip_hash
- created_at

### LandingPageEvent
- id
- landing_page_id
- event_type
- metadata
- created_at

### ValidationReport
- id
- landing_page_id
- visitors
- signups
- conversion_rate
- signal_strength
- recommendation
- confidence_score
- created_at

### AgentRun
- id
- user_id
- agent_type
- input_payload
- output_payload
- model_used
- token_usage
- status
- error_message
- created_at
- completed_at

---

## 13. Empfohlene technische Architektur für den MVP

### Android

- Kotlin
- Jetpack Compose
- Material 3
- Navigation Compose
- ViewModel
- Kotlin Coroutines
- StateFlow
- Room für lokalen Cache
- DataStore für Einstellungen
- Retrofit oder Ktor Client

### Backend

Empfohlen:
- FastAPI
- PostgreSQL
- SQLAlchemy oder SQLModel
- Redis + RQ/Celery für längere Agentenjobs
- JWT Auth oder Supabase Auth
- LLM-Aufrufe nur serverseitig

### Landingpages

MVP-Variante:
- serverseitig gerenderte Landingpage über FastAPI/Jinja2 oder separates kleines Next.js-Frontend
- öffentliche URLs unter /l/{slug}
- Formular POST /api/landing-pages/{slug}/signup

Einfachste MVP-Umsetzung:
- FastAPI liefert HTML-Templates aus
- PostgreSQL speichert Inhalte und Signups

---

## 14. API-MVP

### Auth / Profile

POST /auth/register
POST /auth/login
GET /me
PUT /me/profile

### Ideen

POST /idea-runs
GET /idea-runs
GET /idea-runs/{id}
GET /ideas/{id}
PATCH /ideas/{id}

### Produktbrief

POST /ideas/{id}/product-brief
GET /ideas/{id}/product-brief
PATCH /product-briefs/{id}

### Landingpage

POST /ideas/{id}/landing-page
GET /landing-pages/{id}
PATCH /landing-pages/{id}
POST /landing-pages/{id}/publish
GET /l/{slug}
POST /l/{slug}/signup

### Validierung

GET /landing-pages/{id}/metrics
POST /landing-pages/{id}/validation-report
GET /landing-pages/{id}/validation-report

---

## 15. MVP-Screens Android

1. Login / Register
2. Onboarding: Interessen
3. Onboarding: Fähigkeiten und Ziel
4. Dashboard
5. Neuer Ideenlauf
6. Ideenliste
7. Ideendetail
8. Produktbrief
9. Landingpage Generator
10. Landingpage Preview
11. Veröffentlichung bestätigen
12. Validierungsdashboard
13. Einstellungen

---

## 16. Akzeptanzkriterien MVP

### Onboarding

- Nutzer kann sich registrieren oder einloggen.
- Nutzer kann Interessen, Fähigkeiten und Ziel speichern.
- Nutzerprofil wird serverseitig gespeichert.

### Ideengenerierung

- Nutzer kann einen Ideenlauf starten.
- Backend erzeugt mindestens 10 Ideen.
- Jede Idee enthält Score, Beschreibung, Zielgruppe, Problem, Lösung und Risiko.
- Ideen werden persistiert.
- Android-App zeigt Ideen als Liste an.

### Ideenauswahl

- Nutzer kann eine Idee favorisieren.
- Nutzer kann eine Idee löschen oder ausblenden.
- Nutzer kann eine Idee zur Produktbrief-Phase freigeben.

### Produktbrief

- Backend erzeugt einen Produktbrief für eine ausgewählte Idee.
- Nutzer kann Produktbrief lesen.
- Nutzer kann mindestens Name, Nutzenversprechen und MVP-Funktionen bearbeiten.

### Landingpage

- Backend erzeugt Landingpage-Inhalte.
- Nutzer sieht eine Preview.
- Nutzer kann Veröffentlichung bestätigen.
- Öffentliche Landingpage ist über Slug erreichbar.
- Wartelistenformular speichert E-Mails mit Consent.

### Validierung

- Pageviews werden gezählt.
- Signups werden gezählt.
- Conversion Rate wird berechnet.
- Validierungs-Agent erstellt Empfehlung.

---

## 17. Datenschutz und Sicherheit im MVP

Pflichtanforderungen:

- keine LLM API Keys in der Android-App
- alle KI-Aufrufe über Backend
- HTTPS für alle API-Aufrufe
- Auth Token sicher speichern
- E-Mail-Adressen nur mit Consent sammeln
- IP-Adressen nur gehasht oder anonymisiert speichern
- Nutzer kann Landingpage deaktivieren
- Nutzer kann Wartelisten-E-Mails exportieren
- Nutzer kann Wartelisten-E-Mails löschen
- Prompt- und Agentenlogs dürfen keine unnötigen personenbezogenen Daten enthalten

Landingpage-Pflicht:
- Datenschutz-Hinweis
- Consent Checkbox
- Impressum/Betreiberhinweis als Platzhalter oder konfigurierbares Feld

---

## 18. Risiken und Gegenmaßnahmen

### Risiko: Ideen sind zu generisch
Gegenmaßnahme:
- Nutzerprofil erzwingen
- Scoring begründen lassen
- Ideen mit Unsicherheitsgrad markieren

### Risiko: Bewertungen wirken objektiver als sie sind
Gegenmaßnahme:
- Scores als Hypothesen darstellen
- Warnhinweis: Marktvalidierung erforderlich
- Quellen und Annahmen getrennt speichern

### Risiko: LLM-Kosten steigen schnell
Gegenmaßnahme:
- 10 Ideen pro Lauf begrenzen
- Ergebnisse cachen
- Agentenläufe protokollieren
- Rate Limits pro Nutzer

### Risiko: Nutzer veröffentlicht rechtlich problematische Landingpages
Gegenmaßnahme:
- Freigabe-Checkliste
- keine automatischen medizinischen/finanziellen Versprechen
- Risiko-Branchen markieren

### Risiko: Spam auf Wartelistenformular
Gegenmaßnahme:
- Rate Limiting
- Honeypot-Feld
- optional Captcha später

### Risiko: Prompt Injection durch externe Webdaten
Gegenmaßnahme:
- im MVP keine ungefilterte Web-Autonomie
- externe Inhalte nur als Daten behandeln
- Output-Schema validieren

---

## 19. Erfolgskriterien für den MVP

Technische Erfolgskriterien:
- vollständiger End-to-End-Flow funktioniert
- Landingpage öffentlich erreichbar
- Signups werden korrekt gespeichert
- Conversion Rate wird korrekt berechnet
- Agentenoutputs sind JSON-validiert

Produkt-Erfolgskriterien für Beta:
- 10 Testnutzer erstellen mindestens je 1 Ideenlauf
- mindestens 50 % erstellen eine Landingpage
- mindestens 30 % veröffentlichen eine Landingpage
- mindestens 3 Landingpages erhalten echte Wartelisten-Anmeldungen
- Nutzer bewerten die Ideequalität durchschnittlich mit mindestens 7/10

---

## 20. Erste Entwicklungsreihenfolge

1. Backend-Datenmodelle erstellen
2. Auth und Nutzerprofil implementieren
3. Android-Onboarding bauen
4. IdeaRun API bauen
5. Idea Discovery Prompt + JSON Schema bauen
6. Ideenliste in Android anzeigen
7. Ideendetail und Auswahl bauen
8. Product Brief Agent bauen
9. Product Brief Screen bauen
10. Landingpage Agent bauen
11. Landingpage Template bauen
12. Publish-Flow bauen
13. Waitlist Signup bauen
14. Metrics und Validation Report bauen
15. Beta-Test vorbereiten

---

## 21. Offene Produktentscheidungen

1. Soll der MVP mit eigener Auth starten oder Supabase Auth nutzen?
2. Wird die Landingpage im FastAPI-Backend gerendert oder als separates Next.js-Frontend?
3. Soll der erste MVP echte Web-/Trenddaten nutzen oder nur KI-basierte Marktannahmen?
4. Soll der Nutzer Landingpage-Texte vollständig bearbeiten können oder nur ausgewählte Felder?
5. Soll es direkt ein Credit-System geben oder erst interne Rate Limits?

Empfehlung für Geschwindigkeit:
- Supabase Auth oder einfache JWT Auth
- FastAPI + PostgreSQL
- Landingpages zunächst mit FastAPI/Jinja2
- keine komplexe Web-Recherche im ersten MVP
- interne Rate Limits statt sichtbarem Credit-System

---

## 22. MVP-Definition in einem Satz

IdeaForge AI MVP ist eine Android-App, die aus einem Nutzerprofil zehn bewertete App-Ideen erzeugt, eine ausgewählte Idee in einen Produktbrief und eine Coming-Soon-Landingpage verwandelt und anschließend anhand von Wartelisten-Anmeldungen eine einfache Validierungsempfehlung gibt.
