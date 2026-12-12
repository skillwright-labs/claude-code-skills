---
name: agile-scrum-jira
description: Help teams run Agile, Scrum and Kanban well and use tools like Jira effectively, covering roles and events (sprint planning, daily scrum, review, retrospective), writing user stories with acceptance criteria, splitting stories, backlog refinement, estimation (story points, t-shirt sizes, no-estimates), Definition of Ready and Done, Kanban WIP limits and flow metrics (cycle time, throughput), velocity and forecasting without misuse, epics and roadmaps, Jira project setup (issue types, workflows, boards, JQL queries, automation rules, dashboards), running effective retros, and common anti-patterns. Use when someone is planning a sprint, writing tickets, setting up a Jira board or JQL filter, improving team process, or preparing for a Scrum role.
---

# Agile, Scrum and Jira

## 1. Context

Team size and type (product, platform, support, non-software), current framework (Scrum, Kanban, hybrid), tool (Jira Cloud/Data Center, Linear, Azure Boards, GitHub Projects), what hurts (missed sprint goals, unclear tickets, too many meetings, unpredictable delivery), and the user's role.

## 2. Scrum essentials (Scrum Guide 2020)

Roles (accountabilities): Product Owner (maximizes value, owns the Product Backlog), Scrum Master (team effectiveness, removes impediments), Developers (build the increment). Events: Sprint (≤ 1 month), Sprint Planning (why/what/how; produces a Sprint Goal), Daily Scrum (15 minutes, progress toward the goal, not a status report to a manager), Sprint Review (inspect the increment with stakeholders), Retrospective (improve how the team works). Artifacts with commitments: Product Backlog (Product Goal), Sprint Backlog (Sprint Goal), Increment (Definition of Done).

## 3. Kanban essentials

Visualize work, limit work in progress (WIP limits per column), manage flow, make policies explicit (entry/exit criteria per column), improve continuously. Metrics: **cycle time** (start to done), **throughput** (items finished per week), work item age, and cumulative flow diagrams. Use Monte Carlo forecasts from throughput history for "when will it be done" questions.

## 4. User stories and acceptance criteria

```
As a returning customer, I want to save my card at checkout,
so that I can pay faster next time.

Acceptance criteria
- Given I'm logged in, when I tick "Save card", then the card is stored via the payment provider (no card data in our database).
- Given I have a saved card, when I check out, then it's preselected and I can choose another.
- Given I remove a saved card in settings, then it no longer appears at checkout.
Out of scope: multiple saved cards.
```
INVEST (Independent, Negotiable, Valuable, Estimable, Small, Testable). Split large stories by workflow steps, business rules, data variations, happy path first then edge cases, or platform, keeping each slice valuable end-to-end (avoid splitting into "frontend" and "backend" tickets only). Bugs: steps to reproduce, expected vs. actual, environment, severity, evidence.

## 5. Estimation and forecasting

Story points are relative effort for the team's own planning, not productivity metrics; don't compare velocity between teams or use it as a target (it inflates). Planning poker for discussion of uncertainty; t-shirt sizes for roadmap-level sizing; "no estimates" with right-sized stories and throughput counts can work well. Forecast with ranges, not single dates.

## 6. Definitions

Definition of Ready (optional, lightweight: clear value, acceptance criteria, dependencies known); **Definition of Done** (required in Scrum: code reviewed, tests passing, deployed to staging or production, docs updated, accessibility checked; whatever the team agrees makes it releasable).

## 7. Jira setup

- Project type: team-managed for simple autonomy, company-managed for shared schemes across teams.
- Issue types: Epic → Story/Task/Bug → Sub-task (keep it simple).
- Workflow: few statuses mapped to real states (To Do, In Progress, In Review, Done); avoid statuses that are really queues nobody owns.
- Boards: Scrum board (sprints) or Kanban board (WIP limits, columns map to statuses), swimlanes by epic or assignee, quick filters.
- **JQL examples**:
  - `project = SHOP AND sprint in openSprints() AND assignee = currentUser()`
  - `project = SHOP AND type = Bug AND priority in (Highest, High) AND statusCategory != Done ORDER BY created DESC`
  - `project = SHOP AND updated <= -14d AND statusCategory = "In Progress"` (stale work)
  - `parent = SHOP-123` (children of an epic in Jira Cloud; Data Center: `"Epic Link" = SHOP-123`)
- Automation rules: auto-assign on transition, close parent when all children done, Slack/Teams notifications, add a comment template for bugs. Dashboards with filters, sprint burndown, created vs. resolved, and control chart (cycle time).

## 8. Retrospectives

Rotate formats (Start/Stop/Continue, 4Ls, Sailboat, timeline), use data (cycle time, escaped bugs), create psychological safety, leave with 1–2 concrete, owned actions and review them next retro.

## 9. Anti-patterns

Sprints as mini-waterfalls, carrying over most of the work every sprint, daily standups that become status reports, velocity as a performance target, huge tickets, too many work items in progress, backlog with hundreds of stale items (archive), Scrum Master as project manager or note-taker only, and tool configuration more complex than the process.

## Output

Well-written stories with acceptance criteria, story splits, sprint plans with a sprint goal, Jira configuration steps and JQL queries, retro agendas, process improvement recommendations tied to the team's pain points, and metrics to track.
