---
name: python-automation
description: Automate repetitive computer tasks with Python scripts, including renaming and organizing files, processing CSV/Excel/PDF files, web scraping and APIs, sending reports, browser automation, and scheduling scripts to run automatically on Windows, macOS or Linux. Use when someone wants to automate a boring task, write a script to process files, pull data from a website or API, or run something on a schedule, especially non-programmers.
---

# Python Automation

## 1. Understand the task

What happens today step by step, inputs (where files come from, formats, sample), outputs, how often, which OS, and whether Python is installed (`python --version` / `py --version` on Windows). For non-programmers, explain how to run the script in plain steps.

## 2. Script structure

```python
"""Rename PDFs in a folder (the rule below is a placeholder: lowercase + underscores).
Usage: python rename_pdfs.py <folder> [--apply]"""
import argparse, logging
from pathlib import Path

logging.basicConfig(level=logging.INFO, format="%(message)s")

def new_name_for(path: Path) -> str:
    return path.name.lower().replace(" ", "_")  # replace with the real rule

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", type=Path)
    parser.add_argument("--apply", action="store_true", help="actually make changes (default: dry run)")
    args = parser.parse_args()
    failures = []
    pdfs = sorted(p for p in args.folder.iterdir() if p.is_file() and p.suffix.lower() == ".pdf")
    for path in pdfs:
        target = path.with_name(new_name_for(path))
        if target.name == path.name:
            continue
        if target.exists() and not target.samefile(path):  # never overwrite another file
            logging.warning("SKIP %s: %s already exists", path.name, target.name)
            continue
        logging.info("%s -> %s", path.name, target.name)
        if args.apply:
            try:
                path.rename(target)
            except OSError as exc:
                failures.append((path.name, exc))
    for name, exc in failures:
        logging.error("FAILED %s: %s", name, exc)

if __name__ == "__main__":
    main()
```
Principles: **dry run by default** for anything that moves, renames, deletes or sends; `pathlib` for paths (works on every OS); log what happened; never overwrite without checking (`if target.exists()`); keep config (folders, emails) at the top or in a config file, and secrets in environment variables, not in the script.

## 3. Common building blocks

| Task | Library |
|---|---|
| Files and folders | `pathlib`, `shutil` (copy/move), `zipfile` |
| CSV / Excel | `csv`, `pandas` (+ `openpyxl` for .xlsx) |
| PDF | `pypdf` (split/merge/text), `pdfplumber` (tables) |
| Word / PowerPoint | `python-docx`, `python-pptx` |
| HTTP APIs | `requests` or `httpx`; respect rate limits, handle errors and pagination |
| Web scraping | `requests` + `beautifulsoup4`; Playwright for JavaScript-heavy sites |
| Email | `smtplib` + `email.message` (Gmail app passwords need 2-Step Verification; Microsoft accounts increasingly require OAuth, so a provider API may be simpler) |
| Images | `Pillow` |
| Dates | `datetime`, `zoneinfo` |

Install with a virtual environment: `python -m venv .venv`, activate, `pip install ...`, and save `pip freeze > requirements.txt`.

## 4. Scraping and APIs responsibly

Prefer an official API or data export. Check the site's terms and robots.txt, don't scrape behind logins or bypass paywalls/CAPTCHAs, add delays between requests, identify a reasonable User-Agent, and cache results instead of re-downloading.

## 5. Scheduling

- **Windows**: Task Scheduler (Create Basic Task → program `C:\path\.venv\Scripts\python.exe`, argument the script path, "Start in" the script folder).
- **Windows tip**: use `pythonw.exe` to run without a console window; if activating the venv in PowerShell is blocked, run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` or call the venv's python.exe directly.
- **macOS/Linux**: `crontab -e` with absolute paths, e.g. `0 8 * * 1-5 /home/me/proj/.venv/bin/python /home/me/proj/report.py >> /home/me/proj/report.log 2>&1`; on macOS, `launchd` is the native option (a plist in `~/Library/LaunchAgents` with `ProgramArguments` and `StartCalendarInterval`, loaded with `launchctl bootstrap gui/$(id -u) <plist>`), and cron may need Full Disk Access for protected folders.
- Cloud: GitHub Actions `schedule` (cron in UTC) for scripts that don't need local files. It runs from the default branch only, can be delayed under load, has a 5-minute minimum interval, and is disabled after 60 days without activity in public repos. Store secrets as repository secrets.
Always log to a file and test the exact command the scheduler will run.

## 6. Safety

Back up before bulk changes, test on a copy of the folder, confirm before deleting anything, and handle errors so one bad file doesn't stop the whole run (catch, log, continue, summarize failures at the end).

## Output

The complete script, the install command for dependencies, how to run it (dry run first, then `--apply`), and how to schedule it if needed.
