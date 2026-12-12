---
name: sql-server-tsql
description: Write, tune and operate Microsoft SQL Server and Azure SQL with T-SQL, covering data types and schema design, clustered vs. nonclustered indexes, included columns and covering indexes, execution plans (actual vs. estimated, key lookups, scans vs. seeks, warnings), statistics and parameter sniffing, Query Store, sargable predicates, set-based vs. cursor logic, CTEs and window functions, MERGE pitfalls, transactions, isolation levels (READ COMMITTED SNAPSHOT), blocking and deadlocks, TempDB, stored procedures and error handling (TRY/CATCH, THROW, XACT_ABORT), backups and recovery models, maintenance (index and statistics jobs), security (logins vs. users, least privilege, contained users), versions and editions (2022, 2025, Express limits), and common errors. Use when someone has a slow SQL Server query, a deadlock, writes T-SQL procedures, or manages SQL Server backups and maintenance.
---

# SQL Server and T-SQL

## 1. Context

Version and edition (`SELECT @@VERSION;` SQL Server 2022 and 2025, Azure SQL Database, Azure SQL Managed Instance; Express has size and memory limits), compatibility level (affects optimizer features), table sizes, the query, its **actual execution plan** (XML or a screenshot), and full error text with number (e.g. Msg 1205 = deadlock victim).

## 2. Schema and types

Narrow, ever-increasing clustered keys (`INT`/`BIGINT IDENTITY`) for most OLTP tables; avoid random `UNIQUEIDENTIFIER` clustered keys (fragmentation) unless using `NEWSEQUENTIALID()`; `DATETIME2` over `DATETIME`; `DECIMAL` for money; `NVARCHAR` when Unicode is needed (and N'' literals); avoid `NVARCHAR(MAX)` by default; foreign keys and check constraints for integrity.

## 3. Indexes

Clustered index = table order (one per table). Nonclustered indexes: key columns for seek/order (equality columns first, then range), `INCLUDE` columns to cover a query and avoid **key lookups**. Too many indexes slow writes. Use missing-index suggestions as hints only (they ignore existing indexes and order). Filtered indexes for selective subsets; columnstore indexes for analytics on large tables.

## 4. Reading execution plans

Look for: scans on large tables where seeks were expected, key lookups with many executions, big differences between estimated and actual rows (stale statistics, parameter sniffing, non-sargable predicates), sort/hash spills (warnings), implicit conversions (yellow warning triangle), and parallelism issues. `SET STATISTICS IO, TIME ON;` to compare logical reads.

## 5. Writing fast T-SQL

- **Sargable predicates**: no functions on columns (`WHERE YEAR(OrderDate) = 2026` → `WHERE OrderDate >= '2026-01-01' AND OrderDate < '2027-01-01'`); matching data types (VARCHAR column vs. N'' literal causes conversions).
- Set-based logic instead of cursors/loops.
- `EXISTS` instead of `COUNT(*) > 0`; `NOT EXISTS` instead of `NOT IN` with nullable columns.
- Window functions for ranking, running totals and "latest per group":
```sql
WITH ranked AS (
    SELECT o.CustomerID, o.OrderID, o.OrderDate, o.Total,
           ROW_NUMBER() OVER (PARTITION BY o.CustomerID ORDER BY o.OrderDate DESC, o.OrderID DESC) AS rn
    FROM dbo.Orders AS o
    WHERE o.OrderDate >= DATEADD(YEAR, -1, CAST(GETDATE() AS date))
)
SELECT CustomerID, OrderID, OrderDate, Total
FROM ranked
WHERE rn = 1;
```
- Avoid scalar UDFs in large queries on older versions (2019+ can inline some), table variables for large row counts (no statistics before deferred compilation in 2019+), and `SELECT *`.
- `MERGE` has a history of bugs and concurrency surprises: many teams prefer separate UPDATE + INSERT with proper locking (`UPDLOCK, HOLDLOCK`) for upserts.

## 6. Parameter sniffing and Query Store

A plan compiled for one parameter value can be bad for others. Diagnose with Query Store (regressed queries, multiple plans per query), then fix with better indexes, `OPTION (RECOMPILE)` for infrequent queries, `OPTIMIZE FOR`, plan forcing in Query Store, or Parameter Sensitive Plan optimization (2022+ at compatibility level 160). Update statistics (`UPDATE STATISTICS` or `sp_updatestats`) when estimates are off.

## 7. Transactions, blocking, deadlocks

Keep transactions short; consistent access order to avoid deadlocks; **READ COMMITTED SNAPSHOT ISOLATION** (RCSI; default in Azure SQL Database) greatly reduces reader/writer blocking (uses TempDB version store); avoid `NOLOCK` as a "fix" (dirty reads, missing/duplicate rows). Investigate blocking with `sys.dm_exec_requests` (blocking_session_id) or `sp_WhoIsActive`; deadlock graphs are captured in the `system_health` Extended Events session. Retry deadlock victims (1205) in application code.

## 8. Procedures and error handling

```sql
CREATE OR ALTER PROCEDURE dbo.TransferFunds @From INT, @To INT, @Amount DECIMAL(19,4)
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;           -- roll back the whole transaction on most errors
    IF @Amount IS NULL OR @Amount <= 0 THROW 50000, 'Amount must be positive.', 1;
    BEGIN TRY
        BEGIN TRANSACTION;
        UPDATE dbo.Accounts SET Balance = Balance - @Amount WHERE AccountID = @From AND Balance >= @Amount;
        IF @@ROWCOUNT = 0 THROW 50001, 'Insufficient funds or account not found.', 1;
        UPDATE dbo.Accounts SET Balance = Balance + @Amount WHERE AccountID = @To;
        IF @@ROWCOUNT = 0 THROW 50002, 'Destination account not found.', 1;
        COMMIT;
    END TRY
    BEGIN CATCH
        IF @@TRANCOUNT > 0 ROLLBACK;
        THROW;
    END CATCH
END;
```
Two opposite transfers running at once can deadlock because they lock accounts in opposite order: update the lower AccountID first (branch on `@From < @To`). Parameterize queries from applications (no string concatenation: SQL injection); use `sp_executesql` with parameters for dynamic SQL and `QUOTENAME` for identifiers.

## 9. Backups and recovery

Recovery models: SIMPLE (no log backups; point-in-time restore not possible) vs. FULL (requires regular log backups or the log grows without limit). Full + differential + log backups per RPO/RTO, `WITH CHECKSUM`, copies off-server, **regular restore tests**, `DBCC CHECKDB` for corruption checks. Managed cloud options handle backups automatically (check retention settings).

## 10. Maintenance and security

Statistics updates and sensible index maintenance (Ola Hallengren's scripts are widely used; heavy routine rebuilds are often unnecessary on SSDs), monitoring TempDB and log growth, alerts for job failures. Security: logins (server) vs. users (database), least privilege via roles, avoid `sa` for apps, Windows/Entra authentication where possible, encryption (TDE, Always Encrypted, TLS), auditing.

## 11. Common errors

1205 deadlock victim, 8152/2628 string or binary data would be truncated (SQL Server 2019+ at compatibility level 150+ names the column and value; trace flag 460 enables it on 2016 SP2 CU6+ and 2017 CU12+), 547 FK/check constraint conflict, 2627/2601 duplicate key, 9002 transaction log full (log backups or long-running transaction: check `log_reuse_wait_desc`), 18456 login failed (check state number in the error log), timeouts (application-side; find the blocking or slow plan).

## Output

Rewritten T-SQL with explanations, index recommendations from the plan, parameter sniffing diagnosis and fixes, blocking/deadlock analysis, procedure templates with proper error handling, backup/maintenance plans, and explanations of errors.
