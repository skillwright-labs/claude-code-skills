#!/usr/bin/env python3
"""Quick data profiler for exploratory data analysis.

Usage: python profile_data.py <file> [--sheet NAME] [--max-cols N]
Supports CSV, TSV, TXT (delimiter sniffed), Excel (.xlsx/.xlsm via openpyxl, .xls via xlrd),
Parquet (pyarrow), JSON/JSONL (nested fields are flattened).
"""
import argparse
import csv
import sys
from pathlib import Path

try:
    import pandas as pd
except ImportError:
    sys.exit("pandas is required: pip install pandas")

DATETIME_KINDS = ["datetime", "datetimetz"]


def read_csv_any_encoding(path: Path) -> "pd.DataFrame":
    for enc in ("utf-8-sig", "latin-1"):
        try:
            df = pd.read_csv(path, sep=None, engine="python", encoding=enc)
            if all(str(c).startswith("Unnamed") for c in df.columns):
                # sniffer picked a nonsense delimiter (common for one-column files)
                df = pd.read_csv(path, encoding=enc)
            return df
        except UnicodeDecodeError:
            continue
        except csv.Error:
            # delimiter sniffing failed (e.g. a single column): fall back to comma
            return pd.read_csv(path, encoding=enc)
    sys.exit("Could not decode the file as UTF-8 or Latin-1.")


def load(path: Path, sheet=None) -> "pd.DataFrame":
    ext = path.suffix.lower()
    if ext in (".csv", ".tsv", ".txt"):
        return read_csv_any_encoding(path)
    if ext in (".xlsx", ".xlsm", ".xls"):
        sheets = pd.ExcelFile(path).sheet_names
        if len(sheets) > 1:
            print(f"Workbook sheets: {sheets}  (profiling: {sheet or sheets[0]}; use --sheet to choose)\n")
        return pd.read_excel(path, sheet_name=sheet or 0)
    if ext == ".parquet":
        return pd.read_parquet(path)
    if ext in (".json", ".jsonl"):
        import json

        text = path.read_text(encoding="utf-8", errors="replace").strip()
        try:
            records = json.loads(text)
        except json.JSONDecodeError:
            records = [json.loads(line) for line in text.splitlines() if line.strip()]
        if isinstance(records, dict):
            # {"data": [...]} style: use the first list value, else treat as one record
            lists = [v for v in records.values() if isinstance(v, list)]
            records = lists[0] if lists else [records]
        return pd.json_normalize(records)
    sys.exit(f"Unsupported file type: {ext}")


def make_hashable(df: "pd.DataFrame") -> "pd.DataFrame":
    """Lists/dicts in cells break duplicate and unique counts; stringify those columns."""
    for c in df.columns:
        if df[c].dtype == object and df[c].map(lambda v: isinstance(v, (list, dict, set))).any():
            df[c] = df[c].map(lambda v: str(v) if isinstance(v, (list, dict, set)) else v)
    return df


def is_text(s: "pd.Series") -> bool:
    return s.dtype == object or pd.api.types.is_string_dtype(s)


def looks_numeric_text(s: "pd.Series") -> float:
    """Share of non-null text values that become numbers after stripping $ , % and spaces."""
    vals = s.dropna().astype(str).str.strip()
    if vals.empty:
        return 0.0
    cleaned = vals.str.replace(r"[$,%\s]", "", regex=True)
    return pd.to_numeric(cleaned, errors="coerce").notna().mean()


def looks_date_text(s: "pd.Series") -> float:
    vals = s.dropna().astype(str).head(500)
    if vals.empty:
        return 0.0
    try:
        parsed = pd.to_datetime(vals, errors="coerce", format="mixed")
    except (TypeError, ValueError):
        return 0.0
    return parsed.notna().mean()


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("file")
    ap.add_argument("--sheet")
    ap.add_argument("--max-cols", type=int, default=60)
    args = ap.parse_args()

    path = Path(args.file)
    if not path.exists():
        sys.exit(f"File not found: {path}")
    if path.stat().st_size == 0:
        sys.exit(f"File is empty: {path}")
    try:
        df = load(path, args.sheet)
    except pd.errors.EmptyDataError:
        sys.exit(f"No data found in {path}")
    df = make_hashable(df)
    n = len(df)

    print(f"# Profile: {path.name}")
    print(f"Rows: {n:,}   Columns: {df.shape[1]}")
    full_dupes = int(df.duplicated().sum()) if n else 0
    print(f"Fully duplicated rows: {full_dupes:,}" + (f" ({full_dupes / n:.1%})" if n else ""))
    mem = df.memory_usage(deep=True).sum() / 1e6
    print(f"Memory: {mem:.1f} MB\n")
    if n == 0:
        print("No rows to profile (header only).")
        return

    cols = list(df.columns)[: args.max_cols]
    if df.shape[1] > args.max_cols:
        print(f"(showing first {args.max_cols} of {df.shape[1]} columns)\n")

    print("## Columns")
    print(f"{'column':30} {'dtype':14} {'missing':>9} {'unique':>8}  notes")
    notes_all = []
    for c in cols:
        s = df[c]
        miss = s.isna().mean()
        nunique = s.nunique(dropna=True)
        notes = []
        if nunique == 0:
            notes.append("ALL NULL")
        elif nunique == 1 and s.isna().any():
            notes.append("one value + blanks (flag-like column?)")
        elif nunique == 1:
            notes.append("CONSTANT")
        is_dt = pd.api.types.is_datetime64_any_dtype(s)
        if nunique == n and s.notna().all() and not is_dt:
            notes.append("likely ID / unique key")
        if is_text(s) and nunique > 0:
            num_share = looks_numeric_text(s)
            if num_share > 0.9:
                notes.append(f"numbers stored as text ({num_share:.0%})")
            elif looks_date_text(s) > 0.9:
                notes.append("dates stored as text")
            else:
                stripped = s.dropna().astype(str)
                variants = stripped.str.strip().str.lower().nunique()
                if variants < stripped.nunique():
                    notes.append(f"case/whitespace variants ({stripped.nunique()}->{variants})")
        if 0.5 < miss < 1:
            notes.append("mostly missing")
        name = str(c)[:30]
        print(f"{name:30} {str(s.dtype):14} {miss:>8.1%} {nunique:>8,}  {'; '.join(notes)}")
        if notes:
            notes_all.append((c, notes))
    print()

    num = df[cols].select_dtypes("number", exclude=["timedelta"])
    num = num.loc[:, num.notna().any()]
    if not num.empty:
        print("## Numeric summary")
        desc = num.describe(percentiles=[0.05, 0.5, 0.95]).T
        q1, q3 = num.quantile(0.25), num.quantile(0.75)
        iqr = q3 - q1
        desc["outliers_iqr"] = ((num < (q1 - 1.5 * iqr)) | (num > (q3 + 1.5 * iqr))).sum()
        desc["negatives"] = (num < 0).sum()
        with pd.option_context("display.width", 200, "display.max_columns", 20, "display.float_format", "{:,.3g}".format):
            print(desc[["count", "mean", "std", "min", "5%", "50%", "95%", "max", "outliers_iqr", "negatives"]])
        print()

    cat = df[cols].select_dtypes(exclude=["number", "timedelta"] + DATETIME_KINDS)
    if not cat.empty:
        print("## Top values (categorical / text columns)")
        for c in cat.columns:
            vc = df[c].value_counts(dropna=True).head(5)
            if vc.empty:
                continue
            top = ", ".join(f"{str(k)[:25]!r}: {v:,}" for k, v in vc.items())
            print(f"- {str(c)[:30]}: {top}")
        print()

    dt = df[cols].select_dtypes(DATETIME_KINDS)
    if not dt.empty:
        print("## Date ranges")
        for c in dt.columns:
            print(f"- {c}: {df[c].min()} -> {df[c].max()}")
        print()

    print("## Issues to review")
    if not notes_all and not full_dupes:
        print("- none flagged automatically (still check units, granularity and impossible values)")
    if full_dupes:
        print(f"- {full_dupes:,} fully duplicated rows")
    for c, notes in notes_all:
        print(f"- {c}: {'; '.join(notes)}")


if __name__ == "__main__":
    main()
