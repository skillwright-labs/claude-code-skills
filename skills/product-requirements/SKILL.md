---
name: product-requirements
description: Help product managers and founders write product requirements documents (PRDs), one-pagers, user stories with acceptance criteria, problem statements, success metrics, prioritization (RICE, MoSCoW, Kano), roadmaps, and launch plans, and turn vague feature requests into buildable specs. Use when someone needs a PRD, feature spec, user stories, a prioritization of a backlog, or product strategy documentation.
---

# Product Requirements

## 1. Start from the problem, not the feature

Ask: who has the problem, what evidence shows it (user interviews, support tickets, data, sales losses), how they cope today, why now, and what happens if we do nothing. Rewrite feature requests as problems ("add export to CSV" → "finance teams can't reconcile our data with their ledger without retyping it"). Mark assumptions explicitly and how to validate them.

## 2. PRD structure

1. **Title, owner, status, last updated, reviewers.**
2. **Problem statement**: one paragraph with evidence.
3. **Goals and non-goals**: what success means; what this deliberately won't do.
4. **Success metrics**: a primary metric with baseline and target, plus guardrail metrics (what must not get worse), and when to measure.
5. **Users and use cases**: target persona/segment, key scenarios.
6. **Requirements**: prioritized (must/should/could), each traceable to a use case; user stories with acceptance criteria.
7. **User experience**: flows, wireframe links, edge cases, empty/error states, accessibility, localization.
8. **Technical considerations**: dependencies, data, performance, security/privacy, migration, analytics events to add (from engineering input).
9. **Risks and open questions** with owners and dates.
10. **Rollout**: phases, feature flags, beta group, launch checklist, support/docs/marketing readiness.

Keep it as short as the decision allows; a one-pager is better for small changes.

## 3. User stories and acceptance criteria

"As a [user], I want [capability] so that [benefit]." Acceptance criteria in Given/When/Then:
```
Given I'm an admin on the Billing page
When I click "Export" and choose a date range
Then a CSV with one row per invoice in that range downloads within 10 seconds
And amounts use the account's currency with 2 decimals
```
Stories should be independent, small enough to ship in a sprint, and testable (INVEST: Independent, Negotiable, Valuable, Estimable, Small, Testable). Include unhappy paths: invalid input, permissions, empty data, large data, offline/timeout.

## 4. Prioritization

- **RICE** = Reach × Impact × Confidence ÷ Effort; show the inputs, not just the score, and their sources. Common scales: Reach per period (e.g. users/quarter), Impact 3 / 2 / 1 / 0.5 / 0.25, Confidence 100% / 80% / 50%, Effort in person-months.
- **MoSCoW** when the deadline or budget is fixed and scope must flex.
- **Kano** to separate basics, performance features and delighters.
- **Opportunity sizing**: how many users, how often, value per occurrence.
Frameworks support judgment; state the trade-offs and what's not being done.

## 5. Roadmaps

Outcome-oriented themes over dated feature lists: Now / Next / Later, each item tied to a goal and metric, confidence levels for later items, and dependencies. Communicate changes and reasons.

## 6. Review the spec

Could an engineer estimate it? Could QA write tests from it? Could support explain it? Are metrics measurable with current instrumentation? Are non-goals clear enough to stop scope creep? Have legal/privacy/security reviewed where personal data, payments or permissions are involved?

## Output

A PRD or one-pager in the structure above, user stories with acceptance criteria, a prioritized table with scoring inputs, and a list of assumptions and open questions to resolve.
