---
name: notion-workspace
description: Design and build Notion workspaces and templates, covering databases and properties, relations and rollups, formulas (Formulas 2.0), views and filters, linked databases, templates and buttons, automations, project/task trackers, CRMs, wikis, second-brain and habit systems, and the Notion API. Use when someone wants to set up or reorganize Notion, build a Notion template or dashboard, write a Notion formula, or automate Notion.
---

# Notion Workspace

## 1. Start from the workflow

Who uses it, what they need to find or decide, what gets created repeatedly (tasks, notes, clients), and how they work today. Keep the structure as small as possible: most systems need 2–4 databases, not 15 pages.

## 2. Databases, not loose pages

- Anything repeated (tasks, projects, meetings, contacts, content) belongs in a **database**; one database per kind of thing, shown in many places with **linked views**.
- Properties: Status (built-in groups To-do/In progress/Complete), Select/Multi-select for categories, Date, Person, Relation, Checkbox, Number, URL, Files, Created/Last edited time.
- **Relations** connect databases (Tasks ↔ Projects); **rollups** summarize related items (count of open tasks, % complete, latest date).

## 3. Formulas (Formulas 2.0)

Examples:
```
if(prop("Status") == "Done", "✅", if(!empty(prop("Due")) and prop("Due") < today(), "⚠️ Overdue", ""))
dateBetween(prop("Due"), today(), "days")   /* days until due; negative = overdue */
prop("Tasks").filter(current.prop("Status") != "Done").length()
if(prop("Total tasks") == 0, "0%", format(round(prop("Done tasks") / prop("Total tasks") * 100)) + "%")
```
Formulas 2.0 supports lists, `map`/`filter` over relations with `current`, `let`/`lets`, and multi-line formulas. Check property names exactly (case and spaces matter).

## 4. Views

Table, Board (by Status), Calendar/Timeline (by date), List, Gallery, Chart. Each view has its own filters, sorts, grouping and visible properties. Common views: "My tasks" (Assignee = Me, not Done), "This week", "Overdue", "By project". Put linked views on dashboards instead of duplicating databases.

## 5. Templates, buttons and automations

- **Database templates** pre-fill properties and page structure (meeting notes with agenda, a project brief); set a default template and recurring templates for repeating tasks.
- **Buttons** to add pages with preset properties or edit properties in bulk.
- **Database automations** (trigger on property change or page added → edit property, add page, notify, send webhook/Slack); webhook, Slack and mail actions need a paid plan; recurring (scheduled) triggers also exist.

## 6. Common systems

- **Tasks + Projects**: Projects (status, owner, dates) ↔ Tasks (status, due, assignee, priority); project rollup for progress.
- **CRM**: Companies ↔ Contacts ↔ Deals (stage, value, next step date).
- **Wiki**: a top-level page with sections, verified pages, and a "Docs" database with owner and last-reviewed date.
- **Second brain / notes**: Notes database with type, topic relations, and source URL; inbox view for unprocessed notes.
- **Habits/journal**: a daily entries database with checkboxes and formula streaks/averages.

## 7. Notion API

Create an integration (internal token) and **share the relevant pages/databases with it** via the page's ••• → Connections (otherwise the API returns not found). Use the official SDK (`@notionhq/client` for JS, community clients for Python); databases are queried via data sources in newer API versions, (API version 2025-09-03+: `POST /v1/data_sources/{id}/query`, SDK v5 `notion.dataSources.query`), so check the version you target. Respect rate limits (~3 requests/second average; on 429 back off using `Retry-After`), paginate with `has_more`/`next_cursor` → `start_cursor` (max `page_size` 100), keep tokens in environment variables.

If a Notion connector/MCP server is available, create the databases and views directly; otherwise give click-by-click steps.

## Output

A workspace map (databases, key properties, relations), views per dashboard, formulas with explanations, templates/automations, and step-by-step build instructions, or API code when automating.
