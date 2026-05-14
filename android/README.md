# IdeaForge AI Android

Android client for the IdeaForge AI MVP.

Stack:
- Kotlin
- Jetpack Compose
- Material 3
- Retrofit + kotlinx.serialization
- Backend default URL for emulator: `http://10.0.2.2:8000/`

Run after installing Android Studio/JDK/Android SDK:

```bash
cd android
gradle assembleDebug
```

MVP screens in `MainActivity.kt` cover:
1. Register/Login
2. Idea generation
3. Idea selection
4. Product brief generation
5. Landingpage generation/publish
6. Validation report
