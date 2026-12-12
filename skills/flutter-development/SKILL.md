---
name: flutter-development
description: Build, refactor, and debug Flutter and Dart apps for iOS, Android, web, and desktop. Use when the user is working on a Flutter app, Dart code, widgets, state management (Riverpod, Bloc, Provider), navigation (go_router), layouts and overflow errors, pubspec dependencies, platform channels, or Flutter performance, testing, and release builds.
---

# Flutter Development

Write Flutter code that compiles on the first try, follows the project's existing patterns, and doesn't fight the framework.

## 1. Read the project before changing it

- `pubspec.yaml`: Flutter/Dart SDK constraints, state management package, router, codegen (`freezed`, `json_serializable`, `riverpod_generator`, `build_runner`)
- `analysis_options.yaml`: lint rules you must satisfy
- `lib/` structure: feature-first (`lib/features/x/`) or layer-first (`lib/models`, `lib/screens`)? Follow what exists.
- Run `flutter --version` and `flutter analyze` before and after changes when you can.

**Use the state management and routing the project already uses.** Don't introduce Riverpod into a Bloc app, or `go_router` into an app using Navigator 2 directly, unless asked.

## 2. Widget rules

- Prefer **small `StatelessWidget` classes** over helper methods that return widgets (better rebuild scoping and readability).
- Use `const` constructors everywhere possible; it cuts rebuild work.
- Keep `build()` pure and cheap: no async calls, no heavy computation, no controller creation. Create controllers in `initState` and dispose them in `dispose`.
- After an `await` in a `State` method, check `if (!mounted) return;` before using `context` or `setState`. Outside a `State` (e.g. in a function that received a `BuildContext`), use `context.mounted` (Flutter 3.7+).
- Lists: use `ListView.builder`/`SliverList` for long or unbounded lists, never a `Column` of hundreds of children.
- Theme values come from `Theme.of(context)` / `ColorScheme`, not hard-coded colors, unless the project does otherwise.

## 3. Fixing layout errors (the common ones)

| Error | Usual cause | Fix |
|---|---|---|
| `RenderFlex overflowed by N pixels` | Row/Column child wider/taller than space | Wrap the flexible child in `Expanded`/`Flexible`; add `overflow: TextOverflow.ellipsis` for text; make it scrollable if content can grow |
| `Vertical viewport was given unbounded height` | ListView inside Column | Wrap ListView in `Expanded`, or use `shrinkWrap: true` + `NeverScrollableScrollPhysics` for short lists only |
| `BoxConstraints forces an infinite width` | Unbounded width child in Row (e.g. TextField) | Wrap in `Expanded` or give a width |
| `setState() called after dispose()` | Async callback after widget left the tree | `if (!mounted) return;`, cancel subscriptions/timers in `dispose` |
| `Looking up a deactivated widget's ancestor` | Using `context` after navigation/pop | Capture what you need before `await`, check `context.mounted` |

## 4. State management quick guide (when the user hasn't chosen)

- Small app or prototype: `setState` + `ValueNotifier`/`ChangeNotifier` is fine.
- Medium/large app: **Riverpod** (good testability, compile-safe) or **Bloc** (explicit events/states, popular in larger teams).
- Keep business logic out of widgets: repositories for data, notifiers/blocs for state, widgets for display.

## 5. Async, data and errors

- Model JSON with `freezed`/`json_serializable` if the project already uses codegen; run `dart run build_runner build --delete-conflicting-outputs` after editing models.
- Represent loading/error/data states explicitly (`AsyncValue` in Riverpod, sealed classes/states in Bloc). Never leave a `FutureBuilder` without an error branch. Create the future once, in `initState` or as `late final Future<T> _future = widget.api.fetch();` in the State class, never inside `build()` (it refetches on every rebuild).
- Don't swallow exceptions; show a user-facing message and log the error.

## 6. Performance

- Profile in **profile mode** (`flutter run --profile`) on a **real device** with DevTools, never in debug mode (profile mode doesn't run on simulators/emulators).
- Avoid rebuilding large subtrees: split widgets, use `const`, select only needed state (`ref.watch(provider.select(...))`, `BlocSelector`).
- Cache and size images (`cacheWidth`/`cacheHeight`), use `RepaintBoundary` for complex static parts, avoid `Opacity` animations (use `FadeTransition`).

## 7. Testing and release

- Unit tests for logic, widget tests for UI behavior (`testWidgets`, `pumpWidget`, `find`, `tester.tap`), integration tests for key flows.
- Before calling a task done: `flutter analyze` clean, `flutter test` passing, and the app builds for the target (`flutter build appbundle` for Google Play, which requires App Bundles for new apps; `flutter build apk` for direct installs; `flutter build ipa` / `web`).
- Release checklist: app icons/splash, version bump in `pubspec.yaml` (`version: x.y.z+build`), Android signing config (never commit keystores or passwords), `targetSdkVersion` meeting Google Play's current requirement, iOS signing in Xcode, a privacy manifest (`PrivacyInfo.xcprivacy`) for iOS if the app or its SDKs use required-reason APIs, permission strings (Info.plist / AndroidManifest) for every permission used, and the Play Console Data safety form (including data collected by third-party SDKs).

## 8. Platform integration

- Prefer an existing, well-maintained plugin from pub.dev (check pub points, likes, downloads, recent publish date, and compatibility with the project's Dart 3 / Flutter SDK) before writing platform channels.
- When writing a `MethodChannel`, define channel names in one place, handle `PlatformException`, and implement both iOS (Swift) and Android (Kotlin) sides.
