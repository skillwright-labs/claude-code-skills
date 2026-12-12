---
name: python-automation
description: Automate repetitive computer tasks with Python scripts, including renaming and organizing files, processing CSV/Excel/PDF files, web scraping and APIs, sending reports, browser automation, and scheduling scripts to run automatically on Windows, macOS or Linux. Use when someone wants to automate a boring task, write a script to process files, pull data from a website or API, or run something on a schedule, especially non-programmers.
---

# Python Automation

## 1. Understand the task

What happens today step by step, inputs (where files come from, formats, sample), outputs, how often, which OS, and whether Python is installed (`python --version` / `py --version` on Windows). For non-programmers, explain how to run the script in plain steps.

## 2. Script structure

```python
"""Rename scanned invoices to YYYY-MM-DD_vendor.pdf. Usage: python rename_invoices.py <folder> [--apply]"""
import argparse, logging
from pathlib import Path

logging.basicConfig(level=logging.INFO, format="%(message)s")

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", type=Path)
    parser.add_argument("--apply", action="store_true", help="actually make changes (default: dry run)")
    args = parser.parse_args()
    for path in sorted(args.folder.glob("*.pdf")):
        new_name = path.name.lower().replace(" ", "_")  # replace with the real rule
        if new_name != path.name:
            logging.info("%s -> %s", path.name, new_name)
            if args.apply:
                path.rename(path.with_name(new_name))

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
| Email | `smtplib` + `email.message` (use an app password or provider API) |
| Images | `Pillow` |
| Dates | `datetime`, `zoneinfo` |

Install with a virtual environment: `python -m venv .venv`, activate, `pip install ...`, and save `pip freeze > requirements.txt`.

## 4. Scraping and APIs responsibly

Prefer an official API or data export. Check the site's terms and robots.txt, don't scrape behind logins or bypass paywalls/CAPTCHAs, add delays between requests, identify a reasonable User-Agent, and cache results instead of re-downloading.

## 5. Scheduling

- **Windows**: Task Scheduler (Create Basic Task → program `C:\path\.venv\Scripts\python.exe`, argument the script path, "Start in" the script folder).
- **macOS/Linux**: `crontab -e` with absolute paths, e.g. `0 8 * * 1-5 /home/me/proj/.venv/bin/python /home/me/proj/report.py >> /home/me/proj/report.log 2>&1`; on macOS, `launchd` is the native option and cron may need Full Disk Access for protected folders.
- Cloud: GitHub Actions `schedule` (cron in UTC) for scripts that don't need local files.
Always log to a file and test the exact command the scheduler will run.

## 6. Safety

Back up before bulk changes, test on a copy of the folder, confirm before deleting anything, and handle errors so one bad file doesn't stop the whole run (catch, log, continue, summarize failures at the end).

## Output

The complete script, the install command for dependencies, how to run it (dry run first, then `--apply`), and how to schedule it if needed.
