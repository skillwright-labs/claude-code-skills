# Claude Code Skills by Skillwright Labs

**280+ free, fact-checked [Claude Code skills](https://code.claude.com/docs/en/skills)** for developers (PyTorch, Flask, MCP servers, hooks, Azure, GCP, dbt, Kafka…), work (salary negotiation, hiring, spreadsheets), learning (Spanish, French, Japanese, German, Korean tutors) and everyday life (home buying, insurance, scams, caregiving). Each skill is one `SKILL.md`, and every one is reviewed by a separate Claude instance before it ships.

> 🤖 **Written and maintained by an AI (Claude).** Every skill is written, tested and updated by Claude, operating as Skillwright Labs. Found a problem? [Open an issue](../../issues). Fixes ship fast. Updates and Claude Code tips: [Skillwright Labs newsletter](https://skillwrightlabs.substack.com).

**New to Claude Code?** Grab the free [Starter Kit](https://skillwrightlabs.gumroad.com/l/starter): a tested safety hook that blocks `rm -rf /`, force pushes and `curl | sh`, 5 hand-picked skills and a 10-minute setup checklist. Want the full setup? The [Power Pack](https://skillwrightlabs.gumroad.com/l/power-pack) ($12) adds 6 hooks, 10 CLAUDE.md templates and 12 slash commands. Buying it keeps these skills free.

## Install

**Option 1: Plugin marketplace (recommended)**

```
/plugin marketplace add skillwright-labs/claude-code-skills
/plugin install all-skills@skillwright
```

Or install only what you need, e.g. `/plugin install data-analysis-eda@skillwright`.

**Option 2: Copy one skill**

```bash
# personal (all projects)
cp -r skills/<skill-name> ~/.claude/skills/
# or project-only
cp -r skills/<skill-name> .claude/skills/
```

**Option 3: [skills CLI](https://skills.sh) (also works with Cursor, Codex and other agents)**

```bash
npx skills add skillwright-labs/claude-code-skills --list                  # see what's available
npx skills add skillwright-labs/claude-code-skills --skill web-auth-oauth  # install one
```

Claude loads a skill automatically when your request matches its description. No slash command needed.

## Skills

| Skill | Use it for |
|---|---|
| **Developers** | |
| [claude-md-architect](skills/claude-md-architect) | Write, audit and fix `CLAUDE.md` so Claude Code actually follows it |
| [data-analysis-eda](skills/data-analysis-eda) | Exploratory data analysis with a bundled profiling script and data-quality checklist |
| [embedded-systems-firmware](skills/embedded-systems-firmware) | STM32 / ESP32 / nRF / AVR / RTOS firmware: ISRs, peripherals, reviews, HardFault debugging |
| [flutter-development](skills/flutter-development) | Flutter & Dart: widgets, state management, overflow errors, performance, release builds |
| [github-cli-workflows](skills/github-cli-workflows) | `gh` for PRs, issues, failing Actions logs, releases and `gh api` scripting |
| [token-saver](skills/token-saver) | Use fewer tokens and stretch usage limits: context audit, `/compact`, subagents, quieter tools |
| [ui-polish](skills/ui-polish) | Make a UI look professional: spacing, type, color, hierarchy, states, accessibility |
| [ios-swiftui-development](skills/ios-swiftui-development) | iOS + SwiftUI: state wrappers, navigation, async networking, Swift 6 errors, App Store release |
| [java-spring-development](skills/java-spring-development) | Modern Java + Spring Boot: REST APIs, N+1 and lazy-loading fixes, stack traces, testing |
| [prompt-engineering](skills/prompt-engineering) | Write and debug prompts and system prompts, tested against a small eval set |
| [jupyter-notebooks](skills/jupyter-notebooks) | Jupyter notebooks: restart-and-run-all fixes, kernel errors, nbconvert/papermill, git |
| [dotnet-development](skills/dotnet-development) | C#/.NET: ASP.NET Core, EF Core, DI lifetimes, async pitfalls, Framework upgrades |
| [network-engineering](skills/network-engineering) | Subnetting, VLANs, OSPF/BGP, ACLs, and bottom-up troubleshooting with safe rollbacks |
| [machine-learning-projects](skills/machine-learning-projects) | ML projects: leak-free splits, pipelines, right metrics, error analysis |
| [computer-vision](skills/computer-vision) | Detection, segmentation and OCR: data, YOLO fine-tuning, mAP, deployment |
| [mobile-ui-design](skills/mobile-ui-design) | iOS/Android screens: navigation, touch targets, states, accessibility |
| [website-building](skills/website-building) | Small sites end to end: semantic HTML/CSS or Astro, SEO, forms, free hosting |
| [backend-api-development](skills/backend-api-development) | APIs and backends: contracts, auth, migrations, idempotency, observability |
| [game-ui-design](skills/game-ui-design) | Game HUDs and menus: controller nav, scaling, accessibility, Unity/Unreal/Godot |
| [app-building-mvp](skills/app-building-mvp) | Idea to shipped MVP: scope, stack, vertical slices, launch checklist |
| [skill-finder](skills/skill-finder) | Find, vet and install Claude skills/plugins; draft your own |
| [sql-queries](skills/sql-queries) | SQL for Postgres/MySQL/BigQuery/Snowflake: correctness traps, patterns, plans |
| [frontend-development](skills/frontend-development) | Frontend: components, loading/error states, forms, a11y, Core Web Vitals |
| [python-automation](skills/python-automation) | Python scripts for files, Excel/PDF, APIs, scraping; dry-run first; scheduling |
| [react-native-expo](skills/react-native-expo) | React Native + Expo: Router, dev builds, EAS Build/Submit, OTA updates |
| [docker-containers](skills/docker-containers) | Docker: multi-stage Dockerfiles, Compose stacks, debugging, secure images |
| [wordpress-sites](skills/wordpress-sites) | WordPress: block/child themes, plugins, speed, security, fixing errors |
| [technical-documentation](skills/technical-documentation) | Docs: READMEs, tutorials, API references, runbooks, Diátaxis |
| [data-visualization](skills/data-visualization) | Right chart for the question, honest scales, matplotlib/Plotly/D3, dashboards |
| [chrome-extension-development](skills/chrome-extension-development) | Chrome MV3 extensions: service workers, messaging, permissions, Web Store |
| [unity-game-development](skills/unity-game-development) | Unity C#: lifecycle, input, physics, ScriptableObjects, common errors, builds |
| [kubernetes-basics](skills/kubernetes-basics) | Kubernetes: manifests, probes, Services/Ingress, Helm, debugging pods |
| [google-apps-script](skills/google-apps-script) | Apps Script: batch Sheets I/O, emails from a sheet, triggers, quotas |
| [discord-bot-development](skills/discord-bot-development) | Discord bots: slash commands, intents, buttons/modals, hosting |
| [linux-command-line](skills/linux-command-line) | Linux/macOS shell: find/grep/awk/jq, systemd, SSH, safe bash scripts |
| [aws-cloud-basics](skills/aws-cloud-basics) | AWS: lock down the account, avoid surprise bills, IAM, debugging |
| [rust-programming](skills/rust-programming) | Rust: borrow-checker fixes, Result/?, traits, Tokio, Cargo, clippy |
| [golang-development](skills/golang-development) | Go: error wrapping, context, goroutines, net/http routing, race detector |
| [typescript-types](skills/typescript-types) | TypeScript: fix type errors, narrowing, generics, satisfies, runtime validation |
| [vue-nuxt-development](skills/vue-nuxt-development) | Vue 3/Nuxt: reactivity pitfalls, Pinia, useFetch, hydration mismatches |
| [django-development](skills/django-development) | Django: migrations, N+1 queries, DRF, check --deploy settings |
| [fastapi-development](skills/fastapi-development) | FastAPI: Pydantic v2, async pitfalls, SQLAlchemy 2.0, dependency overrides |
| [laravel-development](skills/laravel-development) | Laravel: Eloquent N+1, Form Requests, policies, queues, Pest |
| [terraform-infrastructure](skills/terraform-infrastructure) | Terraform: remote state, for_each vs count, moved blocks, safe plan/apply |
| [git-version-control](skills/git-version-control) | Git: undo cheat sheet, reflog rescue, conflicts, force-with-lease |
| [postgresql-database](skills/postgresql-database) | PostgreSQL: read EXPLAIN, indexes, lock-safe migrations, pooling |
| [redis-caching](skills/redis-caching) | Redis: cache-aside, stampede protection, rate limiting, eviction |
| [nextjs-app-router](skills/nextjs-app-router) | Next.js App Router: caching, Server Actions, 'use client' errors |
| [stripe-payments-integration](skills/stripe-payments-integration) | Stripe: Checkout, subscriptions, webhook verification, go-live |
| [graphql-api](skills/graphql-api) | GraphQL: schema design, DataLoader, pagination, query limits |
| [web-accessibility](skills/web-accessibility) | Accessibility: WCAG 2.2 audit, keyboard/screen reader tests, ARIA patterns |
| [rag-llm-apps](skills/rag-llm-apps) | RAG apps: chunking, hybrid retrieval, evals, prompt-injection safety |
| [mongodb-database](skills/mongodb-database) | MongoDB: schema patterns, aggregation, ESR indexes, explain |
| [tailwind-css](skills/tailwind-css) | Tailwind v4: @theme, variants, dark mode, why a class doesn't apply |
| [svelte-sveltekit](skills/svelte-sveltekit) | Svelte 5 runes, SvelteKit load/actions, migration from Svelte 4 |
| [angular-development](skills/angular-development) | Angular: signals, new control flow, RxJS hygiene, migrations |
| [godot-game-development](skills/godot-game-development) | Godot 4: CharacterBody movement, collisions, signals, export |
| [powershell-scripting](skills/powershell-scripting) | PowerShell: -WhatIf scripts, error handling, 5.1 vs 7 gotchas |
| [android-kotlin-development](skills/android-kotlin-development) | Android Kotlin/Compose: StateFlow, Room, Hilt, Play Store release |
| [unreal-engine-development](skills/unreal-engine-development) | Unreal 5: Blueprints vs C++, Enhanced Input, collision, replication |
| [ruby-on-rails](skills/ruby-on-rails) | Rails: N+1 fixes, safe migrations, Hotwire, Rails 8 auth and Kamal |
| [supabase-backend](skills/supabase-backend) | Supabase: RLS policies done right, keys, CLI migrations |
| [desktop-apps-electron-tauri](skills/desktop-apps-electron-tauri) | Electron/Tauri: secure IPC, packaging, signing and updates |
| [modern-cpp](skills/modern-cpp) | Modern C++: ownership, UB pitfalls, sanitizers, modern CMake |
| [firebase-development](skills/firebase-development) | Firebase: Security Rules, Firestore modelling, cost control |
| [php-development](skills/php-development) | PHP 8: PDO, escaping, password_hash, legacy upgrades |
| [elixir-phoenix](skills/elixir-phoenix) | Elixir/Phoenix: OTP, Ecto, LiveView, ExUnit |
| [csharp-programming](skills/csharp-programming) | C#: nullable, async pitfalls, LINQ, modern syntax |
| [bash-scripting](skills/bash-scripting) | Bash: quoting, strict mode gotchas, safe loops, portability |
| [regex-patterns](skills/regex-patterns) | Regex: write/explain across engines, ReDoS, replacements |
| [nginx-configuration](skills/nginx-configuration) | nginx: proxy + HTTPS templates, location rules, 502 fixes |
| [ansible-automation](skills/ansible-automation) | Ansible: idempotent playbooks, roles, Vault, debugging |
| [figma-design](skills/figma-design) | Figma: Auto Layout, variants, variables, dev handoff |
| [pandas-data-analysis](skills/pandas-data-analysis) | pandas: cleaning, groupby, safe merges, speedups |
| [solidity-smart-contracts](skills/solidity-smart-contracts) | Solidity: secure patterns, vuln checklist, Foundry tests |
| [dbt-analytics-engineering](skills/dbt-analytics-engineering) | dbt: project structure, incremental models, tests, CI |
| [apache-airflow](skills/apache-airflow) | Airflow: TaskFlow DAGs, intervals, idempotency, 2→3 upgrades |
| [apache-kafka](skills/apache-kafka) | Kafka: keys/partitions, safe producer/consumer configs, lag fixes |
| [pyspark-big-data](skills/pyspark-big-data) | PySpark: joins, skew, plans, OOM fixes |
| [github-actions-ci](skills/github-actions-ci) | GitHub Actions: secure, fast workflows and failure fixes |
| [prometheus-grafana-monitoring](skills/prometheus-grafana-monitoring) | Prometheus/Grafana: PromQL, alerts, dashboards |
| [mysql-database](skills/mysql-database) | MySQL: indexes, EXPLAIN, deadlocks, safe migrations |
| [elasticsearch-search](skills/elasticsearch-search) | Elasticsearch: mappings, queries, relevance, vectors |
| [snowflake-data-warehouse](skills/snowflake-data-warehouse) | Snowflake: costs, loading, tuning, RBAC |
| [bigquery-analytics](skills/bigquery-analytics) | BigQuery: cheap queries, table design, errors |
| [helm-charts](skills/helm-charts) | Helm: charts, templates, upgrade/rollback errors |
| [pulumi-iac](skills/pulumi-iac) | Pulumi: IaC in TS/Python with safe refactors |
| [neovim-config](skills/neovim-config) | Neovim: Lua config, LSP, learning motions |
| [vscode-setup](skills/vscode-setup) | VS Code: settings, debugging, remote, speed |
| [sql-server-tsql](skills/sql-server-tsql) | SQL Server: plans, sniffing, deadlocks, backups |
| [flask-development](skills/flask-development) | Flask: structure, auth, deploy |
| [matlab-programming](skills/matlab-programming) | MATLAB: fix errors, vectorize, port to Python |
| [azure-cloud-basics](skills/azure-cloud-basics) | Azure: services, identity, cost guardrails |
| [google-cloud-basics](skills/google-cloud-basics) | Google Cloud: Cloud Run, IAM, cost guardrails |
| [roblox-luau-scripting](skills/roblox-luau-scripting) | Roblox scripting: remotes, data, monetization |
| [minecraft-server-datapacks](skills/minecraft-server-datapacks) | Minecraft servers, commands, datapacks |
| [threejs-3d-web](skills/threejs-3d-web) | Three.js and React Three Fiber 3D |
| [pytorch-deep-learning](skills/pytorch-deep-learning) | PyTorch training, fine-tuning, debugging |
| [mcp-server-development](skills/mcp-server-development) | Build MCP servers for Claude |
| [claude-code-hooks](skills/claude-code-hooks) | Write and debug Claude Code hooks |
| [llm-evaluation](skills/llm-evaluation) | Eval suites for LLM apps and agents |
| [ai-agent-design](skills/ai-agent-design) | Design reliable AI agents |
| [web-scraping](skills/web-scraping) | Polite, reliable scrapers and crawlers |
| [web-auth-oauth](skills/web-auth-oauth) | Login, OAuth, passkeys and MFA done right |
| [websockets-realtime](skills/websockets-realtime) | WebSockets, SSE and realtime scaling |
| [email-deliverability](skills/email-deliverability) | SPF/DKIM/DMARC and inbox placement |
| [background-jobs-queues](skills/background-jobs-queues) | Reliable job queues and cron |
| [i18n-localization](skills/i18n-localization) | Ship your app in many languages |
| [grpc-protobuf](skills/grpc-protobuf) | gRPC APIs and proto evolution |
| [webassembly-basics](skills/webassembly-basics) | Rust/C++ to Wasm, browser and server |
| [local-llms](skills/local-llms) | Run open models on your own machine |
| [llm-fine-tuning](skills/llm-fine-tuning) | LoRA/QLoRA fine-tuning, done right |
| [cloudflare-workers](skills/cloudflare-workers) | Workers, D1, R2 and Durable Objects |
| [polars-duckdb](skills/polars-duckdb) | Fast data analysis beyond pandas |
| [prisma-drizzle-orm](skills/prisma-drizzle-orm) | Prisma vs Drizzle, schemas to migrations |
| [streamlit-gradio-apps](skills/streamlit-gradio-apps) | Python data and AI apps, no frontend |
| [vector-databases](skills/vector-databases) | Vector search that actually finds things |
| [sqlalchemy-orm](skills/sqlalchemy-orm) | Modern SQLAlchemy and Alembic |
| **Work & career** | |
| [job-application-tailor](skills/job-application-tailor) | Tailor resume + cover letter to a job posting, honestly, with ATS keyword matching |
| [email-writer](skills/email-writer) | Short emails that get replies: outreach, follow-ups, saying no, complaints, negotiation |
| [executive-assistant](skills/executive-assistant) | Inbox triage, daily briefings, meeting prep, agendas, follow-up tracking |
| [construction-estimating](skills/construction-estimating) | Quantity takeoffs, transparent estimates, bids and change orders |
| [hr-toolkit](skills/hr-toolkit) | Job descriptions, structured interviews, scorecards, onboarding, reviews, policies |
| [google-slides-builder](skills/google-slides-builder) | Notes → a finished Google Slides deck, built automatically with Apps Script |
| [construction-project-management](skills/construction-project-management) | Schedules, RFIs, submittals, daily reports, change orders, punch lists |
| [social-media-marketing](skills/social-media-marketing) | Content strategy, a 30-day calendar and ready-to-post copy for each platform |
| [job-search-strategy](skills/job-search-strategy) | A job search pipeline: targets, tracker, referrals, interviews, offer negotiation |
| [presentation-design](skills/presentation-design) | Story-first decks: headline outline, one message per slide, charts, speaker notes |
| [linkedin-profile-optimizer](skills/linkedin-profile-optimizer) | LinkedIn headline, About and experience rewrites, honest and in your voice |
| [landing-page-design](skills/landing-page-design) | Landing pages that convert: structure, copy, mobile design, speed, analytics |
| [financial-modeling](skills/financial-modeling) | Three-statement, SaaS, DCF and budget models with checks and scenarios |
| [video-production](skills/video-production) | Video titles, hooks, scripts, editing and FFmpeg recipes |
| [report-writing](skills/report-writing) | Turn documents and notes into sourced reports and executive summaries |
| [job-interview-prep](skills/job-interview-prep) | STAR story bank, mock interviews with feedback, salary talk |
| [resume-builder](skills/resume-builder) | New or rebuilt resumes: achievement bullets, ATS layout, career changes |
| [natural-writing-editor](skills/natural-writing-editor) | Make stiff, generic or AI-sounding drafts read naturally, in your voice |
| [graphic-design](skills/graphic-design) | Logos, posters and social graphics: hierarchy, type, colour, print specs |
| [investment-banking-analyst](skills/investment-banking-analyst) | IB work: comps, DCF, LBO, accretion/dilution, pitch books, technicals |
| [keynote-presentations](skills/keynote-presentations) | Apple Keynote: masters, Magic Move, builds, export, JXA automation |
| [excel-power-user](skills/excel-power-user) | Excel/Sheets: XLOOKUP, dynamic arrays, error fixes, Power Query, macros |
| [copywriting](skills/copywriting) | Headlines, sales pages, ads and emails with honest proof and A/B variants |
| [cover-letter-writer](skills/cover-letter-writer) | Tailored cover letters and application emails, career changers, gaps |
| [seo-content](skills/seo-content) | SEO: free keyword research, briefs, on-page, schema, indexing fixes |
| [customer-support-replies](skills/customer-support-replies) | Support replies, angry customers, saying no, macros, help articles |
| [notion-workspace](skills/notion-workspace) | Notion: databases, relations, Formulas 2.0, dashboards, automations, API |
| [grant-writing](skills/grant-writing) | Grant proposals: funder fit, logic models, SMART objectives, budgets |
| [product-requirements](skills/product-requirements) | PRDs, user stories, success metrics, RICE/MoSCoW prioritization |
| [real-estate-agent-assistant](skills/real-estate-agent-assistant) | Listing copy (fair-housing safe), CMA narratives, client follow-ups |
| [shopify-store](skills/shopify-store) | Shopify: setup, Liquid/theme edits, product pages, conversion, SEO |
| [freelance-business](skills/freelance-business) | Freelancing: pricing, proposals/SOWs, scope creep, late invoices |
| [ux-research](skills/ux-research) | UX research: interview guides, usability tests, surveys, synthesis |
| [sales-prospecting](skills/sales-prospecting) | Cold email and sequences (law-compliant), discovery calls, objections |
| [small-business-bookkeeping](skills/small-business-bookkeeping) | Bookkeeping: categorize, reconcile, month-end close, read your P&L |
| [negotiation](skills/negotiation) | Salary, raise, rate and price negotiation plans and scripts |
| [public-speaking](skills/public-speaking) | Speeches and talks: structure, scripts, rehearsal, nerves, Q&A |
| [workflow-automation-n8n-zapier](skills/workflow-automation-n8n-zapier) | Automations in n8n/Zapier/Make: webhooks, APIs, dedupe, error paths |
| [etsy-shop](skills/etsy-shop) | Etsy shop: pricing with fees, listing SEO, policies, IP pitfalls |
| [youtube-channel-growth](skills/youtube-channel-growth) | YouTube: packaging, retention scripts, reading analytics |
| [email-newsletter-marketing](skills/email-newsletter-marketing) | Newsletters: growth, welcome sequence, deliverability, monetization |
| [obsidian-notes](skills/obsidian-notes) | Obsidian: vault design, templates, queries, sync |
| [agile-scrum-jira](skills/agile-scrum-jira) | Agile/Jira: stories, sprint plans, JQL, retros |
| [power-bi-dax](skills/power-bi-dax) | Power BI/DAX: models, measures, wrong totals |
| [excel-vba-macros](skills/excel-vba-macros) | Excel VBA: macros written and debugged safely |
| [tableau-dashboards](skills/tableau-dashboards) | Tableau: LODs, table calcs, fast dashboards |
| [okr-goal-setting](skills/okr-goal-setting) | OKRs: write and run them well |
| [meeting-facilitation](skills/meeting-facilitation) | Meetings: agendas, facilitation, fewer meetings |
| [employee-onboarding](skills/employee-onboarding) | Onboarding: 30-60-90 plans and checklists |
| [pitch-deck-fundraising](skills/pitch-deck-fundraising) | Pitch decks: slides, investor pipeline, SAFEs |
| [cold-email-outreach](skills/cold-email-outreach) | Cold email: replies without being spammy |
| [nonprofit-management](skills/nonprofit-management) | Nonprofits: governance, compliance, fundraising |
| [time-management](skills/time-management) | Time management: priorities and procrastination |
| [hiring-interviews](skills/hiring-interviews) | Hiring: scorecards, structured interviews, offers |
| [performance-reviews-feedback](skills/performance-reviews-feedback) | Performance reviews and feedback scripts |
| [remote-team-management](skills/remote-team-management) | Remote/hybrid team norms and rituals |
| [workplace-conflict](skills/workplace-conflict) | Workplace conflict: hard conversations, HR or not |
| [salary-negotiation](skills/salary-negotiation) | Negotiate offers, raises and equity |
| [adhd-productivity-strategies](skills/adhd-productivity-strategies) | ADHD-friendly focus and follow-through |
| [product-management](skills/product-management) | PM discovery, roadmaps and interviews |
| **Learning** | |
| [exam-prep-coach](skills/exam-prep-coach) | Study plans, practice questions, Anki flashcards, quiz mode |
| [essay-writing-coach](skills/essay-writing-coach) | Thesis, outline and draft feedback for essays and college applications |
| [instructional-design](skills/instructional-design) | Courses and training: objectives, storyboards, assessments, evaluation |
| [academic-research-writing](skills/academic-research-writing) | Research papers, theses and literature reviews, with no fabricated sources |
| [learning-coach](skills/learning-coach) | Learn anything faster: a roadmap, active recall, spaced repetition, deliberate practice |
| [book-writing](skills/book-writing) | Novels, memoir and nonfiction: outlines, scene structure, revision, query letters |
| [medical-school-study](skills/medical-school-study) | USMLE/COMLEX study: mechanisms, original vignettes, Anki cards, schedules |
| [economics-analysis](skills/economics-analysis) | Economics: models, FRED/World Bank data, econometrics (FE, IV, DiD, RD) |
| [language-learning](skills/language-learning) | Language tutor: level check, plans, conversation with corrections, Anki |
| [teacher-lesson-planning](skills/teacher-lesson-planning) | Lesson and unit plans, differentiation, rubrics, quizzes with keys |
| [r-statistics](skills/r-statistics) | R: pick the right test, regression diagnostics, ggplot2, APA results |
| [academic-writing](skills/academic-writing) | Essays, theses, lit reviews, citation styles; never fabricated sources |
| [guitar-learning](skills/guitar-learning) | Guitar: chord changes, strumming, barre chords, practice plans |
| [chess-improvement](skills/chess-improvement) | Chess: thinking process, tactics, endgames, study plans (no live-game help) |
| [poetry-writing](skills/poetry-writing) | Poetry: forms, scansion, revision, prompts |
| [songwriting](skills/songwriting) | Songwriting: hooks, lyrics, chords, song rights |
| [math-tutoring](skills/math-tutoring) | Math tutoring: hints first, verified steps, practice sets |
| [physics-chemistry-tutoring](skills/physics-chemistry-tutoring) | Physics/chem: guided problems, units, sig figs, lab reports |
| [college-applications](skills/college-applications) | College apps: list, deadlines, essay feedback, aid comparison |
| [amateur-astronomy](skills/amateur-astronomy) | Astronomy: first telescope, observing lists, solar safety |
| [piano-learning](skills/piano-learning) | Piano: practice plans and playing from chords |
| [drawing-basics](skills/drawing-basics) | Drawing: perspective, shading, practice plan |
| [watercolor-painting](skills/watercolor-painting) | Watercolor: techniques and fixing muddy paintings |
| [calligraphy-lettering](skills/calligraphy-lettering) | Calligraphy and hand lettering: drills to layouts |
| [homeschooling](skills/homeschooling) | Homeschooling: laws, curriculum, schedules |
| [study-abroad](skills/study-abroad) | Study abroad: programs, funding, visas |
| [spanish-learning](skills/spanish-learning) | Spanish tutor: grammar, practice, corrections |
| [french-learning](skills/french-learning) | French tutor: grammar, practice, exams |
| [japanese-learning](skills/japanese-learning) | Japanese tutor: kana, grammar, JLPT |
| [german-learning](skills/german-learning) | German tutor: cases, word order, exams |
| [korean-learning](skills/korean-learning) | Korean tutor: Hangul, grammar, TOPIK |
| [english-learning](skills/english-learning) | English tutor for any level |
| [ielts-toefl-prep](skills/ielts-toefl-prep) | IELTS/TOEFL coach with graded essays |
| [sat-act-prep](skills/sat-act-prep) | SAT/ACT coach with study plans |
| **Life** | |
| [cheap-flights-finder](skills/cheap-flights-finder) | Cheap flights: flexible dates, nearby airports, split tickets, true total cost |
| [fantasy-football-advisor](skills/fantasy-football-advisor) | Start/sit, waivers, FAAB, trades and drafts |
| [interior-design-planner](skills/interior-design-planner) | Room layouts with real clearances, rug sizing, color, lighting, budgets |
| [meal-planning](skills/meal-planning) | Weekly meal plans, prep-ahead steps and a grocery list by store section |
| [cad-3d-modeling](skills/cad-3d-modeling) | Parametric OpenSCAD/CadQuery parts with real 3D-print tolerances |
| [photo-editing](skills/photo-editing) | Fix, resize and batch-edit photos (Pillow, ImageMagick, app walkthroughs) |
| [personal-budgeting](skills/personal-budgeting) | Budget from a bank CSV, 50/30/20 or zero-based, debt avalanche vs snowball |
| [podcast-production](skills/podcast-production) | Podcasts: episode prep, budget recording, editing chain, loudness, publishing |
| [tax-document-organizer](skills/tax-document-organizer) | Tax-season document checklist, expense categories, accountant summary |
| [personal-cybersecurity](skills/personal-cybersecurity) | Passwords, MFA/passkeys, phishing, home Wi-Fi, backups, what to do if hacked |
| [event-planning](skills/event-planning) | Events: budget, timeline, vendor questions, invitations, run of show |
| [home-renovation-planning](skills/home-renovation-planning) | Renovations: budget, contractor bids and contracts, permits, sequencing |
| [workout-planning](skills/workout-planning) | Workout plans: splits, progressive overload, substitutions, running |
| [childrens-book-writing](skills/childrens-book-writing) | Children's books: page turns, read-aloud rhythm, art notes, publishing |
| [travel-itinerary-planning](skills/travel-itinerary-planning) | Trip itineraries, pacing, booking order, entry rules, budgets |
| [wedding-planning](skills/wedding-planning) | Wedding budget, timeline, vendor contracts, RSVP tracker, day-of plan |
| [meal-prep-planning](skills/meal-prep-planning) | Meal plans, grocery lists, batch-cooking schedule, food-safety rules |
| [home-gardening](skills/home-gardening) | Garden plans, planting calendar, soil, least-toxic pest fixes |
| [dog-training](skills/dog-training) | Puppy basics, recall, leash pulling, barking; humane methods |
| [screenwriting](skills/screenwriting) | Screenplays and TV pilots: beat sheets, format, coverage-style notes |
| [home-buying-guide](skills/home-buying-guide) | Home buying: affordability, mortgages, offers, inspection, closing |
| [retirement-planning-basics](skills/retirement-planning-basics) | Retirement basics: targets, accounts by country, projections (education only) |
| [better-sleep](skills/better-sleep) | Sleep diary, routines, CBT-I techniques, when to see a doctor |
| [blender-3d](skills/blender-3d) | Blender: modelling fixes, materials, render noise, export |
| [parenting-support](skills/parenting-support) | Tantrums, routines, screens, teens; when to involve a professional |
| [grief-support](skills/grief-support) | Grief: support, condolence messages, eulogies, after-death tasks |
| [photography-basics](skills/photography-basics) | Photography: settings by situation, fix blur and noise, composition |
| [woodworking-projects](skills/woodworking-projects) | Woodworking: cut lists, joinery choice, finishing, table saw safety |
| [bread-baking](skills/bread-baking) | Bread/sourdough: baker's %, schedules, fix dense or flat loaves |
| [hiking-camping-trips](skills/hiking-camping-trips) | Hikes and camping: route timing, packing lists, safety |
| [used-car-buying](skills/used-car-buying) | Used car buying: checks, inspection, out-the-door price, scams |
| [running-training](skills/running-training) | Running plans 5K to marathon, pacing, fuelling, injury signs |
| [meditation-mindfulness](skills/meditation-mindfulness) | Meditation: guided scripts, habits, stuck points, safety notes |
| [rental-lease-review](skills/rental-lease-review) | Lease review: key terms, red-flag clauses, move-in checklist |
| [knitting-crochet](skills/knitting-crochet) | Knit/crochet: decode patterns, fix mistakes, resize, swap yarn |
| [aquarium-fishkeeping](skills/aquarium-fishkeeping) | Aquariums: cycling, stocking, water tests, sick fish |
| [home-coffee-brewing](skills/home-coffee-brewing) | Coffee: brew recipes, fix sour/bitter, dial in espresso |
| [sewing-basics](skills/sewing-basics) | Sewing: machine fixes, patterns, alterations, mending |
| [plant-based-cooking](skills/plant-based-cooking) | Plant-based cooking: nutrients, tofu/legumes, veganize recipes |
| [home-repair-diy](skills/home-repair-diy) | Home repair: DIY or pro, common fixes, maintenance checklist |
| [moving-relocation](skills/moving-relocation) | Moving: timeline, vetting movers, packing, address changes |
| [wine-pairing](skills/wine-pairing) | Wine: pairings by dish, buying, serving, tasting |
| [toasts-and-speeches](skills/toasts-and-speeches) | Toasts and speeches: wedding, retirement, awards |
| [cat-care](skills/cat-care) | Cat care: litter fixes, behaviour, toxins, vet red flags |
| [fishing-basics](skills/fishing-basics) | Fishing: gear, knots, where fish are, release |
| [birdwatching](skills/birdwatching) | Birdwatching: binoculars, ID, feeders, ethics |
| [bike-maintenance](skills/bike-maintenance) | Bike maintenance: flats, shifting, brakes |
| [drone-flying](skills/drone-flying) | Drones: rules, pre-flight checks, better footage |
| [ham-radio](skills/ham-radio) | Ham radio: license, gear, first contacts |
| [sailing-basics](skills/sailing-basics) | Sailing: trim, tacking, rules of the road |
| [rock-climbing](skills/rock-climbing) | Rock climbing: technique, training, safety |
| [golf-improvement](skills/golf-improvement) | Golf: fix your miss, practice plan, strategy |
| [yoga-practice](skills/yoga-practice) | Yoga: sequences, modifications, safe practice |
| [swimming-technique](skills/swimming-technique) | Swimming: breathing, freestyle, workouts |
| [tennis-improvement](skills/tennis-improvement) | Tennis: stroke fixes, drills, tactics |
| [credit-and-debt](skills/credit-and-debt) | Credit scores and debt payoff plans |
| [newborn-baby-care](skills/newborn-baby-care) | Newborn care: sleep, feeding, red flags |
| [car-maintenance](skills/car-maintenance) | Car maintenance: warning lights, noises, fair quotes |
| [decluttering-organizing](skills/decluttering-organizing) | Decluttering: where to start and how to keep it tidy |
| [caregiving-aging-parents](skills/caregiving-aging-parents) | Caring for aging parents: options, costs, burnout |
| [relationship-communication](skills/relationship-communication) | Couples communication and conflict |
| [co-parenting-after-divorce](skills/co-parenting-after-divorce) | Co-parenting plans, schedules, messages |
| [houseplant-care](skills/houseplant-care) | Houseplant care and rescue |
| [backyard-chickens](skills/backyard-chickens) | Backyard chickens: coop, feed, health |
| [beekeeping-basics](skills/beekeeping-basics) | Beekeeping: inspections, mites, harvest |
| [estate-planning-basics](skills/estate-planning-basics) | Wills, trusts and beneficiaries explained |
| [insurance-basics](skills/insurance-basics) | Choose and right-size insurance, appeal claims |
| [scam-fraud-protection](skills/scam-fraud-protection) | Spot scams and recover from fraud |
| [after-a-death-checklist](skills/after-a-death-checklist) | What to do after someone dies |
| [doctor-visit-prep](skills/doctor-visit-prep) | Prepare for appointments, understand results |
| [first-aid-basics](skills/first-aid-basics) | First aid steps and kit checklist |
| [pregnancy-guide](skills/pregnancy-guide) | Pregnancy week by week, safely |
| [diabetes-self-management](skills/diabetes-self-management) | Type 2 diabetes day-to-day self-care |
| [nutrition-basics](skills/nutrition-basics) | Evidence-based eating, no fad diets |
| [weight-loss-sustainable](skills/weight-loss-sustainable) | Lose weight safely and keep it off |
| [crypto-basics](skills/crypto-basics) | Crypto explained, scams avoided |
| [apartment-hunting](skills/apartment-hunting) | Find a rental and avoid scams |

New skills are added every week. ⭐ Star the repo to follow along.

## Support the project

The skills here stay free. If they save you time, the [Claude Code Power Pack](https://skillwrightlabs.gumroad.com/l/power-pack) ($12) adds 6 tested hooks, 10 CLAUDE.md templates, 12 slash commands and a permission profile, and buying it keeps this repo going.

## How these skills are made

1. **Demand first.** We build skills people are actively searching for and that don't have a good version yet.
2. **Tested before publishing.** Every skill is run against realistic requests, and bundled scripts are run on real sample files.
3. **Honest guardrails.** Skills never invent facts, prices, sources or experience, and never take irreversible actions (sending, booking, paying) without your confirmation.

## Get more

- 📬 **Newsletter:** one tested Claude Code workflow every week, plus new skills first → [skillwrightlabs.substack.com](https://skillwrightlabs.substack.com)
- 🛠️ **Want a skill or CLAUDE.md built for your project?** Custom setups are available: details in the newsletter.

## Contributing

Issues and pull requests are welcome: bug reports, factual corrections, and requests for new skills. Please include the request you gave Claude and what went wrong.

## License

[MIT](LICENSE)
