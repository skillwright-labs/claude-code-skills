---
name: dbt-analytics-engineering
description: Build and maintain dbt projects for analytics engineering, covering project structure (staging, intermediate, marts), sources and ref(), materializations (view, table, incremental, ephemeral, snapshots), incremental strategies and unique keys, Jinja and macros, tests (generic, singular, unit tests, contracts), documentation and lineage, packages (dbt_utils, dbt_expectations), seeds, exposures and the semantic layer, environments and targets, CI with slim builds (state:modified+, defer), performance and cost on Snowflake, BigQuery, Databricks, Redshift and Postgres, and common errors. Use when someone is writing dbt models, designing a dbt project, debugging a dbt run or compile error, or setting up dbt CI.
---

# dbt Analytics Engineering

## 1. Context

dbt Core or dbt Cloud (and the newer dbt Fusion engine if used), version (`dbt --version`), adapter/warehouse, project layout, the failing command and full error (`target/compiled/` and `target/run/` hold the compiled SQL: read it), and the business question the model serves.

## 2. Project structure

```
models/
  staging/<source>/stg_<source>__<entity>.sql      -- 1:1 with source tables: rename, cast, light cleaning
  intermediate/int_<entity>_<verb>.sql             -- reusable joins/logic
  marts/<domain>/fct_<process>.sql, dim_<entity>.sql
```
Sources declared in YAML (`source('stripe', 'charges')`) with freshness checks; everything else uses `ref()`, which builds the DAG. One grain per model, documented.

## 3. A staging and mart example

```sql
-- models/staging/shop/stg_shop__orders.sql
with source as (
    select * from {{ source('shop', 'orders') }}
)
select
    id::varchar                    as order_id,
    customer_id::varchar           as customer_id,
    lower(status)                  as order_status,
    amount_cents / 100.0           as amount,
    created_at::timestamp          as ordered_at
from source
```
```sql
-- models/marts/sales/fct_orders.sql
{{ config(materialized='incremental', unique_key='order_id', on_schema_change='append_new_columns') }}

select o.order_id, o.customer_id, o.amount, o.order_status, o.ordered_at
from {{ ref('stg_shop__orders') }} as o
{% if is_incremental() %}
where o.ordered_at >= (select dateadd(day, -3, max(ordered_at)) from {{ this }})  -- 3-day lookback; unique_key dedupes; syntax varies by warehouse
{% endif %}
```
Casting syntax varies by warehouse (`::` vs. `cast(... as ...)`); prefer `cast` or cross-database macros for portability. Incremental models: choose the strategy the adapter supports (merge, delete+insert, insert_overwrite, microbatch), use a lookback window for late-arriving data, and plan full refreshes (`--full-refresh`).

## 4. Tests and contracts

```yaml
models:
  - name: fct_orders
    columns:
      - name: order_id
        data_tests: [unique, not_null]
      - name: customer_id
        data_tests:
          - relationships: {arguments: {to: ref('dim_customers'), field: customer_id}}
      - name: order_status
        data_tests:
          - accepted_values: {arguments: {values: ['placed', 'shipped', 'completed', 'returned']}}
```
(`data_tests:` is the key since 1.8; older versions use `tests:`. Since 1.10, every generic test's arguments go under `arguments:`; older versions put them at the top level.) Unit tests (dbt 1.8+) for complex logic with mocked inputs; model contracts to enforce column types for downstream consumers; `severity: warn` for non-blocking checks; store test failures to debug.

Unit test example (1.8+):
```yaml
unit_tests:
  - name: fct_orders_lowercases_status
    model: fct_orders
    given:
      - input: ref('stg_shop__orders')
        rows:
          - {order_id: '1', customer_id: 'c1', amount: 10.0, order_status: 'placed', ordered_at: '2026-01-01 10:00:00'}
    expect:
      rows:
        - {order_id: '1', order_status: 'placed'}
```

## 5. Macros and Jinja

Keep macros small and documented; use `dbt_utils` (e.g. `generate_surrogate_key`, `date_spine`, `star`) instead of reinventing; avoid heavy Jinja that hides SQL; `{{ log() }}` and `dbt compile` to debug.

## 6. Snapshots

Type-2 slowly changing dimensions with `timestamp` (reliable `updated_at`) or `check` strategy; never rebuild snapshots casually (history is lost). dbt 1.9+ defines snapshots in YAML (`snapshots:` with `config: strategy, unique_key, updated_at`) and supports `hard_deletes` (`ignore`, `invalidate`, `new_record`).

## 7. Environments and CI

Profiles/targets per environment (dev schemas per developer); CI runs `dbt build --select state:modified+ --defer --state <prod-artifacts>` to build only changed models and their children; SQLFluff linting; production jobs with freshness checks and alerting; document with `dbt docs generate` (or Catalog in dbt Cloud, formerly Explorer).

## 8. Performance and cost

Materialize heavy, frequently queried models as tables or incremental; keep staging as views; cluster/partition large tables (BigQuery partitioning, Snowflake clustering keys where justified); limit dev data with `target.name` conditions; avoid `select *` in marts; check warehouse query profiles.

## 9. Common errors

Compilation errors (missing `ref`, YAML indentation, Jinja syntax), "relation does not exist" (wrong source config or not yet built: run upstream with `+model`), duplicate rows breaking `unique` tests (check join grain), incremental models missing late data, circular dependencies, and permission errors on schemas.

## Output

Model SQL with configs, YAML with sources, descriptions and tests, project structure recommendations, macros where useful, CI commands, and explanations of errors using the compiled SQL.
