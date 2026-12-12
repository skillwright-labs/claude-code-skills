---
name: pandas-data-analysis
description: Analyse and clean data with Python pandas (and Polars where better), covering loading CSV, Excel, Parquet and SQL data, inspecting dtypes and missing values, cleaning and type conversion, dates and time zones, filtering with loc and query, groupby aggregations, merges and joins (with validation), pivot and melt, window and rolling calculations, string methods, categorical data, avoiding SettingWithCopyWarning and chained assignment, Copy-on-Write in pandas 2.x/3.0, vectorization instead of apply loops, memory and performance tips, plotting basics, and reproducible notebook workflows. Use when someone is working with a DataFrame, cleaning messy data, writing groupby or merge code, debugging pandas errors, or speeding up slow pandas code.
---

# pandas Data Analysis

## 1. Context

pandas version (`pd.__version__`: 2.x vs. 3.0 changes Copy-on-Write defaults and the default string dtype), data size (rows/columns, memory), source format, the goal (cleaning, summary, report, model input), and the full traceback. Ask for `df.head()`, `df.dtypes` and `df.shape` (with sensitive data removed) rather than guessing the structure.

## 2. Load and inspect

```python
import pandas as pd

df = pd.read_csv(
    "orders.csv",
    parse_dates=["ordered_at"],
    dtype={"customer_id": "string", "status": "category"},
)
df.info()
df.describe(include="all")
df.isna().sum().sort_values(ascending=False)
df.duplicated(subset=["order_id"]).sum()
```
Parquet for large or repeated loads (`pd.read_parquet`, preserves dtypes); `read_excel(sheet_name=…)`; `read_sql` with SQLAlchemy and parameterized queries; `usecols` and `chunksize` for big files.

## 3. Cleaning

```python
df = (
    df.rename(columns=str.lower)
      .assign(
          email=lambda d: d["email"].str.strip().str.lower(),
          amount=lambda d: pd.to_numeric(d["amount"].astype("string").str.replace(r"[$,]", "", regex=True), errors="coerce"),
          ordered_at=lambda d: pd.to_datetime(d["ordered_at"], utc=True),  # assumes naive times are UTC; else tz_localize first
      )
      .drop_duplicates(subset=["order_id"])
      .query("amount >= 0 or amount.isna()", engine="python")  # keep NaN amounts on purpose; decide below
)
```
Decide explicitly how to handle missing values (drop, fill with a meaningful value, or keep and flag); report how many rows each step removes; keep IDs and ZIP codes as strings (leading zeros); handle time zones explicitly (`tz_localize`, `tz_convert`).

## 4. Selection and assignment

Use `.loc[row_mask, "col"] = value` for conditional assignment; avoid chained indexing (`df[df.x > 0]["y"] = 1` doesn't modify `df`). In pandas 3.0 (and 2.x with Copy-on-Write enabled), every derived DataFrame behaves like a copy, so modify the original with `.loc` or reassign; `SettingWithCopyWarning` goes away under Copy-on-Write.

## 5. Groupby, pivot, merge

```python
summary = (
    df.groupby(["region", pd.Grouper(key="ordered_at", freq="MS")])
      .agg(orders=("order_id", "nunique"), revenue=("amount", "sum"), avg_order=("amount", "mean"))
      .reset_index()
)
wide = summary.pivot_table(index="ordered_at", columns="region", values="revenue", aggfunc="sum", fill_value=0)

merged = orders.merge(customers, on="customer_id", how="left", validate="many_to_one", indicator=True)
merged["_merge"].value_counts()   # check unmatched rows
```
`validate=` catches unexpected duplicate keys (row explosions); `indicator=True` shows join coverage; `melt` reverses pivots; `transform` returns group results aligned to rows (e.g. share of group total); `rolling`/`expanding`/`shift`/`pct_change` for time series (sort by time first).

## 6. Performance

Vectorize (column arithmetic, `np.where`, `np.select`, `.str` and `.dt` accessors) instead of `apply(axis=1)` and loops; use `category` for low-cardinality strings, downcast numerics, Parquet with column selection, `merge` on indexed or typed keys; for larger-than-memory or slow workloads consider Polars (lazy queries), DuckDB (SQL on files and DataFrames), or chunked processing.

## 7. Common errors

`KeyError` (column names with spaces/case: check `df.columns.tolist()`), `ValueError: cannot reindex on an axis with duplicate labels`, `TypeError` from mixed types in object columns, `MergeError` from `validate`, timezone-naive vs. aware comparisons, float precision in equality checks (`np.isclose`), and dates parsed as strings (check dtypes).

## 8. Output and reproducibility

Charts with `df.plot` or matplotlib/seaborn (labelled axes, units), export with `to_csv(index=False)`, `to_parquet`, or `to_excel`; keep analysis in a script or notebook that runs top to bottom, pin versions, and avoid mutating raw data (write cleaned copies).

## Output

Working pandas code with method chaining and comments, cleaning steps with row counts, validated merges, aggregated tables, explanations of errors with fixes, performance improvements, and notes on assumptions about the data.
