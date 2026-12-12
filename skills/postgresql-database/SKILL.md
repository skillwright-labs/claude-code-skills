---
name: postgresql-database
description: Design, query, tune and operate PostgreSQL databases, covering schema design and data types, constraints, indexes (B-tree, GIN, partial, expression, covering), reading EXPLAIN ANALYZE, fixing slow queries, JSONB, full-text search, transactions and isolation, locking and safe migrations on large tables, connection pooling, vacuum and bloat, backups and point-in-time recovery, roles and permissions, and row-level security. Use when someone has a slow Postgres query, is designing tables, planning a migration, or debugging locks, connections or disk growth.
---

# PostgreSQL Database

## 1. Context

Postgres version (`SELECT version();`), hosting (self-managed, RDS/Aurora, Cloud SQL, Supabase, Neon), table sizes and traffic, the ORM in use, and for slow queries: the query, `EXPLAIN (ANALYZE, BUFFERS)` output, and existing indexes (`\d table`). Don't run `EXPLAIN ANALYZE` on a data-modifying statement in production without wrapping it in a transaction you roll back: it executes the statement.

## 2. Schema design

Appropriate types: `bigint` identity keys (`GENERATED ALWAYS AS IDENTITY`) or UUIDs (v7 for index locality: `uuidv7()` built in from PG 18; earlier, generate in the app or use an extension), `text` over `varchar(n)` unless a limit is a real rule, `numeric` for money, `timestamptz` for timestamps, `boolean`, `jsonb` for genuinely flexible data (not to avoid modelling). Constraints in the database: `NOT NULL`, `UNIQUE`, `CHECK`, foreign keys (index the referencing columns). Normalize first; denormalize deliberately for measured needs.

## 3. Indexes

- B-tree for equality/range/sort; composite index column order: equality columns first, then range/sort.
- Partial indexes for subsets (`WHERE status = 'pending'`), expression indexes (`lower(email)`), covering indexes (`INCLUDE`), GIN for `jsonb` containment, arrays and full-text search, BRIN for huge append-only time series.
- Every index slows writes and uses space: drop unused ones (`pg_stat_user_indexes.idx_scan = 0` over a representative period).
- Create indexes on live tables with `CREATE INDEX CONCURRENTLY` (not inside a transaction block; if it fails, `DROP INDEX CONCURRENTLY` the leftover `INVALID` index and retry).

## 4. Reading EXPLAIN ANALYZE

Look for: sequential scans on large tables with selective filters (missing index), big gaps between estimated and actual rows (stale statistics: `ANALYZE table`; or correlated columns: extended statistics), nested loops over many rows, sorts or hashes spilling to disk ("external merge": consider `work_mem` for that query), and high buffer reads. Fix the biggest node first. Common query fixes: avoid functions on indexed columns in `WHERE`, use keyset pagination instead of large `OFFSET`, select only needed columns, replace N+1 queries with joins, and use `EXISTS` for existence checks.

## 5. Transactions and locks

Default isolation is Read Committed; use Serializable or explicit locks (`SELECT ... FOR UPDATE`) when concurrent updates must not conflict, and retry on serialization failures. Keep transactions short; long-running or "idle in transaction" sessions block vacuum and hold locks. Find blockers with `pg_stat_activity` and `pg_blocking_pids(pid)`. Set `statement_timeout` and `idle_in_transaction_session_timeout` appropriately.

## 6. Safe migrations on big tables

Set `lock_timeout` (e.g. `SET lock_timeout = '5s'`) so DDL fails fast instead of queueing behind long queries and blocking everyone. Adding a nullable column or one with a non-volatile default is fast (Postgres 11+; `now()` is fine, `random()` or `gen_random_uuid()` rewrites the table); foreign keys and CHECK constraints: add as `NOT VALID`, then `VALIDATE CONSTRAINT` separately; `NOT NULL`: PG 18+ `ADD CONSTRAINT c NOT NULL col NOT VALID` then validate, earlier versions `CHECK (col IS NOT NULL) NOT VALID` → `VALIDATE` → `SET NOT NULL` (PG 12+ skips the scan) → drop the check; backfill in batches; changing a column's type often rewrites the table (plan expand → backfill → switch → contract).

## 7. Operations

- **Connections**: each is a process; use a pooler (PgBouncer in transaction mode, or the provider's pooler) for many app instances or serverless. Transaction mode has no session state (`SET`, session advisory locks, `LISTEN`, temp tables); prepared statements need PgBouncer 1.21+ with `max_prepared_statements` > 0, otherwise disable them in the driver.
- **Vacuum**: autovacuum must keep up; tune per-table thresholds for hot tables; monitor dead tuples and transaction ID age (wraparound).
- **Backups**: test restores regularly; logical dumps (`pg_dump`) for smaller databases and migrations; physical backups + WAL archiving (pgBackRest, managed PITR) for point-in-time recovery.
- **Monitoring**: `pg_stat_statements` for the slowest/most frequent queries, disk usage, replication lag, cache hit ratio, locks.

## 8. Security

Least-privilege roles (app role without superuser or DDL rights where possible), `GRANT` per schema, TLS connections, no public network exposure, parameterized queries only, and row-level security (`ENABLE ROW LEVEL SECURITY` + policies) for multi-tenant isolation, remembering table owners skip policies unless `FORCE ROW LEVEL SECURITY` is set, and superusers and `BYPASSRLS` roles always skip them.

## Output

SQL with comments, the reasoning from the EXPLAIN plan, index or query changes with expected impact, migration steps safe for production (lock timeouts, concurrent index builds, batching), and a verification query.
