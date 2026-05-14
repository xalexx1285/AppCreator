# IdeaForge AI – Android Specification MVP

## 1. Zweck dieses Dokuments

Dieses Dokument konkretisiert Schritt 3 der Projektplanung: Android-App-Struktur, Screens, Navigation, State-Management und Implementierungsreihenfolge für den MVP von IdeaForge AI.

Die Android-App ist der primäre Client des Produkts. Sie führt Nutzer durch den Prozess:

Login → Onboarding → Ideenlauf → Ideenbewertung → Ideenauswahl → Produktbrief → Landingpage → Veröffentlichung → Validierung

---

## 2. Android-MVP-Ziel

Die Android-App soll im MVP nicht alle Funktionen eines komplexen Produktmanagement-Tools enthalten, sondern einen geführten, klaren End-to-End-Flow ermöglichen.

MVP-Erfolg:

Ein Nutzer kann auf Android:

1. sich registrieren oder einloggen,
2. sein Profil ausfüllen,
3. einen Ideenlauf starten,
4. 10 bewertete App-Ideen sehen,
5. eine Idee auswählen,
6. einen Produktbrief erzeugen,
7. eine Landingpage generieren,
8. eine Preview prüfen,
9. die Landingpage veröffentlichen,
10. Wartelisten- und Conversion-Daten sehen.

---

## 3. Empfohlener Android-Stack

### Sprache und UI

- Kotlin
- Jetpack Compose
- Material 3
- Navigation Compose

### Architektur

- MVVM mit klarer Domain/Data-Trennung
- UseCases für Geschäftslogik
- Repository Pattern für API und lokalen Cache
- StateFlow für UI-State
- Coroutines für asynchrone Arbeit

### Netzwerk

- Retrofit oder Ktor Client
- OkHttp
- kotlinx.serialization oder Moshi
- HTTP Logging nur im Debug-Build

Empfehlung MVP:
- Retrofit + kotlinx.serialization oder Moshi

### Lokale Speicherung

- DataStore für Auth Token, Einstellungen, Onboarding-Status
- Room für optionalen Cache von Ideenläufen und Landingpages

MVP-Vereinfachung:
- DataStore ist Pflicht
- Room kann zunächst optional sein, wenn Backend zuverlässig ist

### Sicherheit

- Auth Token nicht in normalem SharedPreferences speichern
- Android Keystore / EncryptedSharedPreferences oder Security Crypto nutzen
- keine LLM/API Keys in der App
- ausschließlich HTTPS

---

## 4. Android-Projektstruktur

Empfohlene Struktur:

app/src/main/java/com/ideaforge/app/
  MainActivity.kt
  IdeaForgeApp.kt

  core/
    navigation/
      AppNavGraph.kt
      Routes.kt
    network/
      ApiClient.kt
      AuthInterceptor.kt
      NetworkResult.kt
    datastore/
      AppDataStore.kt
      TokenStore.kt
    ui/
      theme/
        Color.kt
        Theme.kt
        Type.kt
      components/
        PrimaryButton.kt
        LoadingState.kt
        ErrorState.kt
        ScoreBadge.kt
        IdeaCard.kt
        SectionCard.kt
    util/
      Validators.kt
      DateFormatters.kt

  data/
    remote/
      dto/
        AuthDtos.kt
        ProfileDtos.kt
        IdeaDtos.kt
        ProductBriefDtos.kt
        LandingPageDtos.kt
        ValidationDtos.kt
      api/
        AuthApi.kt
        UserApi.kt
        IdeaApi.kt
        ProductBriefApi.kt
        LandingPageApi.kt
        ValidationApi.kt
    repository/
      AuthRepositoryImpl.kt
      UserRepositoryImpl.kt
      IdeaRepositoryImpl.kt
      ProductBriefRepositoryImpl.kt
      LandingPageRepositoryImpl.kt
      ValidationRepositoryImpl.kt
    local/
      entity/
      dao/
      AppDatabase.kt

  domain/
    model/
      User.kt
      UserProfile.kt
      IdeaRun.kt
      IdeaCandidate.kt
      ProductBrief.kt
      LandingPage.kt
      Metrics.kt
      ValidationReport.kt
    repository/
      AuthRepository.kt
      UserRepository.kt
      IdeaRepository.kt
      ProductBriefRepository.kt
      LandingPageRepository.kt
      ValidationRepository.kt
    usecase/
      LoginUseCase.kt
      RegisterUseCase.kt
      SaveProfileUseCase.kt
      StartIdeaRunUseCase.kt
      SelectIdeaUseCase.kt
      GenerateProductBriefUseCase.kt
      GenerateLandingPageUseCase.kt
      PublishLandingPageUseCase.kt
      LoadMetricsUseCase.kt

  presentation/
    auth/
      LoginScreen.kt
      RegisterScreen.kt
      AuthViewModel.kt
      AuthUiState.kt
    onboarding/
      OnboardingInterestsScreen.kt
      OnboardingSkillsScreen.kt
      OnboardingGoalScreen.kt
      OnboardingViewModel.kt
      OnboardingUiState.kt
    dashboard/
      DashboardScreen.kt
      DashboardViewModel.kt
      DashboardUiState.kt
    ideaRun/
      NewIdeaRunScreen.kt
      IdeaRunViewModel.kt
      IdeaRunUiState.kt
    ideas/
      IdeaListScreen.kt
      IdeaDetailScreen.kt
      IdeasViewModel.kt
      IdeasUiState.kt
    productBrief/
      ProductBriefScreen.kt
      ProductBriefViewModel.kt
      ProductBriefUiState.kt
    landingPage/
      LandingPageEditorScreen.kt
      LandingPagePreviewScreen.kt
      PublishLandingPageScreen.kt
      LandingPageViewModel.kt
      LandingPageUiState.kt
    validation/
      ValidationDashboardScreen.kt
      ValidationViewModel.kt
      ValidationUiState.kt
    settings/
      SettingsScreen.kt
      SettingsViewModel.kt

---

## 5. Navigation Graph

### 5.1 Haupt-Routen

Routes:

- splash
- login
- register
- onboarding_interests
- onboarding_skills
- onboarding_goal
- dashboard
- new_idea_run
- idea_list/{ideaRunId}
- idea_detail/{ideaId}
- product_brief/{ideaId}
- landing_page_editor/{ideaId}
- landing_page_preview/{landingPageId}
- publish_landing_page/{landingPageId}
- validation_dashboard/{landingPageId}
- settings

### 5.2 Startlogik

Beim App-Start:

1. Token vorhanden?
   - nein → login
   - ja → GET /me
2. Profil vollständig?
   - nein → onboarding_interests
   - ja → dashboard

### 5.3 Navigation Flow MVP

login/register
→ onboarding_interests
→ onboarding_skills
→ onboarding_goal
→ dashboard
→ new_idea_run
→ idea_list
→ idea_detail
→ product_brief
→ landing_page_editor
→ landing_page_preview
→ publish_landing_page
→ validation_dashboard

---

## 6. Screen-Spezifikation MVP

## 6.1 Splash Screen

Zweck:
- Token prüfen
- Nutzerstatus laden
- Route bestimmen

UI:
- App-Logo
- kurzer Ladeindikator

Logik:
- Token aus TokenStore lesen
- wenn vorhanden: GET /me
- wenn Fehler 401: Token löschen, zu Login

Akzeptanzkriterien:
- eingeloggter Nutzer landet im Dashboard oder Onboarding
- ausgeloggter Nutzer landet im Login

---

## 6.2 Login Screen

Zweck:
Nutzer meldet sich an.

UI-Elemente:
- E-Mail-Feld
- Passwort-Feld
- Login Button
- Link zu Registrierung
- Fehlertext
- Loading State

API:
- POST /auth/login

Validierung:
- E-Mail nicht leer und gültig
- Passwort nicht leer

Akzeptanzkriterien:
- gültiger Login speichert Token
- ungültiger Login zeigt verständliche Fehlermeldung

---

## 6.3 Register Screen

Zweck:
Nutzer erstellt Konto.

UI-Elemente:
- Name optional
- E-Mail
- Passwort
- Passwort bestätigen
- Register Button
- Link zu Login

API:
- POST /auth/register

Validierung:
- E-Mail gültig
- Passwort mindestens 8 Zeichen
- Passwörter stimmen überein

---

## 6.4 Onboarding: Interessen

Zweck:
Kontext für Ideengenerierung sammeln.

UI:
- Multi-Select Chips
- Kategorien:
  - KI
  - Produktivität
  - Fitness
  - Gesundheit
  - Bildung
  - Finanzen
  - Creator Tools
  - B2B SaaS
  - lokale Services
  - Social Apps
  - Utilities
  - Nachhaltigkeit

Akzeptanzkriterium:
- mindestens 2 Interessen auswählen

---

## 6.5 Onboarding: Fähigkeiten

Zweck:
Ideen an Fähigkeiten des Nutzers anpassen.

UI:
- Multi-Select Chips:
  - Android-Entwicklung
  - Webentwicklung
  - Backend
  - Design
  - Marketing
  - Sales
  - No-Code
  - Datenanalyse
  - KI/ML
  - Business/Strategie

Akzeptanzkriterium:
- mindestens 1 Fähigkeit auswählen

---

## 6.6 Onboarding: Ziel und Präferenzen

Zweck:
MVP-Ideenqualität verbessern.

UI:
- Zielauswahl:
  - Nebenprojekt
  - Startup-Idee
  - Agentur/Kundenprojekt
  - Lernprojekt
  - Recherche
- Marktpräferenz:
  - B2C
  - B2B
  - beides
  - egal
- Komplexität:
  - niedrig
  - mittel
  - hoch
- Monetarisierung:
  - Subscription
  - Freemium
  - Einmalkauf
  - Werbung
  - Affiliate
  - unklar

API:
- PUT /me/profile

---

## 6.7 Dashboard Screen

Zweck:
Startpunkt nach Login.

UI:
- Begrüßung
- CTA: Neuer Ideenlauf
- Liste letzter Ideenläufe
- Schnellzugriff auf veröffentlichte Landingpages
- Karten:
  - Anzahl Ideenläufe
  - gespeicherte Ideen
  - veröffentlichte Landingpages
  - Wartelisten-Anmeldungen

API:
- GET /idea-runs
- optional später: GET /dashboard/summary

MVP-Vereinfachung:
Falls kein Summary-Endpunkt existiert, Dashboard über vorhandene APIs befüllen.

---

## 6.8 New Idea Run Screen

Zweck:
Nutzer startet neue Ideengenerierung.

UI:
- Titel optional
- Zusatzkontext Textfeld
- Zusammenfassung Nutzerprofil
- Button: 10 Ideen generieren
- Hinweis: Scores sind Hypothesen

API:
- POST /idea-runs

Loading UX:
- Fortschrittstext:
  - Marktannahmen analysieren
  - Ideen generieren
  - Scores berechnen
  - Ergebnisse speichern

Akzeptanzkriterium:
- nach Erfolg Navigation zu idea_list/{ideaRunId}

---

## 6.9 Idea List Screen

Zweck:
10 generierte Ideen vergleichen.

UI:
- Top Bar mit Ideenlauf-Titel
- Sortierung nach Score
- Idea Cards mit:
  - Titel
  - Kurzbeschreibung
  - Zielgruppe
  - Score Badge
  - Risiko-Hinweis
  - Favoriten-Icon
- Button pro Karte: Details

API:
- GET /idea-runs/{id}
- PATCH /ideas/{id} für Favoriten/Status

Leere/Fehlerzustände:
- Ideenlauf fehlgeschlagen
- keine Ideen vorhanden
- Netzwerkfehler

---

## 6.10 Idea Detail Screen

Zweck:
Eine Idee genau prüfen.

UI:
- Titel
- Score groß
- Beschreibung
- Zielgruppe
- Problem
- Lösung
- Monetarisierung
- Teilscore-Aufschlüsselung
- Score-Begründung
- wichtigste Annahme
- größtes Risiko
- Unsicherheitsgrad
- Risiken/Tags
- Buttons:
  - Favorisieren
  - Ausblenden
  - Diese Idee planen

API:
- GET /ideas/{id}
- PATCH /ideas/{id}

Akzeptanzkriterium:
- “Diese Idee planen” markiert Idee als selected und navigiert zu ProductBriefScreen

---

## 6.11 Product Brief Screen

Zweck:
Produktkonzept erzeugen und prüfen.

UI-Zustände:
1. noch nicht generiert:
   - Button: Produktbrief erzeugen
2. loading:
   - Agent arbeitet
3. generiert:
   - Produktname
   - Zielgruppe
   - Kernproblem
   - Nutzenversprechen
   - MVP Features
   - Nicht-MVP Features
   - Premium Features
   - Monetarisierung
   - Differenzierung
   - Validierungshypothese
   - Risiken
   - Button: Landingpage erstellen

API:
- POST /ideas/{id}/product-brief
- GET /ideas/{id}/product-brief
- PATCH /product-briefs/{id}

MVP-Bearbeitung:
- Produktname
- Nutzenversprechen
- MVP Features als Textliste
- Validierungshypothese

---

## 6.12 Landing Page Editor Screen

Zweck:
Landingpage-Inhalte generieren und bearbeiten.

UI-Zustände:
1. keine Landingpage:
   - Button: Landingpage generieren
2. generiert:
   - SEO Titel
   - SEO Beschreibung
   - Headline
   - Subheadline
   - Problem
   - Lösung
   - Benefit Bullets
   - FAQ
   - CTA Text
   - Template-Auswahl, falls mehr als eins vorhanden
   - Button: Preview öffnen

API:
- POST /ideas/{id}/landing-page
- GET /landing-pages/{id}
- PATCH /landing-pages/{id}

MVP-Bearbeitung:
- Headline
- Subheadline
- CTA
- FAQ optional später

---

## 6.13 Landing Page Preview Screen

Zweck:
Nutzer prüft Landingpage vor Veröffentlichung.

UI:
- WebView mit Preview-URL
- Button: Inhalte bearbeiten
- Button: Veröffentlichung vorbereiten
- Warnhinweis:
  - Prüfe Aussagen, Datenschutz und Impressum vor Veröffentlichung.

API:
- GET /landing-pages/{id}/preview

Akzeptanzkriterium:
- keine Veröffentlichung ohne explizite Nutzeraktion

---

## 6.14 Publish Landing Page Screen

Zweck:
finale Freigabe.

UI:
- Slug-Anzeige
- öffentliche URL-Vorschau
- Checkliste:
  - Texte geprüft
  - keine falschen Versprechen
  - Datenschutz-Hinweis vorhanden
  - Wartelisten-Consent aktiv
- Button: Jetzt veröffentlichen

API:
- POST /landing-pages/{id}/publish

Nach Erfolg:
- veröffentlichte URL anzeigen
- Button: Link kopieren
- Button: Validierungsdashboard öffnen

---

## 6.15 Validation Dashboard Screen

Zweck:
Nachfrage bewerten.

UI:
- Landingpage-Titel
- öffentliche URL
- Besucher
- CTA Klicks
- Signups
- Conversion Rate
- Signal Badge:
  - insufficient data
  - weak
  - medium
  - strong
- Button: Validierungsreport erstellen
- KI-Empfehlung
- nächste Schritte

API:
- GET /landing-pages/{id}/metrics
- POST /landing-pages/{id}/validation-report
- GET /landing-pages/{id}/validation-report

Akzeptanzkriterium:
- Nutzer sieht Zahlen auch ohne KI-Report

---

## 6.16 Settings Screen

MVP-Funktionen:
- Profil anzeigen
- Profil bearbeiten
- Logout
- App-Version

Später:
- Account löschen
- Datenexport
- Billing
- API-/Kostenlimits

---

## 7. UI-Komponenten

Wiederverwendbare Komponenten:

### PrimaryButton
- einheitlicher Button-Stil
- Loading-Zustand
- disabled-Zustand

### ScoreBadge
- zeigt Score 1–100
- Farben:
  - 0–49 rot/grau
  - 50–74 gelb/orange
  - 75–100 grün

### IdeaCard
- Titel
- Kurzbeschreibung
- ScoreBadge
- Zielgruppe
- Favorit

### SectionCard
- für Produktbrief- und Landingpage-Abschnitte

### ErrorState
- Fehlermeldung
- Retry Button

### LoadingState
- Text + Progress Indicator

### EmptyState
- Illustration/Text + CTA

---

## 8. UI-State-Modelle

### AuthUiState

```kotlin
data class AuthUiState(
    val email: String = "",
    val password: String = "",
    val name: String = "",
    val isLoading: Boolean = false,
    val errorMessage: String? = null,
    val isAuthenticated: Boolean = false
)
```

### OnboardingUiState

```kotlin
data class OnboardingUiState(
    val selectedInterests: Set<String> = emptySet(),
    val selectedSkills: Set<String> = emptySet(),
    val targetGoal: String? = null,
    val marketPreference: String = "any",
    val complexityPreference: String = "medium",
    val monetizationPreference: String = "unknown",
    val isSaving: Boolean = false,
    val errorMessage: String? = null
)
```

### IdeaRunUiState

```kotlin
data class IdeaRunUiState(
    val title: String = "",
    val additionalContext: String = "",
    val isGenerating: Boolean = false,
    val progressMessage: String? = null,
    val createdIdeaRunId: String? = null,
    val errorMessage: String? = null
)
```

### IdeasUiState

```kotlin
data class IdeasUiState(
    val isLoading: Boolean = false,
    val ideas: List<IdeaCandidate> = emptyList(),
    val selectedIdea: IdeaCandidate? = null,
    val sortMode: IdeaSortMode = IdeaSortMode.ScoreDesc,
    val errorMessage: String? = null
)
```

### ProductBriefUiState

```kotlin
data class ProductBriefUiState(
    val isLoading: Boolean = false,
    val isGenerating: Boolean = false,
    val productBrief: ProductBrief? = null,
    val errorMessage: String? = null
)
```

### LandingPageUiState

```kotlin
data class LandingPageUiState(
    val isLoading: Boolean = false,
    val isGenerating: Boolean = false,
    val landingPage: LandingPage? = null,
    val previewUrl: String? = null,
    val publishedUrl: String? = null,
    val errorMessage: String? = null
)
```

### ValidationUiState

```kotlin
data class ValidationUiState(
    val isLoading: Boolean = false,
    val metrics: Metrics? = null,
    val report: ValidationReport? = null,
    val errorMessage: String? = null
)
```

---

## 9. Domain Models MVP

### User

```kotlin
data class User(
    val id: String,
    val email: String,
    val name: String?
)
```

### UserProfile

```kotlin
data class UserProfile(
    val interests: List<String>,
    val skills: List<String>,
    val targetGoal: String,
    val marketPreference: String,
    val complexityPreference: String,
    val monetizationPreference: String,
    val excludedMarkets: List<String> = emptyList(),
    val preferredLanguage: String = "de"
)
```

### IdeaCandidate

```kotlin
data class IdeaCandidate(
    val id: String,
    val title: String,
    val shortDescription: String,
    val targetAudience: String,
    val problem: String,
    val solution: String,
    val monetizationModel: List<String>,
    val demandScore: Int,
    val painScore: Int,
    val monetizationScore: Int,
    val competitionScore: Int,
    val feasibilityScore: Int,
    val differentiationScore: Int,
    val growthScore: Int,
    val totalScore: Int,
    val scoreReasoning: String,
    val keyAssumption: String?,
    val biggestRisk: String?,
    val uncertaintyLevel: String,
    val risks: List<String>,
    val tags: List<String>,
    val status: String,
    val isFavorite: Boolean
)
```

### ProductBrief

```kotlin
data class ProductBrief(
    val id: String,
    val productName: String,
    val targetAudience: String,
    val coreProblem: String,
    val valueProposition: String,
    val mvpFeatures: List<FeatureItem>,
    val nonMvpFeatures: List<String>,
    val premiumFeatures: List<String>,
    val monetizationModel: List<String>,
    val differentiation: String?,
    val validationHypothesis: String,
    val risks: List<String>
)
```

### LandingPage

```kotlin
data class LandingPage(
    val id: String,
    val slug: String,
    val status: String,
    val templateName: String,
    val seoTitle: String,
    val seoDescription: String,
    val headline: String,
    val subheadline: String,
    val problemSection: String,
    val solutionSection: String,
    val benefitBullets: List<String>,
    val audienceSection: String?,
    val ctaText: String,
    val faq: List<FaqItem>,
    val publishedUrl: String?
)
```

---

## 10. Repository-Verantwortlichkeiten

### AuthRepository

Methoden:
- register(name, email, password)
- login(email, password)
- logout()
- observeToken()

### UserRepository

Methoden:
- getMe()
- saveProfile(profile)
- getProfile()

### IdeaRepository

Methoden:
- startIdeaRun(title, additionalContext)
- getIdeaRuns()
- getIdeaRun(id)
- getIdea(id)
- updateIdea(id, status, isFavorite, priority)

### ProductBriefRepository

Methoden:
- generateProductBrief(ideaId)
- getProductBrief(ideaId)
- updateProductBrief(productBrief)

### LandingPageRepository

Methoden:
- generateLandingPage(ideaId)
- getLandingPage(id)
- updateLandingPage(landingPage)
- publishLandingPage(id)
- getPreviewUrl(id)

### ValidationRepository

Methoden:
- getMetrics(landingPageId)
- generateValidationReport(landingPageId)
- getValidationReport(landingPageId)

---

## 11. API Client Struktur

### AuthInterceptor

Aufgabe:
- Token aus TokenStore laden
- Authorization Header setzen:
  Authorization: Bearer {token}

### Fehlerbehandlung

NetworkResult:

```kotlin
sealed class NetworkResult<out T> {
    data class Success<T>(val data: T) : NetworkResult<T>()
    data class Error(val message: String, val code: Int? = null) : NetworkResult<Nothing>()
    data object Loading : NetworkResult<Nothing>()
}
```

MVP-Regeln:
- 401 → Token löschen und zu Login navigieren
- 429 → “Limit erreicht, bitte später erneut versuchen”
- 500 → “Serverfehler, bitte erneut versuchen”
- Netzwerkfehler → Retry anbieten

---

## 12. Lokale Persistenz

### DataStore Pflicht

Gespeichert:
- access_token
- onboarding_completed
- last_user_id
- preferred_theme optional

### Room optional im MVP

Wenn verwendet, cache:
- IdeaRunEntity
- IdeaCandidateEntity
- LandingPageEntity

Empfehlung:
Für die erste baubare Version ohne Room starten, damit Scope kleiner bleibt. Später Room hinzufügen, wenn Offline-/Cache-Erfahrung wichtig wird.

---

## 13. Designrichtung MVP

Stil:
- modern
- ruhig
- produktiv
- AI/Startup-orientiert
- nicht verspielt

Farben:
- dunkles Blau / Slate als Basis
- Akzent: Violett oder Cyan
- Score-Farben: Rot/Gelb/Grün

Material 3:
- Cards
- Chips
- Buttons
- TopAppBar
- NavigationBar optional später

MVP-Navigation:
- vorerst Stack-Navigation ohne Bottom Nav
- Dashboard als zentraler Hub

---

## 14. Empty, Loading und Error States

Pflicht für alle Screens:

### Loading
- sichtbarer Progress Indicator
- verständlicher Statussatz

### Error
- Fehler in normaler Sprache
- Retry-Button, wenn sinnvoll

### Empty
- kurzer Erklärungstext
- CTA zur nächsten sinnvollen Aktion

Beispiel Ideenliste leer:
“Für diesen Lauf wurden keine Ideen gefunden. Starte einen neuen Ideenlauf oder passe dein Profil an.”

---

## 15. Analytics in der Android-App

MVP-intern optional, aber empfehlenswert:

Events:
- app_opened
- onboarding_completed
- idea_run_started
- idea_run_completed
- idea_selected
- product_brief_generated
- landing_page_generated
- landing_page_published
- validation_report_created

Datenschutz:
- kein invasives Tracking
- keine sensiblen Prompt-Inhalte in Analytics
- Nutzer-ID nur pseudonymisiert

---

## 16. Android-Sicherheitsanforderungen

Pflicht:
- keine LLM Provider Keys im Client
- alle Agentenanfragen über Backend
- HTTPS erzwingen
- Token sicher speichern
- Debug HTTP Logging in Release deaktivieren
- Eingaben validieren
- WebView nur für eigene Preview-/Landingpage-URLs nutzen
- keine beliebigen externen URLs in der WebView öffnen

WebView-Regeln:
- JavaScript nur aktivieren, wenn nötig
- file access deaktivieren
- Dom storage nur wenn nötig
- externe Links im Browser öffnen

---

## 17. Implementierungsreihenfolge Android

### Phase 1: Projektbasis

1. Android Studio Projekt anlegen
2. Kotlin + Compose aktivieren
3. Material 3 Theme einrichten
4. Navigation Compose einrichten
5. Basis-Routen erstellen
6. Dummy-Screens für alle MVP-Screens erstellen

### Phase 2: Core Infrastructure

1. Retrofit/Ktor Client einrichten
2. TokenStore mit DataStore erstellen
3. AuthInterceptor erstellen
4. NetworkResult/ErrorMapper erstellen
5. Environment Config für API Base URL erstellen

### Phase 3: Auth und Onboarding

1. Login Screen bauen
2. Register Screen bauen
3. AuthViewModel implementieren
4. Token speichern
5. GET /me integrieren
6. Onboarding Screens bauen
7. PUT /me/profile integrieren
8. Start-Routing abhängig von Profilstatus

### Phase 4: Ideenlauf

1. NewIdeaRunScreen bauen
2. StartIdeaRunUseCase implementieren
3. POST /idea-runs integrieren
4. Loading UX implementieren
5. Navigation zu IdeaListScreen

### Phase 5: Ideenliste und Detail

1. IdeaCard bauen
2. ScoreBadge bauen
3. IdeaListScreen bauen
4. GET /idea-runs/{id} integrieren
5. IdeaDetailScreen bauen
6. PATCH /ideas/{id} integrieren
7. Favorisieren und Select implementieren

### Phase 6: Produktbrief

1. ProductBriefScreen bauen
2. POST /ideas/{id}/product-brief integrieren
3. GET /ideas/{id}/product-brief integrieren
4. einfache Bearbeitung ausgewählter Felder
5. Navigation zu LandingPageEditor

### Phase 7: Landingpage

1. LandingPageEditorScreen bauen
2. POST /ideas/{id}/landing-page integrieren
3. PATCH /landing-pages/{id} integrieren
4. PreviewScreen mit WebView bauen
5. PublishLandingPageScreen bauen
6. POST /landing-pages/{id}/publish integrieren
7. Link kopieren implementieren

### Phase 8: Validierung

1. ValidationDashboardScreen bauen
2. GET /landing-pages/{id}/metrics integrieren
3. POST /landing-pages/{id}/validation-report integrieren
4. SignalBadge bauen
5. Report anzeigen

### Phase 9: Stabilisierung

1. Fehlerzustände vereinheitlichen
2. Loading States verbessern
3. Formvalidierung verbessern
4. Release Build testen
5. Basis UI polish
6. Beta APK bauen

---

## 18. Android-Akzeptanzkriterien

Der Android-MVP ist fertig, wenn:

1. Nutzer kann sich registrieren und einloggen.
2. Token bleibt nach App-Neustart erhalten.
3. Nutzer kann Onboarding abschließen.
4. Nutzer kann Ideenlauf starten.
5. App zeigt mindestens 10 Ideen aus dem Backend.
6. Nutzer kann Ideendetails ansehen.
7. Nutzer kann Idee auswählen.
8. Nutzer kann Produktbrief generieren.
9. Nutzer kann Landingpage generieren.
10. Nutzer kann Landingpage-Preview ansehen.
11. Nutzer kann Landingpage veröffentlichen.
12. Nutzer sieht öffentliche URL.
13. Nutzer sieht Metriken und Validierungsreport.
14. 401-Fehler führen sauber zurück zum Login.
15. Netzwerkfehler zeigen verständliche Fehlermeldungen.

---

## 19. Wichtige Vereinfachungen für den MVP

Um schnell zu starten:

- kein Bottom-Navigation-System nötig
- kein Offline-Modus nötig
- Room zunächst optional
- nur ein Landingpage-Template nötig
- nur eine Idee pro Ideenlauf weiterführen
- keine Push Notifications
- keine In-App-Käufe
- keine Team-Funktionen
- keine komplexen Animationen

---

## 20. Offene Android-Entscheidungen

1. Retrofit oder Ktor Client?
   Empfehlung: Retrofit für schnelle, bekannte API-Integration.

2. Room direkt einbauen oder später?
   Empfehlung: später, zunächst Backend als Source of Truth.

3. WebView Preview oder externer Browser?
   Empfehlung: WebView Preview für bessere UX, veröffentlichte URL zusätzlich im Browser öffnbar.

4. Single Activity?
   Empfehlung: Ja, Single Activity mit Navigation Compose.

5. Dependency Injection?
   Empfehlung: Hilt verwenden, wenn direkt sauber gestartet wird. Für einen sehr schnellen Prototyp kann man manuell verdrahten, aber Hilt ist langfristig besser.

---

## 21. Empfohlene Dependencies

Gradle Dependencies MVP:

- androidx.core:core-ktx
- androidx.activity:activity-compose
- androidx.compose.ui:ui
- androidx.compose.material3:material3
- androidx.navigation:navigation-compose
- androidx.lifecycle:lifecycle-viewmodel-compose
- androidx.lifecycle:lifecycle-runtime-compose
- kotlinx-coroutines-android
- androidx.datastore:datastore-preferences
- retrofit2:retrofit
- retrofit2:converter-kotlinx-serialization oder converter-moshi
- okhttp3:logging-interceptor debug only
- dagger-hilt-android optional/empfohlen
- androidx.hilt:hilt-navigation-compose optional/empfohlen
- androidx.webkit:webkit für WebView-Sicherheit/Kompatibilität optional

---

## 22. Definition of Done für Schritt 3

Schritt 3 ist abgeschlossen, wenn:

- Android-Stack definiert ist
- Projektstruktur definiert ist
- Navigation Graph definiert ist
- alle MVP-Screens beschrieben sind
- UI-State-Modelle beschrieben sind
- Domain Models beschrieben sind
- Repository-Aufgaben beschrieben sind
- Sicherheitsanforderungen beschrieben sind
- Android-Implementierungsreihenfolge klar ist

Status dieses Dokuments: erfüllt.
