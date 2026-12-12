---
name: github-cli-workflows
description: Use the GitHub CLI (gh) for pull requests, issues, code review, releases, Actions runs, repo management, and the GitHub API from the terminal. Use when the user asks to create or review a PR, check CI status or failing GitHub Actions logs, triage issues, cut a release, search code or repos, or script GitHub tasks with gh api and jq.
---

# GitHub CLI Workflows

`gh` turns GitHub into terminal commands. Use it precisely: confirm **which account and repo** you're acting on, prefer read commands before write commands, and never perform outward-facing actions (merging, closing, commenting, releasing, deleting) unless the user asked for that specific action.

## 0. Preflight (always)

```bash
gh auth status            # which account is active? (multiple accounts are common)
gh repo view --json nameWithOwner -q .nameWithOwner   # which repo will commands target?
```

If more than one account is logged in, confirm the right one is active (`gh auth switch` changes it, so ask before switching). Use `-R owner/repo` to target a repo explicitly instead of relying on the current directory.

## 1. Pull requests

```bash
git push -u origin HEAD                    # push first, so gh pr create doesn't stop to ask where to push
gh pr create --fill --head "$(git branch --show-current)"     # title/body from commits
gh pr create --title "..." --body-file pr.md --base main --draft
gh pr list --state open --author @me
gh pr view 123 --comments                  # discussion
gh pr diff 123                             # the change
gh pr checks 123 --watch                   # CI status (use --watch only when asked to wait)
gh pr checkout 123                         # test locally
gh pr review 123 --approve                 # pick ONE of these three review commands
gh pr review 123 --request-changes -b "..."
gh pr review 123 --comment -b "..."
gh pr merge 123 --squash --delete-branch  # ONLY when the user explicitly asks
```

Write PR bodies with: **What** changed, **Why**, **How to test**, and **Risks/rollout notes**. Link issues with `Fixes #N` so they close automatically when the PR merges into the default branch.

## 2. CI / GitHub Actions debugging

```bash
gh run list --limit 10                     # recent runs
gh run list --branch my-branch --workflow ci.yml
gh run view <run-id>                       # jobs and status
gh run view <run-id> --log-failed          # only the failing steps' logs (start here)
gh run rerun <run-id> --failed             # rerun only failed jobs (ask first)
gh workflow run deploy.yml -f env=staging  # manual dispatch (ask first)
```

Debug method: read `--log-failed`, find the **first** error (later errors are usually consequences), reproduce the failing command locally, fix, push. Flaky test? Show evidence (passes on rerun, timing-dependent) before calling it flaky.

## 3. Issues

```bash
gh issue list --label bug --state open --limit 50
gh issue view 45 --comments
gh issue create --title "..." --body-file issue.md --label bug
gh issue edit 45 --add-label triage --add-assignee @me
gh issue close 45 --reason "not planned" -c "..."   # only when asked
```

Triage output: group issues as duplicates / needs-info / bug-confirmed / feature-request / stale, with a suggested label and one-line reason each. Propose changes and apply them only on confirmation.

## 4. Releases

```bash
gh release list
gh release create v1.4.0 --generate-notes --target main         # ask first
gh release create v1.4.0 dist/*.zip --notes-file CHANGELOG-1.4.md --draft
gh release download v1.4.0 -p '*.tar.gz'
```

Prefer `--draft` so the user can review before publishing.

## 5. Search and API

```bash
gh search repos "claude skills" --sort stars --limit 20
gh search code "createServer path:src" -R owner/repo
gh search issues "memory leak" --repo owner/repo --state open

gh api repos/{owner}/{repo}/pulls --paginate -q '.[].title'
gh api graphql -f query='query { viewer { login } }'
gh api -X PATCH repos/{owner}/{repo} -f description="..."   # write: ask first
```

- Use `--json fields` + `-q`/`--jq` for scriptable output (`gh pr list --json number,title,author -q '.[] | "\(.number) \(.title)"'`).
- Use `--paginate` for complete lists; mention rate limits for large scripts (`gh api rate_limit`).

## 6. Safety rules

- Read-only by default. Merging, closing, deleting, force-pushing, editing repo settings, rerunning deploy workflows, and publishing releases need an explicit request.
- Never print or paste tokens (`gh auth token`) into chat, files, or commits.
- `gh repo delete` and `gh release delete` are irreversible. Confirm the exact repo/tag name with the user first.
- When posting comments or reviews, show the exact text before posting.
