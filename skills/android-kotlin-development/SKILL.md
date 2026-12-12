---
name: android-kotlin-development
description: Build and debug native Android apps in Kotlin with Jetpack Compose, covering project setup with Gradle version catalogs, Compose UI, state and recomposition, ViewModel and lifecycle, coroutines and Flow, navigation, dependency injection with Hilt, networking with Retrofit or Ktor, local data with Room and DataStore, permissions, background work with WorkManager, accessibility, testing, performance, and Play Store release requirements (target SDK, App Bundles, signing, Data safety). Use when someone is writing an Android app in Kotlin, has a Compose or coroutine bug, or is preparing a Play Store release.
---

# Android Kotlin Development

## 1. Context

Android Studio and AGP versions, Kotlin version, `minSdk`/`targetSdk`/`compileSdk`, Compose or Views (XML), architecture already used (MVVM, MVI), DI (Hilt, Koin, manual), and the full stack trace or Logcat output. Follow the project's existing patterns and the official architecture guidance (UI layer → ViewModel → repositories → data sources).

## 2. Compose UI and state

```kotlin
@Composable
fun ItemsScreen(viewModel: ItemsViewModel = hiltViewModel()) {
    val state by viewModel.uiState.collectAsStateWithLifecycle()
    when (val s = state) {
        is ItemsUiState.Loading -> Box(Modifier.fillMaxSize(), contentAlignment = Alignment.Center) { CircularProgressIndicator() }
        is ItemsUiState.Error -> ErrorMessage(s.message, onRetry = viewModel::refresh)
        is ItemsUiState.Success -> LazyColumn {
            items(s.items, key = { it.id }) { item ->
                ListItem(headlineContent = { Text(item.name) }, modifier = Modifier.clickable { viewModel.onSelect(item.id) })
            }
        }
    }
}

sealed interface ItemsUiState {
    data object Loading : ItemsUiState
    data class Error(val message: String) : ItemsUiState
    data class Success(val items: List<Item>) : ItemsUiState
}
```
Dependencies: `hiltViewModel()` comes from `androidx.hilt:hilt-lifecycle-viewmodel-compose` in Hilt 1.3+ (the `hilt-navigation-compose` location is deprecated); `collectAsStateWithLifecycle` needs `lifecycle-runtime-compose`; Hilt needs its Gradle plugin and KSP. State hoisting (stateless composables taking state and callbacks), `remember`/`rememberSaveable` for local UI state, keys in lazy lists, `derivedStateOf` for expensive derived values, side effects with `LaunchedEffect`/`DisposableEffect` keyed correctly. Unstable parameters cause extra recompositions: prefer immutable data classes and stable collections (strong skipping mode reduces this concern in recent Compose compiler versions).

## 3. ViewModel, coroutines and Flow

```kotlin
@HiltViewModel
class ItemsViewModel @Inject constructor(private val repo: ItemsRepository) : ViewModel() {
    private val _uiState = MutableStateFlow<ItemsUiState>(ItemsUiState.Loading)
    val uiState: StateFlow<ItemsUiState> = _uiState.asStateFlow()

    init { refresh() }

    fun refresh() {
        viewModelScope.launch {
            _uiState.value = ItemsUiState.Loading
            _uiState.value = try {
                ItemsUiState.Success(repo.getItems())
            } catch (e: IOException) {
                ItemsUiState.Error("Couldn't load items. Check your connection.")
            } catch (e: HttpException) {          // Retrofit: non-2xx responses
                ItemsUiState.Error("Server error (${e.code()}).")
            }
        }
    }
    fun onSelect(id: Long) { /* navigate or update state */ }
}
```
Use `viewModelScope`/`lifecycleScope` (never `GlobalScope`), main-safe suspend functions with `withContext(Dispatchers.IO)` in the data layer, `collectAsStateWithLifecycle` in Compose, `stateIn(viewModelScope, SharingStarted.WhileSubscribed(5_000), initial)` to expose flows, and don't catch `CancellationException` broadly (rethrow it).

## 4. Data and networking

Retrofit + OkHttp (or Ktor client) with kotlinx.serialization/Moshi; Room for structured local data (DAOs returning `Flow`, migrations for schema changes, exported schemas); DataStore for preferences (replaces SharedPreferences); a repository combining network and cache (offline-first where useful). Never store secrets or API keys in the app expecting them to stay secret; use a backend.

## 5. Navigation, DI, background work

Navigation 3 for new Compose apps (you own the back stack; verify it's stable for your setup) or Navigation Compose 2.8+ with `@Serializable` routes in existing projects, Hilt for DI (`@HiltAndroidApp`, `@AndroidEntryPoint`, modules with `@Provides`/`@Binds`), WorkManager for deferrable guaranteed work (sync, uploads) with constraints; foreground services only for user-visible ongoing tasks with the required foreground service type declared.

## 6. Permissions and privacy

Request runtime permissions in context with a rationale (`rememberLauncherForActivityResult(RequestPermission())`), handle denial gracefully, use the Photo Picker instead of broad storage permissions, notification permission on Android 13+, and the minimum location precision needed.

## 7. Quality

Accessibility (content descriptions, touch targets ≥ 48dp, TalkBack testing, sufficient contrast), edge-to-edge layouts with insets (enforced when targeting SDK 35; from SDK 36 the opt-out is no longer honoured), dark theme and Material 3. Testing: JUnit + coroutine test (`runTest`), Turbine for flows, Compose UI tests (`createComposeRule`), Robolectric or instrumented tests. Performance: Baseline Profiles, R8 minification, Android Studio profilers, avoid work on the main thread (StrictMode in debug).

## 8. Release

App Bundles (AAB) are required for new Play apps; Play App Signing with an upload key (back it up; never commit keystores); `targetSdk` must meet Google Play's annual requirement (API 36 for new apps and updates from Aug 31, 2026; verify the current deadline); versionCode increments; Data safety form and privacy policy matching real data collection (including SDKs); staged rollouts and pre-launch reports; closed testing for new personal developer accounts (12 opted-in testers for 14 continuous days before production access; verify current rules).

## Output

Kotlin code following the project's architecture (Compose UI, ViewModel with StateFlow, repository), Gradle dependency entries (version catalog format if used), tests, and release checklist items relevant to the change.
