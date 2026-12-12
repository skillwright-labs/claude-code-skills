---
name: ios-swiftui-development
description: Build and debug iOS apps with Swift and SwiftUI. Covers project structure, state with @State/@Binding/@Observable, navigation, async/await networking, SwiftData persistence, common compiler and runtime errors, previews, testing, and App Store submission. Use when the user is writing an iOS, iPadOS or SwiftUI app, hits a Swift/Xcode error, or is preparing an App Store release.
---

# iOS & SwiftUI Development

## Before coding

Check the deployment target (minimum iOS version) and Xcode/Swift version. Many APIs below need iOS 17+ (`@Observable`, SwiftData). `#Preview` needs Xcode 15+ but works with older deployment targets. Fall back to `ObservableObject`/`@Published`/`@StateObject` and Core Data for older targets. Follow the project's existing architecture rather than imposing a new one.

## State: pick the right wrapper

| Need | iOS 17+ | Older |
|---|---|---|
| Value owned by this view | `@State` | `@State` |
| Child edits parent's value | `@Binding` | `@Binding` |
| Reference-type model owned by the view | `@State var model = Model()` with `@Observable class Model` | `@StateObject` |
| Model passed in | plain `let`/`var` (use `@Bindable` to create bindings) | `@ObservedObject` |
| App-wide shared model | `.environment(model)` + `@Environment(Model.self)` | `.environmentObject` + `@EnvironmentObject` |

Keep views small; move logic into models. Mark UI-facing models `@MainActor`.

## Navigation

Use `NavigationStack` with value-based `navigationDestination(for:)` and a path array for programmatic navigation (`NavigationView` is deprecated). Use `.sheet(item:)` for modals driven by optional state.

## Networking

```swift
struct Post: Decodable, Identifiable { let id: Int; let title: String }

func loadPosts() async throws -> [Post] {
    let (data, response) = try await URLSession.shared.data(from: URL(string: "https://example.com/posts")!)
    guard let http = response as? HTTPURLResponse, (200..<300).contains(http.statusCode) else { throw URLError(.badServerResponse) }
    return try JSONDecoder().decode([Post].self, from: data)
}
```
Call from `.task { }` on the view (cancelled automatically when the view disappears). Show loading, error and empty states. Never put API secrets in the app bundle; they can be extracted.

## Persistence

SwiftData (iOS 17+): `@Model` classes, `.modelContainer(for:)` on the app, `@Query` in views, `modelContext.insert/delete`. SwiftData `ModelContext` and model objects aren't `Sendable`: for background work, use a `@ModelActor` actor with its own context and pass `PersistentIdentifier`s between contexts, not model objects. Small preferences: `@AppStorage`. Secrets and tokens: the Keychain, never `UserDefaults`.

## Common errors

- **"The compiler is unable to type-check this expression in reasonable time"**: split the view body into smaller subviews or computed properties; add explicit types.
- **"Publishing changes from background threads is not allowed"** / main-actor warnings: update UI state on the main actor (`@MainActor` model, or `await MainActor.run { }`).
- **Swift 6 strict concurrency "Sendable" errors**: first check the target's *Default Actor Isolation* build setting (new Xcode 26 projects default to MainActor), since it changes which errors appear. Then make types `Sendable` where truly safe, isolate to an actor, or keep work on `@MainActor`. Don't silence with `@unchecked Sendable` without explaining why it's safe.
- **View not updating**: the state isn't observed (wrong wrapper, a copied struct, or a non-`@Observable` class).
- **List performance**: stable `id`s; avoid heavy work in `body`.
- **Crash on force unwrap (`!`)**: replace with `guard let`/`if let` and handle the nil case.

## Testing and previews

`#Preview { ContentView() }` with sample data. Unit tests with Swift Testing (`import Testing`, `@Test`, `#expect`) on Xcode 16+, or XCTest. Test models and logic; keep UI tests to critical flows.

## Building from the command line

```bash
xcodebuild -workspace MyApp.xcworkspace -scheme MyApp -destination 'platform=iOS Simulator,name=<device>' test
```
Use `-project MyApp.xcodeproj` if there's no workspace. Pick `<device>` from `xcrun simctl list devices available`; simulator names change with each Xcode release. (`test` also builds.)

## App Store release checklist

Bundle ID and signing (automatic signing with the team), version and build number bumped, app icon, launch screen, usage-description strings in Info.plist for every permission (camera, location, photos…), privacy manifest (`PrivacyInfo.xcprivacy`) and App Store privacy "nutrition label" answers, account deletion inside the app if users can create accounts, test on a real device, archive → upload via Xcode Organizer → TestFlight → submit. Build with the Xcode/SDK version Apple currently requires for uploads. Check the current App Review Guidelines: digital goods generally require in-app purchase, but payment rules differ by storefront (for example, US-storefront apps may now link out to external payment).
