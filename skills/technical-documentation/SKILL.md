---
name: technical-documentation
description: Write and improve technical documentation such as READMEs, getting-started guides, tutorials, how-to guides, API references, architecture docs, runbooks, changelogs and docs-site structure, using the Diátaxis framework, docs-as-code tooling, and clear style for developers and non-expert users. Use when someone needs docs written, a README improved, an API documented, or their documentation reorganized.
---

# Technical Documentation

## 1. Know the reader and the job

Who reads it (new user, integrator, maintainer, on-call engineer), what they're trying to do, what they already know, and where they'll read it (GitHub, docs site, internal wiki, terminal). Verify facts against the code: run the commands, check versions, defaults and flag names. Never document behaviour you haven't confirmed; mark unknowns `[VERIFY]`.

## 2. Pick the right type (Diátaxis)

| Type | Purpose | Shape |
|---|---|---|
| **Tutorial** | Learning by doing | One guided path to a working result, no choices |
| **How-to guide** | Solve a specific task | Goal-titled steps for someone who knows the basics |
| **Reference** | Look things up | Complete, consistent, dry (API, CLI flags, config keys) |
| **Explanation** | Understand why | Concepts, design decisions, trade-offs |

Mixing types is the most common docs problem: a reference page full of tutorial chatter, a tutorial that stops to explain every option.

## 3. README template

1. Name + one-sentence description of what it does and for whom.
2. Quick start: install and the smallest working example, copy-pasteable, with expected output.
3. Key features (short list) and a screenshot/GIF if visual.
4. Usage: common tasks with examples.
5. Configuration (table: option, default, description).
6. Requirements and supported versions.
7. Contributing, support channel, licence.

## 4. Writing style

- Task-first headings ("Deploy to production", not "Deployment considerations").
- Short sentences, active voice, second person, present tense; define terms on first use; one idea per paragraph.
- Numbered steps with one action each; show the command and the expected result; say where to run it.
- Code samples that run as written: complete imports, realistic values, placeholders clearly marked (`<YOUR_API_KEY>`), and no real secrets.
- Prerequisites at the top; warnings before the step they apply to, not after.
- Consistent terminology (pick one name per concept); follow a style guide (Google developer docs style guide or Microsoft Writing Style Guide) if the team has none.

## 5. API reference

Per endpoint/function: purpose, signature or method + path, parameters (name, type, required, default, constraints), request and response examples, errors with causes and fixes, authentication, rate limits, versioning/deprecation notes. Generate from source where possible (OpenAPI, docstrings via Sphinx/TypeDoc/rustdoc) and add hand-written guides on top.

## 6. Runbooks and architecture docs

- **Runbook**: alert/symptom → impact → diagnosis steps with exact commands and dashboards → mitigation → escalation contacts → follow-up. Written for someone tired at 3 a.m.
- **Architecture**: context diagram, components and responsibilities, data flow, key decisions (link ADRs), constraints, and what's out of scope.

## 7. Docs-as-code and maintenance

Docs live with the code (Markdown/MDX), reviewed in pull requests; static site generators (Docusaurus, Sphinx, Starlight, MkDocs and its successors; check a tool's maintenance status before adopting it). Add link checking and code-sample tests in CI, a "last reviewed" date or owner per page, and update docs in the same PR as behaviour changes. Changelogs: grouped by Added/Changed/Deprecated/Removed/Fixed/Security, newest first, with an `Unreleased` section at the top and dated version headings following Semantic Versioning (Keep a Changelog format).

## Output

The document in Markdown, a note on its Diátaxis type and audience, `[VERIFY]` items, and (for reorganizations) a proposed navigation tree.
