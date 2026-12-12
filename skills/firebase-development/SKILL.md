---
name: firebase-development
description: Build apps on Firebase safely and affordably, covering Firebase Authentication, Cloud Firestore data modelling and queries, Security Rules (the critical part), indexes, Cloud Storage rules, Cloud Functions (2nd gen) and triggers, Hosting and App Hosting, the Local Emulator Suite, App Check, Remote Config and Analytics basics, the modular JavaScript SDK and mobile SDKs, cost control (reads, listeners, budgets), and common mistakes like open rules or client-side trust. Use when someone is building on Firebase, writing Firestore rules or queries, debugging permission-denied errors, or worried about their Firebase bill.
---

# Firebase Development

## 1. Context

Platforms (web, iOS, Android, Flutter), SDK version (modular v9+ web SDK uses `import { getFirestore } from 'firebase/firestore'`), which services are used, plan (Spark free vs. Blaze pay-as-you-go: Cloud Functions require Blaze), and the exact error. The web `firebaseConfig` (API key) is not a secret: protection comes from **Security Rules**, App Check and server-side validation.

## 2. Firestore modelling

Document/collection structure designed around queries: denormalize where reads dominate, keep documents small (1 MiB limit), use subcollections for unbounded lists, avoid hotspots (monotonically increasing IDs or sequential writes to one document at high rates), and store per-user data under paths that make rules simple (`users/{uid}/...`). Queries need indexes: composite indexes for multi-field queries (the error message links to create one); define them in `firestore.indexes.json`.

## 3. Security Rules

```javascript
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    match /users/{userId}/notes/{noteId} {
      allow read, delete: if request.auth != null && request.auth.uid == userId;
      allow create: if request.auth != null && request.auth.uid == userId
                    && request.resource.data.keys().hasOnly(['title', 'body', 'createdAt'])
                    && request.resource.data.title is string
                    && request.resource.data.title.size() <= 200
                    && (!('body' in request.resource.data) || (request.resource.data.body is string && request.resource.data.body.size() <= 10000))
                    && request.resource.data.createdAt == request.time;   // client must send serverTimestamp()
      allow update: if request.auth != null && request.auth.uid == userId
                    && request.resource.data.diff(resource.data).affectedKeys().hasOnly(['title', 'body'])
                    && request.resource.data.title is string && request.resource.data.title.size() <= 200
                    && (!('body' in request.resource.data) || (request.resource.data.body is string && request.resource.data.body.size() <= 10000));
    }
    match /{document=**} {
      allow read, write: if false;   // deny everything else by default
    }
  }
}
```
Clients must write `createdAt: serverTimestamp()` for the create rule above (a client `new Date()` is denied). Never ship `allow read, write: if true` or test-mode rules with expiry dates; validate shapes and types in rules; rules are not filters (a query must be constrained so every possible result is allowed); role checks via custom claims (`request.auth.token.admin == true`) set server-side, not user-editable fields. Test rules with the Emulator Suite and `@firebase/rules-unit-testing`. Storage has separate rules: restrict by `request.auth.uid`, content type and size.

## 4. Auth

Email/password, email link, phone, Google/Apple and other providers; verify ID tokens on your server with the Admin SDK; custom claims for roles (keep them small; refresh the token after changing); enable email enumeration protection; account deletion flows (Apple requirement for apps with account creation).

## 5. Cloud Functions

2nd-gen functions (Cloud Run-based) for HTTP endpoints, callable functions (automatic auth context), Firestore/Auth/Storage triggers and scheduled jobs. Make triggers **idempotent** (they can run more than once), avoid infinite trigger loops (a function writing to the document that triggers it), set regions near users/data, minimum instances only where cold starts matter (they cost money), and secrets via `defineSecret`/Secret Manager.

## 6. App Check and abuse protection

App Check (Play Integrity, App Attest/DeviceCheck, reCAPTCHA Enterprise for web) to make sure requests come from your app, enforced per service after monitoring; rate-limit expensive callable functions.

## 7. Cost control

Firestore bills per document read/write/delete plus storage and network: avoid reading whole collections, paginate with `limit` and cursors, use `count()`/aggregation queries instead of reading documents to count, detach realtime listeners when screens close, cache on the client, and beware listeners on large or frequently changing queries. Set **budget alerts** in Google Cloud Billing (they alert, they don't cap spending) and monitor usage dashboards; consider limits on public endpoints.

## 8. Local development and deployment

`firebase init`, the **Local Emulator Suite** (`firebase emulators:start`) for Auth, Firestore, Functions, Storage and Hosting; deploy with `firebase deploy --only firestore:rules,functions` etc.; separate projects for dev/staging/prod (`firebase use`). Hosting for static/SPA sites, App Hosting (also requires Blaze) for SSR frameworks such as Next.js and Angular.

## Output

Data model with collection paths, Security Rules with validation and a deny-by-default fallback, rules unit tests, client SDK code (modular), Functions code where needed, index definitions, and a cost checklist.
