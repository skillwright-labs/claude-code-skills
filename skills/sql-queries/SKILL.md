---
name: sql-queries
description: Write, explain, debug and optimize SQL for PostgreSQL, MySQL, SQLite, SQL Server, BigQuery and Snowflake, covering joins, aggregations, window functions, CTEs, date handling, NULL pitfalls, deduplication, pivoting, query plans and indexes, and safe data changes. Use when someone needs a SQL query written or fixed, wants to understand a query, gets wrong numbers from a query, or has a slow query.
---

# SQL Queries

## 1. Before writing

- Which database (syntax differs: dates, string functions, `LIMIT` vs `TOP`, `ILIKE`, `QUALIFY`)?
- The tables, columns and **grain** (what one row means) of each table. Ask for the schema (`\d table` in psql, `DESCRIBE`, or `information_schema.columns`) or a few sample rows rather than guessing column names.
- The exact question, including time zone and date range boundaries.

## 2. Write clearly

- CTEs (`WITH`) to build the answer step by step; one purpose per CTE; meaningful names.
- Explicit `JOIN ... ON`; qualify columns with table aliases; list columns instead of `SELECT *` in final queries.
- Date ranges as half-open intervals: `created_at >= '2026-01-01' AND created_at < '2026-02-01'` (works for timestamps; `BETWEEN` misses most of the last day).
- Comment non-obvious business logic.

## 3. Correctness traps

- **Join fan-out**: joining a one-to-many table before aggregating inflates sums. Aggregate in a CTE first, or check row counts before/after joins.
- **NULLs**: `col = NULL` is never true (use `IS NULL`); `NOT IN (subquery)` returns nothing if the subquery has a NULL, so prefer `NOT EXISTS`; `COUNT(col)` skips NULLs, `COUNT(*)` doesn't; `AVG` ignores NULLs.
- **LEFT JOIN turned INNER**: a `WHERE` filter on the right table's columns removes unmatched rows; move it into the `ON` clause.
- **Integer division**: `1/2 = 0` in Postgres, SQL Server and SQLite (MySQL gives 0.5, BigQuery returns FLOAT64, Snowflake a decimal); cast: `1.0 * a / b` or `a::numeric / b`; guard zero with `NULLIF(b, 0)`.
- **Time zones**: store UTC, convert for reporting (`AT TIME ZONE`), and be explicit about which day boundary is used.
- **Duplicates**: `DISTINCT` hiding a bad join; find duplicates with `GROUP BY key HAVING COUNT(*) > 1`.

## 4. Useful patterns

```sql
-- Latest row per customer (Postgres; also works in most databases with ROW_NUMBER)
SELECT *
FROM (
  SELECT o.*, ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY created_at DESC) AS rn
  FROM orders o
) t
WHERE rn = 1;

-- Running total and month-over-month change
SELECT month, revenue,
       SUM(revenue) OVER (ORDER BY month) AS running_total,
       revenue - LAG(revenue) OVER (ORDER BY month) AS mom_change
FROM monthly_revenue;
```
Other patterns: conditional aggregation for pivots (`SUM(CASE WHEN status='paid' THEN amount END)`), `COALESCE` for defaults, gaps-and-islands with `ROW_NUMBER` differences, calendar tables or generated dates to include days with zero activity (`GENERATE_SERIES` in Postgres and SQL Server 2022+; `GENERATE_DATE_ARRAY` + `UNNEST` in BigQuery; `GENERATOR` in Snowflake; a recursive CTE in MySQL/SQLite), `QUALIFY` in Snowflake/BigQuery to filter window results.

## 5. Performance

- Read the plan: `EXPLAIN ANALYZE` (Postgres; it actually runs the query, so be careful with writes), `EXPLAIN` / `EXPLAIN ANALYZE` (MySQL 8.0.18+; ANALYZE also executes), `EXPLAIN QUERY PLAN` (SQLite), actual execution plan (SQL Server), the query profile (BigQuery/Snowflake).
- Look for full scans on large tables, row-estimate errors, sorts spilling to disk, and nested loops over large inputs.
- Indexes on columns used in selective `WHERE`, `JOIN` and `ORDER BY` clauses; composite index column order matters (equality columns first). Don't wrap indexed columns in functions in `WHERE` (`WHERE DATE(created_at) = ...` can't use a plain index).
- Warehouses (BigQuery/Snowflake): select only needed columns, filter on partition/cluster columns; cost scales with data scanned.

## 6. Changing data safely

Run the `SELECT` with the same `WHERE` first and check the row count; wrap `UPDATE`/`DELETE` in a transaction (`BEGIN; ... ; ROLLBACK;` until you're sure, then `COMMIT`; SQL Server uses `BEGIN TRANSACTION`; in MySQL, DDL such as `ALTER`/`DROP` auto-commits and can't be rolled back); back up or snapshot before large changes; never run destructive statements on production without the user's explicit confirmation.

## Output

The query in a code block, a short explanation of each step, assumptions about the schema, and how to verify the result (e.g. a row-count or total check).
