---
name: snowflake-data-warehouse
description: Use, tune and control costs on Snowflake, covering architecture (storage, virtual warehouses, cloud services), warehouse sizing, auto-suspend and multi-cluster scaling, credit consumption and resource monitors, loading data (COPY INTO, stages, file formats, Snowpipe, Snowpipe Streaming), semi-structured data with VARIANT and FLATTEN, Time Travel and Fail-safe, zero-copy cloning, query performance (Query Profile, pruning, clustering keys, search optimization, result and warehouse caches), streams and tasks, dynamic tables, role-based access control and best practices, masking and row access policies, data sharing, Snowpark basics, and common errors. Use when someone writes Snowflake SQL, designs a Snowflake environment, needs to cut Snowflake costs, or debugs slow queries or permissions.
---

# Snowflake Data Warehouse

## 1. Context

Edition (Standard, Enterprise, Business Critical: multi-cluster warehouses, masking and row access policies, search optimization, materialized views, object tagging, ACCESS_HISTORY and Time Travel beyond 1 day need Enterprise+), cloud/region, data volumes, workloads (ELT, BI, data science, apps), current roles and warehouses, the query ID or Query Profile for slow queries, and the exact error.

## 2. Cost control (start here)

Compute (warehouse credits) is usually the largest cost.
- **Auto-suspend** short (60 seconds is common; billing has a 60-second minimum each time a warehouse resumes) and auto-resume on.
- **Right-size**: each size up doubles credits per hour; scale up for big single queries, scale out (multi-cluster) for concurrency.
- Separate warehouses per workload (ELT, BI, ad hoc) to attribute and control costs.
- **Resource monitors** with credit quotas and notify/suspend actions; budgets.
- Watch `SNOWFLAKE.ACCOUNT_USAGE.WAREHOUSE_METERING_HISTORY` and `QUERY_HISTORY` for expensive queries; cache-friendly BI; avoid `SELECT *` on wide tables; set statement timeouts (`STATEMENT_TIMEOUT_IN_SECONDS`).
```sql
ALTER WAREHOUSE bi_wh SET AUTO_SUSPEND = 60 AUTO_RESUME = TRUE;
CREATE RESOURCE MONITOR monthly_cap WITH CREDIT_QUOTA = 100 FREQUENCY = MONTHLY START_TIMESTAMP = IMMEDIATELY
  TRIGGERS ON 75 PERCENT DO NOTIFY ON 90 PERCENT DO SUSPEND ON 100 PERCENT DO SUSPEND_IMMEDIATE;
ALTER WAREHOUSE bi_wh SET RESOURCE_MONITOR = monthly_cap;
```
(ACCOUNT_USAGE views lag by up to a few hours.)
- Serverless features (Snowpipe, auto-clustering, search optimization, materialized views) also consume credits.

## 3. Loading data

```sql
CREATE FILE FORMAT ff_csv TYPE = CSV SKIP_HEADER = 1 FIELD_OPTIONALLY_ENCLOSED_BY = '"' NULL_IF = ('', 'NULL');
CREATE STAGE raw_stage URL = 's3://my-bucket/orders/' STORAGE_INTEGRATION = s3_int FILE_FORMAT = (FORMAT_NAME = 'ff_csv');

COPY INTO raw.orders
FROM @raw_stage
PATTERN = '.*[.]csv'
ON_ERROR = 'ABORT_STATEMENT';
```
Storage integrations instead of embedded keys; file sizes ~100–250 MB compressed for parallel loading; `VALIDATION_MODE` to test; COPY tracks loaded files (load metadata, kept 64 days) to avoid duplicates; Snowpipe for continuous loading, Snowpipe Streaming for low latency.

## 4. Semi-structured data

```sql
SELECT
  o.value:id::string       AS order_id,
  o.value:total::number(12,2) AS total
FROM raw.events e,
     LATERAL FLATTEN(input => e.payload:orders) o
WHERE e.payload:type::string = 'checkout';
```
VARIANT columns, path notation with casting, FLATTEN for arrays; extract frequently queried fields into typed columns for performance.

## 5. Performance

Use the **Query Profile**: look for partitions scanned vs. total (pruning), spilling to local/remote storage (warehouse too small or query too heavy), exploding joins, and queued time (concurrency: multi-cluster). Micro-partition pruning works best when filters match the natural load order (e.g. date); clustering keys only for very large tables with selective filters and poor pruning (they cost credits to maintain); search optimization for point lookups; result cache (24 hours, same query text and unchanged data) and warehouse local disk cache.

## 6. Time Travel, cloning and recovery

`SELECT … AT(OFFSET => -3600)` or `BEFORE(STATEMENT => '<query_id>')`, `UNDROP TABLE`, zero-copy `CLONE` for dev/test environments or backups before risky changes; Time Travel retention 1 day by default (up to 90 on Enterprise+); Fail-safe (7 days) is recoverable only by Snowflake support and adds storage cost; transient and temporary tables have no Fail-safe and at most 1 day of Time Travel (use them for staging data).

## 7. Pipelines inside Snowflake

Streams (change tracking on tables) + Tasks (scheduled or triggered SQL) for incremental processing; **dynamic tables** for declarative pipelines with a target lag; materialized views for simple single-table aggregations.

## 8. Security and governance

RBAC with a role hierarchy: functional roles granted to users, access roles owning privileges on objects; don't use ACCOUNTADMIN for daily work; use `FUTURE GRANTS` (or managed access schemas); MFA and key-pair auth for service users (single-factor password sign-in is blocked: people use MFA or SSO; service users (`TYPE = SERVICE`) use key-pair, OAuth or programmatic access tokens); network policies; masking policies and row access policies for sensitive data; object tagging and access history for audits.

## 9. Common errors

`Object does not exist or not authorized` (usually missing USAGE on the database/schema or the wrong role/context: check `CURRENT_ROLE()`, `USE ROLE`), `Numeric value is not recognized` (bad data: use `TRY_TO_NUMBER`), timestamp type confusion (TIMESTAMP_NTZ vs. LTZ vs. TZ), statement timeouts, warehouse suspended without auto-resume, and COPY skipping files (already loaded: `FORCE = TRUE` only deliberately).

## Output

SQL for loading, transforming and querying with explanations, warehouse and cost-control settings, Query Profile-based performance advice, RBAC designs with grant statements, governance policies, and fixes for errors.
