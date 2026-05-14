# IdeaForge AI – Agent and Prompt Specification MVP

## 1. Zweck dieses Dokuments

Dieses Dokument konkretisiert Schritt 4 der Projektplanung: Agentenrollen, Orchestrator-Logik, Prompt-Struktur, JSON-Schemas, Scoring, Fehlerbehandlung und Beispieloutputs für den MVP von IdeaForge AI.

Der MVP nutzt KI-Agenten nicht als unkontrolliertes autonomes System, sondern als klar definierte Backend-Module mit:

- festem Input
- festem Output-Schema
- Versionierung
- Validierung
- Fehlerbehandlung
- Human-in-the-loop-Freigaben

---

## 2. Grundprinzipien für den MVP

### 2.1 Agenten sind Rollen, keine separaten Services

Im MVP werden Agenten als interne Backend-Komponenten implementiert.

Beispiel:

- IdeaDiscoveryAgent
- ProductBriefAgent
- LandingPageAgent
- ValidationAgent

Sie können später in eigene Worker, LangGraph-Nodes oder Microservices ausgelagert werden.

### 2.2 Kein freier Agenten-Chat

Agenten kommunizieren im MVP nicht direkt miteinander.

Stattdessen läuft alles über den Orchestrator:

Android App
→ Backend API
→ Orchestrator
→ Agent
→ Output Validation
→ Datenbank
→ Android App

### 2.3 JSON first

Alle Agenten müssen strukturierte JSON-Outputs liefern.

Keine freien Antworten.
Keine Markdown-Outputs.
Keine Erklärtexte außerhalb des JSON.

### 2.4 Menschliche Freigabe an kritischen Punkten

Keine Landingpage wird ohne Nutzerfreigabe veröffentlicht.
Keine Idee wird automatisch weiterentwickelt.
Keine Agentenempfehlung ersetzt die Nutzerentscheidung.

### 2.5 Scores sind Hypothesen

Alle Markt- und Potenzialbewertungen müssen als Annahmen dargestellt werden, nicht als sichere Fakten.

Pflichtfelder:
- key_assumption
- biggest_risk
- uncertainty_level

---

## 3. MVP-Agentenübersicht

### 3.1 Orchestrator

Aufgaben:
- Workflow steuern
- Inputs vorbereiten
- AgentRun in der Datenbank erstellen
- LLM Provider aufrufen
- JSON validieren
- Fehler reparieren oder abbrechen
- Ergebnisse speichern
- Nutzerfreigaben beachten

### 3.2 Idea Discovery Agent

Aufgaben:
- Nutzerprofil und Zusatzkontext auswerten
- 10 App-Ideen erzeugen
- jede Idee bewerten
- Risiken und Annahmen nennen
- Ideen realistisch und baubar halten

Im MVP kombiniert dieser Agent:
- Marktanalyse
- Ideengenerierung
- Scoring

Später kann er in MarketResearchAgent und IdeaScoringAgent getrennt werden.

### 3.3 Product Brief Agent

Aufgaben:
- ausgewählte Idee in Produktkonzept umwandeln
- Zielgruppe schärfen
- MVP-Funktionen definieren
- Nicht-MVP-Funktionen abgrenzen
- Monetarisierung formulieren
- Validierungshypothese erstellen

### 3.4 Landing Page Agent

Aufgaben:
- aus Produktbrief eine Coming-Soon-Landingpage erstellen
- SEO-Titel und Beschreibung generieren
- Headline/Subheadline schreiben
- Nutzenpunkte und FAQ erstellen
- CTA und Wartelistenpositionierung formulieren

### 3.5 Validation Agent

Aufgaben:
- echte Landingpage-Metriken interpretieren
- Conversion Rate bewerten
- qualitative Empfehlung geben
- nächste Schritte formulieren

---

## 4. Orchestrator-Logik

### 4.1 AgentRun Lifecycle

Status:
- pending
- running
- completed
- failed

Ablauf:

1. API-Endpunkt wird aufgerufen.
2. Orchestrator prüft Auth und Besitzrechte.
3. Orchestrator lädt benötigte Daten aus DB.
4. Orchestrator erstellt agent_runs Eintrag mit status=pending.
5. Status wird auf running gesetzt.
6. Prompt Payload wird gebaut.
7. LLM Provider wird aufgerufen.
8. Output wird als JSON geparst.
9. Output wird gegen Pydantic-Schema validiert.
10. Validierter Output wird normalisiert und gespeichert.
11. AgentRun wird completed.
12. API gibt Ergebnis zurück.

Bei Fehler:
- Fehler im AgentRun speichern
- Status failed
- verständliche API-Fehlermeldung zurückgeben

---

## 5. Prompt-Versionierung

Jeder Prompt hat eine eindeutige Version.

Format:

agent_name_v{major}_{minor}

Beispiele:
- idea_discovery_v1_0
- product_brief_v1_0
- landing_page_v1_0
- validation_v1_0

agent_runs speichert:
- agent_type
- prompt_version
- input_payload
- output_payload
- model_used
- token_input
- token_output
- cost_estimate_usd

Regel:
Prompt-Änderungen, die Output oder Verhalten verändern, erhöhen die Version.

---

## 6. Gemeinsame Systemregeln für alle Agenten

Diese Regeln werden in jeden Agenten-Systemprompt eingebaut.

```text
Du bist ein spezialisierter Produktstrategie-Agent innerhalb von IdeaForge AI.
Antworte ausschließlich mit gültigem JSON nach dem vorgegebenen Schema.
Gib keinen Markdown-Text aus.
Gib keine Erklärungen außerhalb des JSON aus.
Erfinde keine sicheren Marktfakten.
Kennzeichne Annahmen, Risiken und Unsicherheiten klar.
Halte den MVP-Scope realistisch.
Bevorzuge konkrete, validierbare Aussagen gegenüber generischem Marketingtext.
Keine rechtlich, medizinisch oder finanziell riskanten Versprechen formulieren.
Wenn Daten unsicher sind, setze uncertainty_level entsprechend auf medium oder high.
```

---

## 7. Idea Discovery Agent

### 7.1 Ziel

Erzeugt 10 bewertete App-Ideen basierend auf Nutzerprofil und Zusatzkontext.

### 7.2 Input

```json
{
  "user_profile": {
    "interests": ["ai", "productivity"],
    "skills": ["android", "backend"],
    "target_goal": "side_project",
    "market_preference": "b2c",
    "complexity_preference": "medium",
    "monetization_preference": "subscription",
    "excluded_markets": ["gambling"],
    "preferred_language": "de"
  },
  "additional_context": "Ich möchte realistische App-Ideen für ein Nebenprojekt.",
  "idea_count": 10,
  "language": "de"
}
```

### 7.3 Output Schema

```json
{
  "ideas": [
    {
      "title": "string",
      "short_description": "string",
      "target_audience": "string",
      "problem": "string",
      "solution": "string",
      "monetization_model": ["string"],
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

### 7.4 Scoring-Modell

Gesamt: 100 Punkte

- Nachfrage: 0–20
- Problemstärke: 0–20
- Monetarisierung: 0–15
- Konkurrenzlage: 0–15
- technische Machbarkeit: 0–15
- Differenzierung: 0–10
- Wachstumspotenzial: 0–5

Wichtig:
competition_score bedeutet nicht “viel Konkurrenz”, sondern “attraktive Konkurrenzlage”.

Hoher competition_score = Wettbewerb ist vorhanden, aber nicht hoffnungslos überfüllt.
Niedriger competition_score = entweder zu viel Konkurrenz oder kein sichtbarer Markt.

### 7.5 Prompt: idea_discovery_v1_0

```text
Du bist der Idea Discovery Agent von IdeaForge AI.

Aufgabe:
Erzeuge exakt 10 realistische App-Ideen für den Nutzer.
Bewerte jede Idee nach dem vorgegebenen Scoring-Modell.
Die Ideen sollen für einen MVP realistisch validierbar sein.

Nutzerprofil:
{{USER_PROFILE_JSON}}

Zusatzkontext:
{{ADDITIONAL_CONTEXT}}

Scoring:
- Nachfrage: 0–20
- Problemstärke: 0–20
- Monetarisierung: 0–15
- Konkurrenzlage: 0–15
- technische Machbarkeit: 0–15
- Differenzierung: 0–10
- Wachstumspotenzial: 0–5

Regeln:
- Erzeuge exakt 10 Ideen.
- Jede Idee braucht eine klar erkennbare Zielgruppe.
- Jede Idee braucht ein konkretes Problem.
- Jede Idee braucht ein realistisches Monetarisierungsmodell.
- Jede Idee braucht mindestens 2 Risiken.
- Vermeide generische Ideen wie “Fitness App” ohne klare Nische.
- Vermeide Apps mit hohem rechtlichem Risiko, außer du markierst das Risiko klar.
- Halte technische Komplexität passend zur complexity_preference.
- total_score muss die Summe der Teilscore-Werte sein.
- Antworte ausschließlich mit gültigem JSON nach dem Schema.

Output-Schema:
{{IDEA_DISCOVERY_SCHEMA}}
```

### 7.6 Serverseitige Validierung

Pflichtprüfungen:
- ideas.length == 10
- title nicht leer
- target_audience nicht leer
- problem nicht leer
- risks.length >= 2
- Scores in erlaubten Bereichen
- total_score wird serverseitig neu berechnet
- uncertainty_level in [low, medium, high]

Wenn total_score falsch:
- server berechnet neu
- Hinweis im AgentRun metadata speichern

---

## 8. Product Brief Agent

### 8.1 Ziel

Wandelt eine ausgewählte App-Idee in einen klaren Produktbrief um.

### 8.2 Input

```json
{
  "idea": {
    "title": "string",
    "short_description": "string",
    "target_audience": "string",
    "problem": "string",
    "solution": "string",
    "monetization_model": ["string"],
    "total_score": 82,
    "risks": ["string"]
  },
  "user_profile": {},
  "language": "de"
}
```

### 8.3 Output Schema

```json
{
  "product_name": "string",
  "target_audience": "string",
  "core_problem": "string",
  "value_proposition": "string",
  "mvp_features": [
    {
      "name": "string",
      "description": "string",
      "priority": "must|should|could"
    }
  ],
  "non_mvp_features": ["string"],
  "premium_features": ["string"],
  "monetization_model": ["string"],
  "differentiation": "string",
  "validation_hypothesis": "string",
  "risks": ["string"]
}
```

### 8.4 Prompt: product_brief_v1_0

```text
Du bist der Product Brief Agent von IdeaForge AI.

Aufgabe:
Erstelle aus der ausgewählten App-Idee einen realistischen Produktbrief für einen MVP.
Der Produktbrief soll Entwicklern und Gründern helfen, die Idee vor der Entwicklung zu validieren.

Ausgewählte Idee:
{{IDEA_JSON}}

Nutzerprofil:
{{USER_PROFILE_JSON}}

Regeln:
- Halte den MVP klein und baubar.
- Definiere 3 bis 7 MVP-Funktionen.
- Markiere Features mit priority: must, should oder could.
- Trenne klar zwischen MVP und späteren Funktionen.
- Formuliere eine messbare Validierungshypothese.
- Keine unrealistischen Versprechen.
- Keine sensiblen rechtlichen/medizinischen Aussagen ohne Risiko-Hinweis.
- Antworte ausschließlich mit gültigem JSON nach Schema.

Output-Schema:
{{PRODUCT_BRIEF_SCHEMA}}
```

### 8.5 Serverseitige Validierung

Pflichtprüfungen:
- product_name nicht leer
- mvp_features.length zwischen 3 und 7
- mindestens ein must Feature
- validation_hypothesis enthält messbares Signal, z. B. Prozent, Anzahl oder Zeitraum
- risks.length >= 2

---

## 9. Landing Page Agent

### 9.1 Ziel

Erstellt Inhalte für eine Coming-Soon-Landingpage zur Nachfragevalidierung.

### 9.2 Input

```json
{
  "idea": {},
  "product_brief": {},
  "template_name": "minimal_clean",
  "language": "de"
}
```

### 9.3 Output Schema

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
    {
      "question": "string",
      "answer": "string"
    }
  ],
  "privacy_notice": "string"
}
```

### 9.4 Prompt: landing_page_v1_0

```text
Du bist der Landing Page Agent von IdeaForge AI.

Aufgabe:
Erstelle eine SEO-optimierte Coming-Soon-Landingpage für die ausgewählte App-Idee.
Ziel der Landingpage ist nicht Verkauf, sondern Validierung: Interesse messen und Wartelisten-Anmeldungen sammeln.

App-Idee:
{{IDEA_JSON}}

Produktbrief:
{{PRODUCT_BRIEF_JSON}}

Template:
{{TEMPLATE_NAME}}

Regeln:
- Schreibe konkret und zielgruppenorientiert.
- Keine übertriebenen Versprechen.
- Keine Aussagen, die ein fertiges Produkt vortäuschen.
- Klar machen, dass es eine Warteliste / Early Access ist.
- Headline maximal 90 Zeichen.
- SEO Description maximal 160 Zeichen.
- 3 bis 5 Benefit Bullets.
- 3 bis 6 FAQ-Einträge.
- CTA muss zur Warteliste oder Early Access einladen.
- Datenschutz-Hinweis kurz und neutral formulieren.
- Antworte ausschließlich mit gültigem JSON nach Schema.

Output-Schema:
{{LANDING_PAGE_SCHEMA}}
```

### 9.5 Serverseitige Validierung

Pflichtprüfungen:
- headline <= 90 Zeichen
- seo_description <= 160 Zeichen
- benefit_bullets.length zwischen 3 und 5
- faq.length zwischen 3 und 6
- cta_text erwähnt Warteliste, Early Access oder Benachrichtigung
- slug_suggestion wird serverseitig normalisiert und auf Eindeutigkeit geprüft

Slug-Regeln:
- lowercase
- nur a-z, 0-9, Bindestrich
- max. 60 Zeichen
- keine reservierten Slugs wie admin, api, auth, l
- bei Konflikt Suffix anhängen: -2, -3

---

## 10. Validation Agent

### 10.1 Ziel

Bewertet echte Landingpage-Metriken und gibt eine konkrete Empfehlung.

### 10.2 Input

```json
{
  "landing_page": {
    "headline": "string",
    "target_audience": "string",
    "published_at": "timestamp"
  },
  "metrics": {
    "visitors": 120,
    "cta_clicks": 24,
    "signups": 13,
    "conversion_rate": 10.83,
    "days_live": 7
  },
  "feedback_samples": ["string"],
  "deterministic_signal": "strong"
}
```

### 10.3 Output Schema

```json
{
  "signal_strength": "weak|medium|strong|insufficient_data",
  "recommendation": "string",
  "confidence_score": 0,
  "reasoning": "string",
  "next_steps": ["string"]
}
```

### 10.4 Deterministische Vorbewertung

Vor dem Agenten wird serverseitig berechnet:

- visitors < 30 → insufficient_data
- conversion_rate < 2 % → weak
- conversion_rate >= 2 % und < 8 % → medium
- conversion_rate >= 8 % → strong

Der Agent darf diese Einstufung nur mit Begründung leicht anpassen.

### 10.5 Prompt: validation_v1_0

```text
Du bist der Validation Agent von IdeaForge AI.

Aufgabe:
Bewerte die Nachfrage einer Coming-Soon-Landingpage anhand der vorhandenen Metriken.
Gib eine klare Empfehlung, ob die Idee weiterentwickelt, angepasst, weiter getestet oder verworfen werden sollte.

Landingpage:
{{LANDING_PAGE_JSON}}

Metriken:
{{METRICS_JSON}}

Feedback:
{{FEEDBACK_JSON}}

Deterministische Vorbewertung:
{{DETERMINISTIC_SIGNAL}}

Regeln:
- Wenn weniger als 30 Besucher vorhanden sind, ist die Datenlage normalerweise insufficient_data.
- Conversion Rate allein reicht nicht immer; beachte auch CTA Klicks und Feedback.
- Gib keine Scheinsicherheit.
- confidence_score muss zur Datenlage passen.
- Formuliere 3 bis 5 konkrete nächste Schritte.
- Antworte ausschließlich mit gültigem JSON nach Schema.

Output-Schema:
{{VALIDATION_SCHEMA}}
```

### 10.6 Serverseitige Validierung

Pflichtprüfungen:
- signal_strength gültig
- confidence_score 0–100
- next_steps.length zwischen 3 und 5
- bei visitors < 30 darf confidence_score nicht über 55 liegen

---

## 11. JSON Repair Strategy

Wenn ein LLM ungültiges JSON liefert:

1. Originalantwort speichern.
2. Repair Prompt mit Originalantwort und Schema ausführen.
3. Reparierten Output validieren.
4. Wenn weiterhin ungültig: AgentRun failed.

### Repair Prompt v1

```text
Du hast eine Antwort erzeugt, die nicht dem geforderten JSON-Schema entspricht.
Repariere sie.

Regeln:
- Antworte ausschließlich mit gültigem JSON.
- Keine Markdown-Codeblöcke.
- Keine Erklärungen.
- Entferne Felder, die nicht im Schema sind.
- Ergänze fehlende Pflichtfelder mit sinnvollen Werten, ohne Fakten vorzutäuschen.

Schema:
{{SCHEMA_JSON}}

Ungültige Antwort:
{{RAW_OUTPUT}}
```

Maximal ein Repair-Versuch im MVP.

---

## 12. Fehlerbehandlung

### 12.1 Fehlerarten

- invalid_json
- schema_validation_failed
- provider_timeout
- provider_rate_limited
- provider_auth_failed
- unsafe_content
- insufficient_input
- internal_error

### 12.2 Nutzerfreundliche Fehlermeldungen

invalid_json / schema_validation_failed:
"Die KI-Antwort konnte nicht sauber verarbeitet werden. Bitte versuche es erneut."

provider_timeout:
"Die Generierung hat zu lange gedauert. Bitte versuche es erneut."

provider_rate_limited:
"Das Nutzungslimit wurde erreicht. Bitte versuche es später erneut."

insufficient_input:
"Bitte ergänze dein Profil oder gib mehr Kontext an."

---

## 13. Safety- und Qualitätsregeln

### 13.1 Sensible Branchen

Sensible Kategorien:
- Medizin/Gesundheit
- Finanzen/Investing
- Recht
- Kinder/Minderjährige
- psychische Gesundheit
- Glücksspiel
- Dating/sexuelle Inhalte

Regeln:
- sensible Risiken klar markieren
- keine Heilungsversprechen
- keine Anlageversprechen
- keine Rechtsberatung als Produktversprechen
- Glücksspiel im MVP standardmäßig ausschließen

### 13.2 Landingpage-Claims

Verboten:
- “garantiert”
- “heilt”
- “macht dich reich”
- “rechtssicher” ohne Prüfung
- “medizinisch bewiesen” ohne Quelle

Empfohlen:
- “hilft dir dabei”
- “entwickelt für”
- “geplant ist”
- “Early Access”
- “Warteliste”

### 13.3 Qualität der Ideen

Eine gute Idee braucht:
- konkrete Zielgruppe
- konkretes Problem
- klares Nutzungsszenario
- realistische Monetarisierung
- MVP-fähigen Scope
- unterscheidbare Positionierung

Eine schlechte Idee ist:
- zu breit
- rein trendgetrieben
- technisch zu groß
- rechtlich riskant ohne Plan
- nicht monetarisierbar
- nicht über Landingpage validierbar

---

## 14. Provider-Abstraktion

### 14.1 Interface

```python
class LLMProvider:
    async def generate_json(
        self,
        system_prompt: str,
        user_payload: dict,
        schema: dict,
        model: str,
        temperature: float,
    ) -> dict:
        ...
```

### 14.2 Modellstrategie MVP

Idea Discovery:
- stärkeres Modell, weil Qualität wichtig ist
- temperature 0.7

Product Brief:
- mittleres/starkes Modell
- temperature 0.4

Landing Page:
- kreativer, aber kontrolliert
- temperature 0.6

Validation:
- analytisch
- temperature 0.2

### 14.3 Kostenkontrolle

- max_tokens pro Agent begrenzen
- 10 Ideen pro Lauf
- AgentRun-Kosten speichern
- tägliche Nutzerlimits
- Output-Validierung statt mehrfacher Korrekturrunden

---

## 15. Beispieloutput Idea Discovery

```json
{
  "ideas": [
    {
      "title": "FokusCoach für Solo-Developer",
      "short_description": "Eine App, die Solo-Entwicklern hilft, Nebenprojekte in kleine fokussierte Arbeitssprints zu strukturieren.",
      "target_audience": "Solo-Entwickler und Indie Hacker mit begrenzter Freizeit",
      "problem": "Viele Nebenprojekte scheitern, weil Aufgaben zu groß, unklar priorisiert und nicht regelmäßig validiert werden.",
      "solution": "Die App übersetzt Projektziele in kleine Wochen-Sprints, erinnert an Review-Zeitpunkte und fordert konkrete Fortschrittsentscheidungen ein.",
      "monetization_model": ["freemium", "subscription"],
      "demand_score": 15,
      "pain_score": 16,
      "monetization_score": 11,
      "competition_score": 9,
      "feasibility_score": 14,
      "differentiation_score": 7,
      "growth_score": 3,
      "total_score": 75,
      "score_reasoning": "Klares Problem bei einer zahlungsbereiten Nische, technisch gut machbar, aber mit Konkurrenz durch Todo- und Projektmanagement-Tools.",
      "key_assumption": "Solo-Developer bevorzugen ein spezialisiertes Tool gegenüber bestehenden Todo-Apps.",
      "biggest_risk": "Die Zielgruppe könnte bestehende Tools wie Notion, Linear oder Todoist als ausreichend empfinden.",
      "uncertainty_level": "medium",
      "risks": ["starke indirekte Konkurrenz", "Nutzungsgewohnheiten schwer zu ändern"],
      "tags": ["productivity", "indie-hacker", "developer-tools"]
    }
  ]
}
```

Hinweis:
Im echten Output müssen exakt 10 Ideen enthalten sein.

---

## 16. Beispieloutput Product Brief

```json
{
  "product_name": "FokusCoach",
  "target_audience": "Solo-Developer, die neben Beruf oder Studium eigene App-Projekte bauen",
  "core_problem": "Nebenprojekte verlieren Momentum, weil Planung, Priorisierung und Validierung nicht in kleine umsetzbare Schritte übersetzt werden.",
  "value_proposition": "FokusCoach hilft Solo-Developern, aus großen Projektideen wöchentliche, realistische Entwicklungssprints mit klarer Entscheidung am Ende zu machen.",
  "mvp_features": [
    {
      "name": "Projektziel erfassen",
      "description": "Nutzer beschreibt sein Nebenprojekt und das gewünschte Ergebnis.",
      "priority": "must"
    },
    {
      "name": "Wochensprint generieren",
      "description": "Die App erzeugt 3 bis 5 konkrete Aufgaben für die nächste Woche.",
      "priority": "must"
    },
    {
      "name": "Review-Fragen",
      "description": "Am Ende der Woche beantwortet der Nutzer kurze Fragen zu Fortschritt und Blockern.",
      "priority": "must"
    }
  ],
  "non_mvp_features": ["Team-Modus", "GitHub-Integration", "Kalender-Sync"],
  "premium_features": ["unbegrenzte Projekte", "KI-Review historischer Fortschritte", "Export als Roadmap"],
  "monetization_model": ["freemium", "monthly subscription"],
  "differentiation": "Stärker auf Solo-Developer und Nebenprojekt-Momentum fokussiert als generische Todo-Apps.",
  "validation_hypothesis": "Wenn mindestens 8 Prozent der Landingpage-Besucher ihre E-Mail eintragen, ist die Idee stark genug für einen klickbaren MVP-Prototyp.",
  "risks": ["Konkurrenz durch etablierte Produktivitätstools", "Nutzer könnten keinen weiteren Planungsprozess wollen"]
}
```

---

## 17. Beispieloutput Landing Page

```json
{
  "slug_suggestion": "fokuscoach",
  "seo_title": "FokusCoach – Nebenprojekte fokussiert umsetzen",
  "seo_description": "FokusCoach hilft Solo-Developern, Nebenprojekte in realistische Wochensprints zu übersetzen und Momentum aufzubauen.",
  "headline": "Bring dein Nebenprojekt jede Woche sichtbar voran",
  "subheadline": "FokusCoach plant kleine, realistische Sprints für Solo-Developer, damit Ideen nicht im Backlog verschwinden.",
  "problem_section": "Viele App-Ideen starten motiviert, verlieren aber nach wenigen Wochen an Fokus. Aufgaben sind zu groß, Prioritäten unklar und Fortschritt schwer messbar.",
  "solution_section": "FokusCoach verwandelt dein Projektziel in klare Wochensprints, Review-Fragen und nächste Entscheidungen, damit du kontinuierlich weiterkommst.",
  "benefit_bullets": [
    "Plane jede Woche nur die wichtigsten nächsten Schritte",
    "Erkenne Blocker früh statt nach Monaten",
    "Halte Nebenprojekte realistisch und validierbar",
    "Baue Momentum ohne komplexes Projektmanagement"
  ],
  "audience_section": "Für Solo-Developer, Indie Hacker und Studierende, die eigene Apps nebenbei bauen.",
  "cta_text": "Auf die Early-Access-Warteliste setzen",
  "faq": [
    {
      "question": "Ist FokusCoach schon verfügbar?",
      "answer": "Noch nicht. Du kannst dich auf die Warteliste setzen und wirst informiert, sobald der erste Testzugang bereit ist."
    },
    {
      "question": "Für wen ist die App gedacht?",
      "answer": "Für Solo-Developer und Indie Hacker, die Nebenprojekte strukturierter und fokussierter umsetzen möchten."
    },
    {
      "question": "Kostet die Warteliste etwas?",
      "answer": "Nein. Die Anmeldung ist kostenlos und unverbindlich."
    }
  ],
  "privacy_notice": "Mit deiner Anmeldung stimmst du zu, per E-Mail über den Early Access informiert zu werden. Du kannst dich jederzeit wieder austragen."
}
```

---

## 18. Beispieloutput Validation Report

```json
{
  "signal_strength": "strong",
  "recommendation": "Die Idee sollte als klickbarer MVP-Prototyp weiterentwickelt werden. Die Conversion Rate deutet auf ein klares Interesse der angesprochenen Zielgruppe hin.",
  "confidence_score": 78,
  "reasoning": "Die Landingpage hat mehr als 30 Besucher und eine Conversion Rate über 8 Prozent. Das ist für eine Coming-Soon-Seite ein starkes Signal. Die Datenlage ist noch nicht groß genug für eine finale Produktentscheidung, aber ausreichend für den nächsten Validierungsschritt.",
  "next_steps": [
    "Mit 5 bis 10 Wartelisten-Nutzern kurze Interviews führen",
    "Die häufigsten Schmerzpunkte aus den Gesprächen sammeln",
    "Einen klickbaren MVP-Prototyp mit den drei wichtigsten Funktionen bauen",
    "Eine zweite Landingpage-Variante mit konkreterem Nutzenversprechen testen"
  ]
}
```

---

## 19. Human-in-the-loop-Regeln

### 19.1 Nach Idea Discovery

Nutzer muss eine Idee manuell auswählen.

Kein automatisches Weiterführen der Top-Score-Idee.

### 19.2 Nach Product Brief

Nutzer kann Produktbrief bearbeiten oder akzeptieren.

### 19.3 Vor Veröffentlichung

Nutzer muss aktiv bestätigen:
- Texte geprüft
- keine falschen Versprechen
- Datenschutz-Hinweis vorhanden
- Veröffentlichung gewünscht

### 19.4 Nach Validation

Agent gibt Empfehlung, aber Nutzer entscheidet.

---

## 20. Implementierungsreihenfolge Agenten

### Phase 1: Schemas und Fake Provider

1. Pydantic-Schemas für alle Agentenoutputs erstellen.
2. FakeLLMProvider implementieren.
3. Beispieloutputs als Testfixtures speichern.
4. Schema-Validierung testen.

### Phase 2: Orchestrator-Grundlage

1. AgentRun Service erstellen.
2. BaseAgent-Klasse definieren.
3. Prompt-Versionierung integrieren.
4. JSON Parsing und Repair Hook vorbereiten.

### Phase 3: Idea Discovery

1. idea_discovery_v1_0 Prompt speichern.
2. IdeaDiscoveryAgent implementieren.
3. Scoring serverseitig validieren.
4. POST /idea-runs integrieren.

### Phase 4: Product Brief

1. product_brief_v1_0 Prompt speichern.
2. ProductBriefAgent implementieren.
3. Output validieren und speichern.
4. API integrieren.

### Phase 5: Landing Page

1. landing_page_v1_0 Prompt speichern.
2. LandingPageAgent implementieren.
3. Slug-Normalisierung bauen.
4. Landingpage speichern.

### Phase 6: Validation

1. deterministische Signalberechnung implementieren.
2. validation_v1_0 Prompt speichern.
3. ValidationAgent implementieren.
4. Report speichern.

### Phase 7: Robustheit

1. Repair Prompt integrieren.
2. Provider Timeouts behandeln.
3. Rate Limits ergänzen.
4. AgentRun-Kosten speichern.

---

## 21. Akzeptanzkriterien für Agenten-MVP

Der Agenten-MVP ist fertig, wenn:

1. Idea Discovery erzeugt exakt 10 valide Ideen.
2. Jede Idee hat Scores, Risiken, Annahmen und Unsicherheitsgrad.
3. Product Brief erzeugt 3 bis 7 MVP-Features.
4. Landing Page Output erfüllt Längen- und Strukturregeln.
5. Validation Report berücksichtigt Metriken und Datenlage.
6. Ungültige JSON-Antworten werden einmal repariert oder sauber abgebrochen.
7. Jeder Agentenlauf wird in agent_runs gespeichert.
8. Kein Agent veröffentlicht Inhalte ohne Nutzerfreigabe.
9. Scores werden serverseitig geprüft.
10. Fehler werden nutzerfreundlich zurückgegeben.

---

## 22. Definition of Done für Schritt 4

Schritt 4 ist abgeschlossen, wenn:

- Agentenrollen definiert sind
- Orchestrator-Logik definiert ist
- Prompt-Versionierung definiert ist
- Systemregeln definiert sind
- Prompts für alle MVP-Agenten dokumentiert sind
- JSON-Schemas dokumentiert sind
- Validierungsregeln dokumentiert sind
- Fehler- und Repair-Strategie dokumentiert ist
- Beispieloutputs vorhanden sind
- Implementierungsreihenfolge klar ist

Status dieses Dokuments: erfüllt.
