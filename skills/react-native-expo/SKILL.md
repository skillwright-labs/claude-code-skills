---
name: react-native-expo
description: Build iOS and Android apps with React Native and Expo, covering project setup, Expo Router navigation, styling, state and data fetching, native modules and config plugins, development builds vs. Expo Go, EAS Build and Submit, OTA updates, push notifications, performance and debugging. Use when someone is building or fixing a React Native or Expo app, or wants to ship a cross-platform mobile app with JavaScript/TypeScript.
---

# React Native with Expo

## 1. Check the setup

Expo SDK version (`package.json` → `expo`), React Native version, Expo Router or React Navigation, TypeScript, whether the project uses Expo Go or development builds, and the target platforms. Always install native-dependent packages with `npx expo install <pkg>` so versions match the SDK; run `npx expo-doctor` when things break after upgrades.

## 2. Project basics

- New project: `npx create-expo-app@latest`. Run with `npx expo start`.
- **Expo Go** works only with the modules bundled in it. As soon as you need a library with custom native code or a config plugin, use a **development build** (`npx expo install expo-dev-client`, then `npx expo run:ios`/`run:android` locally, or `eas build --profile development`).
- The store version of Expo Go runs only the latest SDK; older projects need a development build or an upgrade. Recent SDKs use the New Architecture, so check libraries for compatibility.
- Configure the app in `app.json`/`app.config.ts` (name, bundle identifier/package, icons, splash, permissions with usage descriptions). With Continuous Native Generation, `ios/` and `android/` are generated (`npx expo prebuild`); change native settings through config plugins rather than hand-editing generated folders.

## 3. Navigation (Expo Router)

File-based routes in `app/`: `app/index.tsx`, `app/(tabs)/_layout.tsx` for tabs, `app/[id].tsx` for dynamic routes, `_layout.tsx` with `<Stack>` for stacks; navigate with `<Link href="/settings">` or `router.push()`; read params with `useLocalSearchParams()`. Typed routes are available when enabled.

## 4. UI

- Core components: `View`, `Text` (all text must be inside `<Text>`), `Pressable`, `TextInput`, `Image` (or `expo-image` for caching), `ScrollView` for short content, `FlatList`/`FlashList` for long lists.
- Styling with `StyleSheet.create` or a utility library (NativeWind); Flexbox defaults to `flexDirection: 'column'`.
- Safe areas with `react-native-safe-area-context`; keyboard handling with `KeyboardAvoidingView` or a keyboard library; respect platform differences (`Platform.OS`).
- Accessibility: `accessibilityLabel`, `accessibilityRole`, touch targets ≥ 44pt (iOS) / 48dp (Android), Dynamic Type/font scaling.

## 5. Data and state

TanStack Query for server data; Zustand/Context for app state; `expo-secure-store` for tokens (not AsyncStorage); `expo-sqlite` or a sync library for offline data. Handle loading/error/offline states.

## 6. Native features

Use Expo SDK modules first (camera, location, notifications, file system, haptics, image picker). Request permissions at the moment of use with a clear reason. **Push notifications** need `expo-notifications`, a development or production build (Expo Go on Android no longer supports push), a physical device for iOS (Android emulators with Google Play services work), the EAS `projectId` for `getExpoPushTokenAsync`, and APNs/FCM V1 credentials configured through EAS.

## 7. Ship with EAS

- `npm i -g eas-cli`, `eas login`, `eas build:configure`.
- `eas build --platform ios|android --profile production`, then `eas submit` to App Store Connect / Google Play. App store developer accounts are required (Apple annual fee, Google one-time fee).
- **OTA updates** (`npx expo install expo-updates`, `eas update:configure`, then `eas update --channel production --message "..."`) can ship JavaScript and asset changes without store review; native changes require a new build. Keep `runtimeVersion` policy consistent so updates only reach compatible builds, and follow store rules about not changing the app's core purpose via updates.
- Check EAS free-tier limits for builds and updates; local builds (`eas build --local` or `npx expo run`) are an alternative.

## 8. Performance and debugging

Lists: `FlatList`/`FlashList` with stable `keyExtractor`, memoized row components, avoid inline heavy work in render. Animations with Reanimated (runs on the UI thread). Debug with the Expo dev menu, React Native DevTools (press `j` in the terminal), and native logs (Xcode/Logcat) for crashes. Test release builds on real low-end devices before launch.

## Output

Code matching the project's router and styling, the exact install commands (`npx expo install ...`), whether a development build is required, and how to test it on a device.
