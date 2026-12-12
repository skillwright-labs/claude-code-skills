---
name: github-actions-ci
description: Write, secure, speed up and debug GitHub Actions workflows, covering workflow syntax (on, jobs, steps, needs, if, matrix, concurrency), triggers (push, pull_request, pull_request_target risks, workflow_dispatch, schedule, workflow_call), caching dependencies, artifacts, reusable workflows and composite actions, environments and deployment protection, secrets and the GITHUB_TOKEN permissions model, OIDC to cloud providers instead of long-lived keys, pinning actions to commit SHAs, script injection risks from untrusted inputs, self-hosted runner safety, job summaries and annotations, and common failures. Use when someone is creating or fixing a CI/CD pipeline on GitHub Actions, hardening workflow security, or making builds faster.
---

# GitHub Actions CI

## 1. Context

Repository language and build tool, what should run (lint, test, build, deploy), on which events, target environments, whether forks open PRs (security!), runner type (GitHub-hosted or self-hosted), and the failing run's log (expand the failing step; re-run with debug logging by setting the `ACTIONS_STEP_DEBUG` secret/variable to `true`).

## 2. A solid CI workflow

```yaml
name: CI
on:
  push:
    branches: [main]
  pull_request:

permissions:
  contents: read            # least privilege for GITHUB_TOKEN

concurrency:
  group: ci-${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: true   # cancel superseded runs on the same branch/PR

jobs:
  test:
    runs-on: ubuntu-latest
    timeout-minutes: 15
    strategy:
      fail-fast: false
      matrix:
        node: [22, 24]
    steps:
      - uses: actions/checkout@<full-commit-sha>   # vX.Y.Z: pin third-party and ideally all actions to SHAs
      - uses: actions/setup-node@<full-commit-sha>
        with:
          node-version: ${{ matrix.node }}
          cache: npm
      - run: npm ci
      - run: npm run lint
      - run: npm test -- --reporter=junit --outputFile=reports/junit.xml   # Vitest flags; for Jest use jest-junit
      - uses: actions/upload-artifact@<full-commit-sha>
        if: failure()
        with:
          name: test-reports-${{ matrix.node }}
          path: reports/
```
Replace `<full-commit-sha>` with the SHA of the release you choose (tools like Dependabot or Renovate keep pinned SHAs updated and annotate the version in a comment).

## 3. Security essentials

- **`permissions:`** at workflow or job level; default to `contents: read` and grant more per job (`pull-requests: write`, `id-token: write` for OIDC).
- **`pull_request_target`** runs with secrets and write tokens in the context of the base repo: never check out and run PR code from forks in it.
- **Script injection**: don't interpolate untrusted values (`${{ github.event.pull_request.title }}`, issue bodies, branch names) directly into `run:` scripts; pass them via `env:` and reference `"$TITLE"`.
- **Secrets**: never echo; GitHub masks registered secrets but not derived values; secrets aren't available to workflows from forks by default.
- **OIDC** (`id-token: write` + cloud trust policy) instead of long-lived cloud keys.
- **Third-party actions**: pin to SHAs, review what they do, prefer verified creators; enable Dependabot for `github-actions`.
- **Self-hosted runners**: never on public repos (fork PRs can run code on them); use ephemeral runners.

## 4. Speed

Dependency caching (`setup-*` actions' `cache:` or `actions/cache` keyed on lockfiles), `concurrency` cancellation, path filters (`paths:`/`paths-ignore:`) to skip irrelevant runs (if that workflow's check is required, a skipped workflow leaves the PR pending forever: filter at job level instead, e.g. with a changes-detection job, so the required job still reports), splitting jobs to run in parallel, matrix only where needed, larger runners for heavy builds, Docker layer caching (`docker/build-push-action` with `cache-from/cache-to: type=gha`), and test sharding.

## 5. Reuse

Reusable workflows (`on: workflow_call` with `inputs`/`secrets`) for shared pipelines across repos; composite actions for repeated step sequences; job outputs and `needs` to pass values; `$GITHUB_OUTPUT`, `$GITHUB_ENV` and `$GITHUB_STEP_SUMMARY` files (the old `set-output` command is deprecated).

## 6. Deployments

Separate deploy jobs gated by `needs`, `environment:` with protection rules (required reviewers, wait timers, branch restrictions) and environment-scoped secrets, `if: github.ref == 'refs/heads/main'`, and concurrency groups per environment to prevent overlapping deploys.

## 7. Common failures

- Works locally, fails in CI: missing env vars/secrets, different OS/case-sensitive paths, timezone/locale, no TTY, lockfile out of sync (`npm ci` fails).
- `Resource not accessible by integration` (403): insufficient `GITHUB_TOKEN` permissions.
- Workflow doesn't trigger: YAML syntax, wrong branch filters, workflow file not on the default branch (for `schedule`/`workflow_dispatch`), events created by `GITHUB_TOKEN` don't trigger new workflow runs (by design), except `workflow_dispatch`/`repository_dispatch`; use a GitHub App token or PAT when a chain is needed.
- Scheduled workflows are disabled after 60 days of repo inactivity in public repos, and may run late at busy times.
- Cache misses: key doesn't match, cache evicted (size limits), branch scoping (a run can restore caches from its own branch, the PR base branch and the default branch, not from sibling or child branches).
- Flaky tests: retries hide problems; quarantine and fix.
Validate locally with `actionlint`; test workflows with `act` where practical.

## Output

Complete workflow YAML with least-privilege permissions, pinned actions, caching and concurrency, security review findings with fixes, deployment job patterns, and a diagnosis of failed runs with the log lines to check.
