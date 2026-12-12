---
name: mysql-database
description: Design, query, tune and operate MySQL (and MariaDB, noting differences), covering schema design and data types, utf8mb4 and collations, InnoDB indexes (clustered primary keys, composite and covering indexes, leftmost-prefix rule), EXPLAIN and EXPLAIN ANALYZE, slow query log, common query anti-patterns, transactions and isolation levels (REPEATABLE READ default, gap locks), deadlocks, online schema changes (ALGORITHM=INSTANT/INPLACE, gh-ost, pt-online-schema-change), replication and read replicas, backups (mysqldump, mydumper, Percona XtraBackup, point-in-time recovery with binlogs), users and privileges, connection limits, configuration basics (innodb_buffer_pool_size), version upgrades (8.0 to 8.4 LTS), and common errors. Use when someone works with a MySQL database, has a slow query, a deadlock, a migration on a large table, or replication or backup questions.
---

# MySQL Database

## 1. Context

Version (`SELECT VERSION();` MySQL 8.0 reached end of life in April 2026; 8.4 is an LTS release (check whether 9.7 LTS is available); MariaDB has diverged in features and syntax), hosting (self-managed, RDS/Aurora, Cloud SQL, PlanetScale), table sizes, the query and its `EXPLAIN` output, and the full error with code (e.g. `ERROR 1213 (40001)` deadlock).

## 2. Schema design

- InnoDB tables with a primary key (the clustered index: rows are stored in PK order). Use compact, monotonically increasing keys (`BIGINT UNSIGNED AUTO_INCREMENT`) or ordered UUIDs (UUIDv7 stored as `BINARY(16)`), not random UUID strings, for write-heavy tables.
- Character set `utf8mb4` with a modern collation (`utf8mb4_0900_ai_ci` default in 8.0+); MySQL's `utf8` (utf8mb3) can't store emoji.
- Appropriate types: `DECIMAL` for money, `DATETIME` vs. `TIMESTAMP` (TIMESTAMP converts to UTC and has a 2038 range limit), `JSON` with generated columns for indexed fields, `ENUM` sparingly.
- Foreign keys for integrity unless there's a specific operational reason not to.

## 3. Indexing

Composite indexes follow the **leftmost-prefix rule**: an index on `(customer_id, created_at)` helps `WHERE customer_id = ?` and `WHERE customer_id = ? AND created_at > ?` and `ORDER BY created_at` within a customer, but not `WHERE created_at > ?` alone. Put equality columns first, then range/sort columns. Covering indexes (all selected columns in the index; "Using index" in EXPLAIN) avoid row lookups. Secondary indexes store the primary key, so large PKs bloat every index. Remove unused or duplicate indexes (`sys.schema_unused_indexes`, `sys.schema_redundant_indexes`).

## 4. Reading EXPLAIN

`type` (from best: const, eq_ref, ref, range, index, ALL = full scan), `key` (index chosen), `rows` (estimate), `Extra` (Using filesort, Using temporary, Using index). `EXPLAIN ANALYZE` (8.0.18+) runs the query and shows actual timings. Update statistics with `ANALYZE TABLE` when estimates are off.

## 5. Query anti-patterns

Functions on indexed columns (`WHERE DATE(created_at) = '2026-01-01'` → use a range), leading wildcards (`LIKE '%term'`: FULLTEXT doesn't do substring matching, so use the ngram parser or an external search engine), implicit type conversions (comparing a VARCHAR column to a number), `SELECT *` on wide tables, `OFFSET` pagination on large tables (use keyset pagination: `WHERE id > ? ORDER BY id LIMIT 50`), N+1 queries from ORMs, `OR` across different columns (consider `UNION ALL`), and `NOT IN` with NULLs.

## 6. Transactions and locking

Default isolation is REPEATABLE READ with next-key (gap) locks that can block inserts in ranges; keep transactions short; access rows in a consistent order to avoid deadlocks; retry transactions on deadlock (1213) and lock wait timeout (1205); inspect with `SHOW ENGINE INNODB STATUS` (latest deadlock section) and `performance_schema.data_locks`. `SELECT … FOR UPDATE SKIP LOCKED` for job queues (8.0+).

## 7. Schema changes on large tables

Check whether the change supports `ALGORITHM=INSTANT` (ADD COLUMN since 8.0.12, last position only; any position and DROP COLUMN since 8.0.29; avoid 8.0.29 itself, withdrawn over an INSTANT bug; a table allows 64 instant row versions before a rebuild) or `INPLACE, LOCK=NONE`; otherwise use gh-ost or pt-online-schema-change; test on a copy, watch replica lag and metadata locks (long-running transactions block DDL).

## 8. Replication, backups and recovery

Replication with GTIDs, monitoring replica lag (`SHOW REPLICA STATUS`, renamed from `SHOW SLAVE STATUS`); read replicas are eventually consistent (read-your-writes needs routing to the primary). Backups: logical (`mysqldump --single-transaction`, mydumper for parallelism) for smaller databases, physical (Percona XtraBackup, cloud snapshots) for large ones, plus binary logs for point-in-time recovery. **Test restores regularly.**

## 9. Configuration and security

`innodb_buffer_pool_size` (often 50–70% of RAM on a dedicated server), `max_connections` with connection pooling in apps (ProxySQL or app-side pools), slow query log (`long_query_time`), least-privilege users per application, no remote root, TLS for connections, and `caching_sha2_password` (default since 8.0; `mysql_native_password` is disabled by default in 8.4, re-enabled with `--mysql-native-password=ON`, and removed in 9.0).

## 10. Common errors

Too many connections (pooling, leaks), `Lock wait timeout exceeded` (long transactions), `Incorrect string value` (wrong charset: use utf8mb4), `Data too long`/strict mode errors, `ONLY_FULL_GROUP_BY` errors (add columns to GROUP BY or use aggregates/ANY_VALUE), replication errors after schema drift.

## Output

Schema DDL with types and indexes, optimized queries with EXPLAIN interpretation, index recommendations following the leftmost-prefix rule, safe migration plans for large tables, transaction/deadlock fixes, backup and recovery plans, and configuration suggestions.
