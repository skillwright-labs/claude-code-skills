---
name: polars-duckdb
description: Analyze data fast with Polars and DuckDB instead of slow pandas workflows, covering when each fits (Polars DataFrame API with lazy queries; DuckDB in-process SQL over files and dataframes), reading CSV, Parquet, JSON and Excel efficiently, querying files directly and remote files on S3 or HTTP, lazy evaluation and query optimization, expressions (select, with_columns, filter, group_by, agg, window functions with over, joins, pivots), translating pandas code to Polars, SQL patterns in DuckDB (QUALIFY, PIVOT, ASOF joins, GROUP BY ALL), larger-than-memory processing and streaming, converting to Parquet and partitioning, interop with pandas, Arrow and NumPy, plotting and notebooks, performance tips, and common errors. Use when someone's pandas code is slow or runs out of memory, wants to query large CSV or Parquet files, is learning Polars, or wants SQL on local data files.
---

# Polars and DuckDB

## 1. Context

Data size and format, where it lives (local files, S3, database), current tools (pandas? SQL?), the analysis goal, and environment (notebook, script, pipeline). Both are free, open source, multi-threaded and much faster than pandas for many workloads.

**Pick**: Polars if they like a DataFrame API in Python (or Rust); DuckDB if they prefer SQL or want to query files directly; they work well together (DuckDB can query Polars DataFrames and return them).

## 2. Polars basics

```python
import polars as pl

df = (
    pl.scan_parquet("sales/*.parquet")             # lazy: nothing read yet
      .filter(pl.col("date") >= pl.date(2026, 1, 1))
      .with_columns((pl.col("price") * pl.col("qty")).alias("revenue"))
      .group_by("region", "product")
      .agg(
          pl.col("revenue").sum().alias("total_revenue"),
          pl.col("order_id").n_unique().alias("orders"),
      )
      .sort("total_revenue", descending=True)
      .collect()                                    # optimize + execute
)
```
- Prefer **lazy** (`scan_*` + `collect()`): projection/predicate pushdown reads only needed columns/rows.
- Expressions are the core: `pl.col`, `pl.when().then().otherwise()`, `.over("group")` for window functions, `.str`, `.dt`, `.list` namespaces.
- No index; operations are column-based; avoid Python row loops and `map_elements` (slow) when an expression exists.
- `df.join(other, on="id", how="left")`, `pivot`, `unpivot`, `group_by_dynamic` for time buckets, `join_asof`.

## 3. pandas → Polars cheat sheet

| pandas | Polars |
|---|---|
| `df[df.x > 5]` | `df.filter(pl.col("x") > 5)` |
| `df["y"] = df.x * 2` | `df.with_columns((pl.col("x") * 2).alias("y"))` |
| `df.groupby("k").agg({"v": "sum"})` | `df.group_by("k").agg(pl.col("v").sum())` |
| `df.sort_values("v", ascending=False)` | `df.sort("v", descending=True)` |
| `df.merge(o, on="id", how="left")` | `df.join(o, on="id", how="left")` |
| `df.groupby("k")["v"].transform("mean")` | `pl.col("v").mean().over("k")` |
| `df.apply(f, axis=1)` | expressions; `map_elements` only as last resort |

## 4. DuckDB basics

```python
import duckdb
con = duckdb.connect()   # in-memory; or duckdb.connect("analytics.duckdb")

con.sql("""
    SELECT region, product, sum(price * qty) AS revenue
    FROM 'sales/*.parquet'
    WHERE date >= DATE '2026-01-01'
    GROUP BY ALL
    ORDER BY revenue DESC
""").pl()                # → Polars DataFrame (.df() for pandas, .to_arrow_table() for an Arrow table)
```
- Query CSV/Parquet/JSON files directly by path or glob; `read_csv('f.csv', auto_detect=true)`.
- Query a Python DataFrame variable by name in SQL (replacement scans).
- Remote files: `INSTALL httpfs; LOAD httpfs;` (often auto-loaded) then `FROM 's3://bucket/path/*.parquet'` with credentials via `CREATE SECRET`.
- Handy SQL: `GROUP BY ALL`, `QUALIFY` (filter window results), `PIVOT`/`UNPIVOT`, `ASOF JOIN`, `EXCLUDE`/`REPLACE` in `SELECT *`, `SUMMARIZE table` for quick profiling.
- DuckDB CLI for SQL work without Python; also usable from R, Node, Java, Rust, and in the browser (DuckDB-Wasm).

## 5. Larger-than-memory data

DuckDB spills to disk automatically for big joins/aggregations (set `temp_directory` and `memory_limit` if needed). Polars: lazy queries with the streaming engine (`collect(engine="streaming")` in recent versions; check your version's API) process data in batches. Both benefit from Parquet over CSV.

## 6. File formats

Convert repeatedly-used CSVs to **Parquet** (columnar, compressed, typed): `pl.read_csv("big.csv").write_parquet("big.parquet")` or `COPY (FROM 'big.csv') TO 'big.parquet' (FORMAT parquet)`. Partition large datasets by commonly filtered columns (`PARTITION_BY (year, month)` in DuckDB; hive-style folders) for pruning. Specify schemas/dtypes for messy CSVs (`schema_overrides` in Polars; `types` in DuckDB `read_csv`).

## 7. Interop

`pl.from_pandas(pdf)` / `df.to_pandas()` (requires pyarrow); Arrow zero-copy between Polars and DuckDB; plotting via `df.plot` (Polars uses Altair) or convert to pandas for libraries expecting it; scikit-learn accepts Polars in recent versions or via `to_numpy()`.

## 8. Performance tips

Filter and select early (lazy handles this), avoid row-wise Python functions, use categorical/enum types for repeated strings, Parquet with statistics, appropriate data types (Int32 vs Int64, dates not strings), and inspect plans: `lf.explain()` in Polars, `EXPLAIN ANALYZE` in DuckDB.

## 9. Common errors

- Polars `ColumnNotFoundError` or `SchemaError`: typos, case sensitivity, or mismatched schemas across files (use `how="diagonal"` concat or cast first).
- Polars `ComputeError` parsing CSV: inconsistent types in a column; increase `infer_schema_length` or set dtypes.
- Duplicate column names after joins: non-key columns get a `_right` suffix; rename explicitly.
- DuckDB `Conversion Error` / `Invalid Input`: CSV sniffing guessed wrong types; set `types` or `all_varchar=true` then cast.
- Out of memory in eager Polars: switch to lazy/streaming or DuckDB.
- Chained pandas habits (`inplace=True`, index alignment) don't exist; reassign results.

## Output

A tool recommendation, working Polars and/or DuckDB code for their data and question, a pandas-to-Polars translation of their existing code, file format and partitioning advice, memory strategies for large data, and fixes for their errors.
