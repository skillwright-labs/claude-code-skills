---
name: git-version-control
description: Use Git confidently and recover from mistakes, covering everyday commits and branches, writing good commit messages, merging vs. rebasing, resolving merge conflicts, undoing things safely (restore, reset, revert, reflog), stashing, cherry-picking, interactive history cleanup, working with remotes and pull requests, .gitignore, large files, removing committed secrets, and team branching workflows. Use when someone is stuck in Git, needs to undo a commit, has a merge conflict, lost work, or wants a Git workflow for a team.
---

# Git Version Control

## 1. Look before acting

Run `git status` and `git log --oneline --graph -15 --all` first and read them with the person. Ask whether the commits in question are already **pushed and shared**: rewriting shared history (reset, rebase, amend, force-push) disrupts teammates. Before any risky operation, create a safety branch: `git branch backup/before-fix`.

## 2. Everyday flow

`git switch -c feature/x` → edit → `git add -p` (review hunks) → `git commit` → `git push -u origin feature/x` → pull request → merge. Keep commits small and focused. Commit message: imperative summary under ~50–72 characters ("Fix rounding in invoice totals"), blank line, then why the change was made.

## 3. Undo cheat sheet

| Situation | Command |
|---|---|
| Discard unstaged changes to a file | `git restore file` (irreversible for those edits) |
| Unstage a file | `git restore --staged file` |
| Fix the last commit message / add a forgotten file (not pushed) | `git commit --amend` |
| Undo last commit, keep changes (not pushed) | `git reset --soft HEAD~1` |
| Undo a commit that's already pushed | `git revert <sha>` (new commit that undoes it) |
| Throw away local commits (not pushed) | `git reset --hard <sha>` (check `git status` first: uncommitted work is lost) |
| Recover "lost" commits or a deleted branch | `git reflog`, then `git branch rescue <sha>` |
| Committed to the wrong branch (not pushed) | `git branch new-branch`; on the wrong branch `git stash` if dirty, `git reset --keep HEAD~N`; then `git switch new-branch`. Target branch already exists: `git switch target && git cherry-pick <first>^..<last>`. Already pushed: `git revert` instead |
| Squash the last 3 commits (not pushed) | `git reset --soft HEAD~3 && git commit -m "..."` (no interactive editor needed) |
| Save work temporarily | `git stash push -m "msg"`, `git stash pop` |

## 4. Merge vs. rebase

Merge preserves history with a merge commit; rebase replays your commits on top of the target for a linear history. Rule: rebase your own unpushed/private branches freely (`git pull --rebase`, `git rebase main`); don't rebase branches others have based work on. After rebasing a pushed personal branch, use `git push --force-with-lease --force-if-includes` (Git 2.30+; never plain `--force`; tools that fetch in the background can defeat a bare `--force-with-lease`). Follow the team's convention (squash merges, merge commits or rebase merges).

## 5. Merge conflicts

1. `git status` lists conflicted files.
2. In each, the `<<<<<<<`, `=======`, `>>>>>>>` markers show both sides; decide the correct combined result (often a mix), remove the markers.
3. Run tests, `git add file`, then `git commit` (merge) or `git rebase --continue`.
4. Bail out with `git merge --abort` / `git rebase --abort`.
Use `git diff`, `git log --merge`, a merge tool, and `git config --global merge.conflictstyle zdiff3` (Git 2.35+; `diff3` on older versions) to see the original text too.

## 6. Cleaning history (unpushed or personal branches)

`git rebase -i HEAD~5` to squash, reword, reorder or drop commits; `git commit --fixup <sha>` + `git rebase -i --autosquash main` (non-interactively: `GIT_SEQUENCE_EDITOR=: git rebase -i --autosquash main`). `git cherry-pick <sha>` to copy a commit to another branch.

## 7. Secrets and large files

A committed secret is compromised once pushed: **revoke/rotate it first**, then remove it from history with `git filter-repo` (separate install, e.g. `pip install git-filter-repo`; it removes the `origin` remote as a safety measure) or BFG and coordinate a force-push with collaborators; platforms may also cache it (contact support for removal). Prevent with `.gitignore`, pre-commit secret scanners (gitleaks), and push protection. Large binaries: Git LFS; never commit `node_modules`, builds or `.env` files.

## 8. Team workflows

Trunk-based (short-lived branches, frequent merges, feature flags) or GitHub Flow (branch → PR → review → merge to main → deploy) suit most teams; GitFlow for scheduled releases with multiple supported versions. Protect `main` (required reviews, status checks), use conventional commits if the team generates changelogs.

## Output

The exact commands in order with what each does, a check command to confirm the state afterwards, a safety backup step before destructive commands, and a warning whenever history that may be shared would be rewritten.
