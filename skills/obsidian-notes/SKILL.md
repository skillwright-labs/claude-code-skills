---
name: obsidian-notes
description: Help people set up and use Obsidian for personal knowledge management, covering vault structure and folders vs. links vs. tags, Markdown and Obsidian syntax (wikilinks, embeds, callouts, properties/frontmatter), daily notes and templates, note-taking methods (Zettelkasten, PARA, MOCs/maps of content, progressive summarization), Bases and Dataview-style queries, core and community plugins (Templater, Tasks, Calendar), Canvas, search operators, syncing and backups (Obsidian Sync, git, iCloud/OneDrive caveats), publishing, mobile use, and migrating from Notion, Evernote or OneNote. Use when someone is setting up Obsidian, designing a note system, writing templates or queries, or troubleshooting sync or plugins.
---

# Obsidian Notes

## 1. Context

Goals (study notes, work projects, writing, journaling, research, task management), devices (desktop/mobile), current tools and volume of notes, sync needs, comfort with plugins and code, and what's not working now.

## 2. Principles

Obsidian stores plain Markdown files in a folder (the vault), so notes are portable and future-proof. Keep the system simple: start with a few folders, link generously, add structure only when a real need appears. Avoid spending more time organizing than writing.

## 3. Structure options

- **Folders**: few and broad (e.g. Inbox, Notes, Projects, Areas, Resources, Archive, Daily, Templates, Attachments).
- **Links**: `[[Note name]]`, `[[Note name#Heading]]`, `[[Note name|alias]]`; backlinks and unlinked mentions reveal connections.
- **Tags**: `#status/active`, for cross-cutting categories; nested tags supported.
- **Properties (YAML frontmatter)**: structured fields like `type`, `status`, `due`, `tags`, used by Bases/queries.
- **MOCs (maps of content)**: hub notes that link related notes on a topic.
Methods: PARA (Projects, Areas, Resources, Archive) for action-oriented organization; Zettelkasten (atomic notes in your own words, linked ideas) for thinking and writing; combine as needed.

## 4. Syntax essentials

Embeds `![[Note]]` or `![[image.png]]`; callouts `> [!note]`, `> [!warning]`, foldable `> [!tip]-`; block references `[[Note#^block-id]]`; tasks `- [ ]`; footnotes; Mermaid diagrams and LaTeX math (`$…$`).

## 5. Daily notes and templates

Core Daily Notes plugin with a template; Templater (community) for dynamic content:
```markdown
---
type: daily
date: <% tp.date.now("YYYY-MM-DD", 0, tp.file.title, "YYYY-MM-DD") %>
---
# <% tp.date.now("dddd, D MMMM YYYY") %>

## Focus
- [ ] 

## Log

## Notes
```
Templater commands in a Daily Notes template only run if Templater's "Trigger Templater on new file creation" is on; the date expression above uses the note's title date, not today's. Templates for meetings, projects, books, people.

## 6. Queries

**Bases** (core plugin) for database-like table/card views over notes filtered by properties. A minimal `Projects.base` file:
```yaml
filters:
  and:
    - file.inFolder("Projects")
views:
  - type: table
    name: Active projects
    order:
      - file.name
      - status
      - due
```
**Dataview** (community) for query blocks:
```dataview
TABLE status, due
FROM "Projects"
WHERE status != "done"
SORT due ASC
```
**Tasks** plugin for queries across checkboxes with due dates. Prefer properties over inline fields for compatibility.

## 7. Plugins

Core first (Daily notes, Templates, Backlinks, Outline, Canvas, Bases, Search). Community plugins add power but also maintenance and security considerations (they run code with access to your vault): install well-maintained, widely used ones, review permissions/reputation, and keep the list short. Popular: Templater, Dataview, Tasks, Calendar, Excalidraw, Omnisearch.

## 8. Search

Operators: `path:`, `file:`, `tag:`, `line:()`, `section:()`, `task-todo:`, quoted phrases, regex `/pattern/`, `-` to exclude.

## 9. Sync and backups

Obsidian Sync (paid, end-to-end encrypted, handles mobile well), git with the Git community plugin (desktop-friendly, version history), or cloud folders (iCloud works for Apple devices; OneDrive/Google Drive/Dropbox can conflict or need extra apps on mobile; avoid running two sync methods on the same vault). Always keep an independent backup.

## 10. Migration

Importer (an official plugin made by the Obsidian team, installed from Community plugins) for Notion, Evernote, OneNote, Apple Notes, Google Keep and others; clean up after import (links, attachments folder, properties).

## Output

A vault structure tailored to the goal, templates ready to paste, query blocks, a short plugin list with reasons, a workflow (capture → process → link → review), and sync/backup recommendations.
