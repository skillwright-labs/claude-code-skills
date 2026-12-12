---
name: bash-scripting
description: Write, review and debug robust Bash shell scripts, covering safe defaults (set -euo pipefail and its caveats), quoting and word splitting, variables and parameter expansion, conditionals and [[ ]], loops over files and lines safely, functions and local variables, arguments and getopts, exit codes and error handling with trap, temporary files and cleanup, here-docs, arrays and associative arrays, process substitution, portability (POSIX sh vs. Bash, macOS Bash 3.2, GNU vs. BSD tools), ShellCheck, logging, and when to switch to Python. Use when someone is writing or fixing a shell script, automating tasks in a terminal, debugging quoting or "command not found" errors, or reviewing CI shell steps.
---

# Bash Scripting

## 1. Context

Target shell and OS (`bash --version`; macOS ships Bash 3.2 by default with zsh as the login shell; Alpine/BusyBox and Debian's `/bin/sh` (dash) are POSIX sh, not Bash), where it runs (CI, cron, container, interactive), inputs, and the exact error. Use `#!/usr/bin/env bash` for Bash scripts and don't use Bash features under `#!/bin/sh`.

## 2. A solid template

```bash
#!/usr/bin/env bash
set -Eeuo pipefail

usage() {
  echo "Usage: ${0##*/} [-n] -d DIR" >&2
  exit 2
}

log() { printf '%s %s\n' "$(date '+%H:%M:%S')" "$*" >&2; }

dry_run=false
dir=""
while getopts ":nd:" opt; do
  case "$opt" in
    n) dry_run=true ;;
    d) dir="$OPTARG" ;;
    *) usage ;;
  esac
done
shift $((OPTIND - 1))
[[ -n "$dir" && -d "$dir" ]] || usage

tmp="$(mktemp -d)"
trap 'rm -rf -- "$tmp"' EXIT

count=0
while IFS= read -r -d '' file; do
  if "$dry_run"; then
    log "would compress: $file"
  else
    [[ -e "$file.gz" ]] && continue   # gzip exits 2 if the .gz exists
    gzip -k -- "$file"
  fi
  count=$((count + 1))
done < <(find "$dir" -type f -name '*.log' -mtime +7 -print0)

log "processed $count file(s)"
```

## 3. Quoting (the most common bug source)

Quote every expansion: `"$var"`, `"$@"`, `"$(cmd)"`. Unquoted variables undergo word splitting and globbing (filenames with spaces or `*` break scripts). Use `--` before filenames that might start with `-`. Use `"${array[@]}"` for arrays. Single quotes are literal; double quotes allow expansion.

## 4. `set -euo pipefail` caveats

`-e` does not trigger inside conditions (`if`, `&&`, `||`), in functions called from conditions, or for commands in command substitutions in some contexts; `local var=$(cmd)` masks the exit code (declare first, then assign); `(( expr ))` returns non-zero when the expression evaluates to 0, e.g. `((count++))` when count is 0 (post-increment yields the old value), so use `count=$((count + 1))`; the exit status of a `< <(cmd)` producer is ignored even with `set -e`/`pipefail`; `-u` errors on unset variables (use `${VAR:-default}`); `pipefail` makes a pipeline fail if any part fails (`grep` with no matches returns 1: handle it with `|| true` deliberately). Explicit error checks are still wise for important steps.

## 5. Core constructs

- Tests: `[[ -f $f ]]`, `[[ $a == "$b" ]]`, `[[ $s =~ ^[0-9]+$ ]]`, numeric `(( n > 5 ))`.
- Parameter expansion: `${var:-default}`, `${var:?message}`, `${file%.txt}`, `${path##*/}`, `${s//old/new}`, `${#s}`.
- Reading lines: `while IFS= read -r line; do …; done < file` (never `for line in $(cat file)`).
- Find with spaces/newlines: `-print0` with `read -d ''` or `xargs -0`.
- Arrays: `files=("a b" c)`, `for f in "${files[@]}"`, associative arrays `declare -A map` (Bash 4+).
- Functions: `local` variables, return status codes (0 = success), output via stdout.
- Here-docs: `<<'EOF'` (no expansion) vs. `<<EOF`.

## 6. Errors and cleanup

`trap '…' EXIT` for cleanup, `trap 'echo "error on line $LINENO" >&2' ERR` with `set -E` for diagnostics, messages to stderr, meaningful exit codes, `mktemp` for temporary files (never fixed paths in /tmp), check required commands with `command -v jq >/dev/null || { echo "jq required" >&2; exit 1; }`.

## 7. Portability

GNU vs. BSD differences (`sed -i` needs `''` on macOS, `date`, `readlink -f`, `grep -P`), POSIX sh lacks `[[ ]]`, arrays, `local` (widely supported but not POSIX), process substitution and `pipefail` (added to POSIX in 2024 but not in every sh). For complex logic, data structures, JSON or heavy string processing, recommend Python.

## 8. Security

Never `eval` untrusted input; validate arguments; avoid putting secrets in command-line arguments (visible in process lists) or `set -x` output; `umask 077` for sensitive files; `rm -rf "${dir:?}/"*` patterns to avoid deleting `/` when a variable is empty.

## 9. Debugging and linting

`bash -n script.sh` (syntax), `bash -x` or `set -x` (trace), **ShellCheck** for nearly every common bug, `shfmt` for formatting, and bats-core for tests.

## Output

A complete script with strict mode, usage, argument parsing, quoting, cleanup and logging; explanations of bugs with fixes; portability notes for the target environment; and ShellCheck-clean code.
