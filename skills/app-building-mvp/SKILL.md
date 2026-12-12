---
name: app-building-mvp
description: Take an app idea from concept to a shipped MVP, covering problem validation, scoping the smallest useful version, choosing a stack (web, mobile, no-code), data model, authentication, payments, building in thin vertical slices, testing, deployment, app store submission basics, analytics and the first users. Use when someone wants to build an app, SaaS or tool, is a beginner or solo founder deciding where to start, or wants a step-by-step build plan with Claude Code.
---

# App Building: Idea to MVP

## 1. Validate before building

- Who has the problem, how do they solve it today, what does it cost them? Talk to 5–10 potential users if possible.
- Check existing alternatives; a crowded market is fine if you have a specific angle.
- Define success for the MVP in one measurable sentence ("20 people use it weekly for a month").

## 2. Scope the MVP

- Write the **one core job** the app does. List features, then cut everything that isn't required for that job. Typical first-version cuts: settings pages, admin dashboards, social login variety, notifications, multiple roles, dark mode.
- User stories for the core flow only: "As a ___, I can ___ so that ___", each with acceptance criteria.
- Fake what you can: manual processes behind the scenes ("concierge MVP"), spreadsheets as an admin panel.

## 3. Choose the stack (boring and well-documented wins)

| Situation | Suggested |
|---|---|
| Web app / SaaS | Next.js or SvelteKit + Postgres (Supabase/Neon) + hosted auth |
| Mobile-first, both platforms | Flutter or React Native (Expo) + a backend-as-a-service |
| iOS only | SwiftUI |
| Internal tool / prototype for a non-coder | No-code (Glide, Softr, Bubble) or a spreadsheet + forms |
| Simple marketing + waitlist | A static landing page first |

Use managed auth (Supabase Auth, Clerk, Firebase Auth) or a well-maintained library (Better Auth, Auth.js) rather than building your own, and Stripe for web payments. Digital goods sold inside iOS and Android apps generally must use in-app purchase (15–30% commission; 15% for small businesses in Apple's and Google's programs), except where the platforms' rules allow external links. Check free-tier limits and commercial-use terms: Vercel's Hobby plan is non-commercial, Render's free services sleep and its free Postgres expires, Supabase free projects pause when inactive.

## 4. Data model and plan

Sketch entities and relationships (users, the core object, whatever links them), then a build plan of **vertical slices**: each slice works end to end (UI → API → DB) and is demoable:
1. Sign up / log in.
2. Create the core object.
3. View/list it.
4. The one thing that makes the app valuable.
5. Payments (if charging from day one).

## 5. Build with Claude Code effectively

- Set up the repo with a CLAUDE.md (stack, commands, conventions) first.
- One slice per session; ask for a plan before code; review diffs; run the app and tests after each step; commit when a slice works.
- Keep secrets in `.env` (git-ignored); never paste production keys into chat.
- Add tests for the core logic and one end-to-end test for the main flow.

## 6. Ship

- Deploy early (Vercel/Netlify/Render/Fly.io/Railway for web; check free-tier and commercial terms). Set up a production database with backups.
- Basics before real users: HTTPS, input validation, authorization checks on every data access, rate limiting on auth, error tracking (e.g. Sentry free tier), privacy policy and terms (required by app stores and payment providers).
- **App stores**: Apple Developer Program (annual fee) and Google Play (one-time fee); review guidelines, privacy labels/data safety forms, (new personal Google Play developer accounts must run a closed test with 12 testers for 14 days before production), screenshots, test accounts for reviewers. Expect review feedback; plan days, not hours.

## 7. First users and iteration

Launch where the users already are (communities, niche forums, your network), watch a few people use it, track one activation metric and one retention metric, talk to users weekly, and change one thing at a time. Most MVPs pivot; that's the point of shipping small.

## Output

Deliver: the one-sentence problem, MVP scope (in/out list), stack choice with reasons, data model, a numbered slice plan with acceptance criteria, and the launch checklist. Then build slice 1 when asked.
