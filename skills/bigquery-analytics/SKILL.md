---
name: bigquery-analytics
description: Query, model and control costs in Google BigQuery, covering on-demand vs. capacity (editions) pricing, bytes-scanned cost control (column selection, partition filters, dry runs, maximum bytes billed, quotas), partitioning and clustering, nested and repeated fields (STRUCT, ARRAY, UNNEST), standard SQL patterns (window functions, QUALIFY, approximate aggregation, date functions), loading and streaming data, scheduled queries, materialized views and BI Engine, external tables and BigLake, BigQuery ML basics, IAM roles and authorized views, row-level and column-level security, INFORMATION_SCHEMA for monitoring jobs and costs, and common errors. Use when someone writes BigQuery SQL, designs tables, wants to reduce BigQuery costs, or debugs query errors or slow queries.
---

# BigQuery Analytics

## 1. Context

Pricing model (on-demand per TiB scanned vs. capacity/editions with slots), project and dataset locations (queries can't join across regions), table sizes, partitioning/clustering in place, the query and the bytes it scans (shown before running in the console or via dry run), and the exact error.

## 2. Cost control

On-demand charges by **bytes scanned** (columnar: only selected columns count; `LIMIT` does not reduce bytes scanned on non-clustered tables; on clustered tables it can reduce bytes billed, but the dry-run estimate won't show it).
- Select only needed columns (never `SELECT *` on wide tables; use the table preview to look at data for free).
- Partition tables (by ingestion time, a DATE/TIMESTAMP column, or integer range) and require partition filters (`require_partition_filter = TRUE`).
- Cluster by commonly filtered/joined columns (up to four) for further pruning.
- Dry runs (`bq query --dry_run`, or the console estimate) before big queries; set **maximum bytes billed** per query; custom quotas per project/user.
- Materialize intermediate results instead of re-scanning raw data repeatedly; cache results (24 hours for identical queries).
- Monitor with `` `region-us`.INFORMATION_SCHEMA.JOBS `` (use the region where the data lives, e.g. `region-eu`; seeing all users' jobs needs `bigquery.jobs.listAll`; history is kept 180 days):
```sql
SELECT user_email, job_id, total_bytes_billed / POW(1024, 4) AS tib_billed, LEFT(query, 120) AS query_start
FROM `region-us`.INFORMATION_SCHEMA.JOBS
WHERE creation_time >= TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL 30 DAY)
  AND job_type = 'QUERY' AND statement_type != 'SCRIPT'   -- avoid double counting scripts
ORDER BY total_bytes_billed DESC
LIMIT 10;
```

## 3. Table design

```sql
CREATE TABLE analytics.events
(
  event_id STRING NOT NULL,
  user_id STRING,
  event_name STRING,
  event_ts TIMESTAMP NOT NULL,
  properties JSON,
  items ARRAY<STRUCT<sku STRING, qty INT64, price NUMERIC>>
)
PARTITION BY DATE(event_ts)
CLUSTER BY event_name, user_id
OPTIONS (require_partition_filter = TRUE, partition_expiration_days = 400);
```
Denormalize with nested and repeated fields where it fits access patterns (avoids joins); use `NUMERIC`/`BIGNUMERIC` for money; JSON type for flexible attributes.

## 4. Query patterns

```sql
-- Latest event per user
SELECT user_id, event_name, event_ts
FROM analytics.events
WHERE DATE(event_ts) >= DATE_SUB(CURRENT_DATE(), INTERVAL 30 DAY)
QUALIFY ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY event_ts DESC) = 1;

-- Revenue from nested items
SELECT DATE(event_ts) AS day, SUM(i.qty * i.price) AS revenue
FROM analytics.events, UNNEST(items) AS i
WHERE event_name = 'purchase'
  AND DATE(event_ts) BETWEEN '2026-11-01' AND '2026-11-30'
GROUP BY day
ORDER BY day;
```
`APPROX_COUNT_DISTINCT` for large distinct counts when exactness isn't required; `SAFE_CAST`/`SAFE_DIVIDE` to avoid errors on bad data; `DATE_TRUNC`, `TIMESTAMP_DIFF`, time zones in date functions (`DATE(event_ts, 'America/New_York')`); scripting and procedural language for multi-step logic; parameterized queries (`@param`) from applications.

## 5. Loading and pipelines

Batch loads from Cloud Storage (free ingestion; Avro/Parquet preserve types), Storage Write API for streaming, Datastream/Data Transfer Service for sources, scheduled queries for simple transformations, Dataform or dbt for managed SQL pipelines, `MERGE` for upserts (with partition filters in the ON/WHERE to limit scans).

## 6. Performance

Slot usage and the execution details/graph show stages; common issues: data skew in joins (one key with huge counts), joins exploding rows, repeated scans of large tables, non-partitioned filters, and `ORDER BY` without `LIMIT` on huge results. Materialized views and BI Engine accelerate dashboards; search indexes for point lookups on text; history-based optimizations are automatic.

## 7. Security

IAM roles at project/dataset/table level (`roles/bigquery.dataViewer`, `jobUser` to run queries), authorized views or datasets to share subsets, row-level access policies, column-level security with policy tags, data masking, CMEK where required, VPC Service Controls for exfiltration protection; service accounts with least privilege for pipelines.

## 8. BigQuery ML (basics)

`CREATE MODEL` for regression, classification, time series (ARIMA_PLUS), clustering; `ML.EVALUATE`, `ML.PREDICT`; remote models and generative AI functions call Vertex AI endpoints (separate costs).

## 9. Common errors

"Cannot query over table without a filter over column(s) … that can be used for partition elimination" (add a partition filter), "Not found: Dataset … was not found in location" (region mismatch: set the job location), "Resources exceeded during query execution" (skew, huge ORDER BY or ARRAY_AGG: reduce data, add LIMIT, pre-aggregate), "Query exceeded limit for bytes billed" (maximum bytes billed working as intended), type errors on comparisons (cast explicitly), and quota errors on DML concurrency.

## Output

Cost-aware SQL with bytes-scanned considerations, table DDL with partitioning and clustering, query rewrites for performance, INFORMATION_SCHEMA cost reports, IAM and security setups, and fixes for errors.
