---
name: linux-command-line
description: Use the Linux and macOS command line confidently, covering navigation and file operations, permissions and ownership, finding files and text (find, grep, ripgrep), pipes and redirection, text processing (sed, awk, cut, sort, uniq, jq), processes and services (ps, top, systemctl, journalctl), disk and memory usage, networking checks (ss, curl, dig), SSH and keys, package managers, cron, and writing safe bash scripts. Use when someone needs a shell command, wants to understand a command, is debugging a server, or is writing a bash script.
---

# Linux Command Line

## 1. Context first

OS and distro (`cat /etc/os-release`, or macOS where BSD tools differ from GNU: `sed -i ''`, no `grep -P` by default), shell (bash, zsh), whether they have sudo, and whether it's a production server. **Explain any destructive command before giving it** and prefer a preview step.

## 2. Everyday commands

| Task | Command |
|---|---|
| Where am I / list | `pwd`, `ls -lah` |
| Disk usage | `df -h`, `du -sh * | sort -h` |
| Find files | `find . -name '*.log' -mtime +7`, or `fd` |
| Search text | `grep -rn 'pattern' .`, or `rg 'pattern'` |
| View files | `less file`, `head -n 50`, `tail -f app.log` |
| Copy/move | `cp -a src dst`, `mv`, `rsync -av --dry-run src/ dst/` |
| Archives | `tar -czf out.tar.gz dir/`, `tar -xzf file.tar.gz` |
| Permissions | `chmod 640 file`, `chown user:group file`, `ls -l` to check |
| Processes | `ps aux | grep name`, `top`/`htop`, `kill PID` (then `kill -9` only if needed) |
| Services (systemd) | `systemctl status nginx`, `sudo systemctl restart nginx`, `journalctl -u nginx -n 100 --no-pager` |
| Memory | `free -h` |
| Network | `sudo ss -tulpn` (listening ports; sudo to see other users' processes), `curl -I https://site`, `dig example.com`, `ping -c 4 host` |

## 3. Pipes and text processing

```bash
# Top 10 IPs in an nginx access log
awk '{print $1}' access.log | sort | uniq -c | sort -rn | head -10

# Replace text in files: preview, then edit with backups (macOS grep: use --null instead of -Z)
grep -rn 'old\.example\.com' config/
grep -rlZ 'old\.example\.com' config/ | xargs -0 sed -i.bak 's/old\.example\.com/new.example.com/g'
# remove the .bak files afterwards: include globs like *.conf* may load them

# Pretty-print and filter JSON
curl -s https://api.example.com/items | jq '.items[] | {id, name}'
```
`>` overwrites, `>>` appends, `2>&1` merges errors into output, `|` pipes. Quote variables and paths with spaces (`"$file"`). Use `xargs -0` with `find -print0` for odd filenames.

## 4. Safe bash scripts

```bash
#!/usr/bin/env bash
set -euo pipefail
IFS=$'\n\t'

backup_dir="/var/backups/app"
mkdir -p "$backup_dir"
tar -czf "$backup_dir/app-$(date +%F).tar.gz" /srv/app
find "$backup_dir" -name 'app-*.tar.gz' -mtime +14 -print -delete
```
Quote everything, use `[[ ]]` for tests, check required variables (`: "${VAR:?not set}"`), avoid parsing `ls`, use `mktemp` for temp files, add a `--dry-run` option for anything destructive, and run `shellcheck` on scripts.

## 5. SSH

`ssh-keygen -t ed25519 -C "label"`, `ssh-copy-id user@host`, `~/.ssh/config` host aliases, `scp`/`rsync -e ssh` for files. Keep private keys private (`chmod 600`), use a passphrase/agent, and disable password login on servers only after confirming key login works (keep a session open while testing).

## 6. Scheduling

`crontab -e` with absolute paths and logging: `0 3 * * * /usr/local/bin/backup.sh >> /var/log/backup.log 2>&1`; cron has a minimal environment. systemd timers are an alternative with better logging.

## 7. Danger zone

Double-check before `rm -rf` (never with an unset variable: `rm -rf "$dir/"*` with empty `$dir` hits `/`; write `rm -rf "${dir:?}/"*` so it aborts instead), `chmod -R 777`, `dd`, `mkfs`, `> file` (truncates), editing `/etc/fstab` or SSH config remotely (keep a second session), and `sudo` commands copied from the internet. Prefer `ls` / `--dry-run` / `echo` before running destructive versions.

## Output

The command(s) with a one-line explanation of each part, the expected output, a safer preview version for anything destructive, and notes on GNU vs. macOS differences when relevant.
