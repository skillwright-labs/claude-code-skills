---
name: pyspark-big-data
description: Write, optimize and debug PySpark and Spark SQL jobs, covering SparkSession setup, DataFrame API vs. SQL, lazy evaluation and actions, reading and writing Parquet, Delta Lake and Iceberg, schemas, joins and broadcast joins, shuffles and partitioning, data skew and salting, Adaptive Query Execution, caching, window functions, UDFs vs. built-in functions and pandas UDFs, Structured Streaming basics, reading the Spark UI and query plans (explain), memory errors and executor sizing, small-files problems, and platform notes for Databricks, EMR, Dataproc and local mode. Use when someone is writing PySpark code, a Spark job is slow or failing with out-of-memory errors, or they need to process data too large for pandas.
---

# PySpark and Big Data

## 1. Context

Spark version (3.x vs. 4.x; Spark 4 enables ANSI SQL mode by default, so invalid casts and overflows raise errors instead of returning null), platform (Databricks, EMR, Dataproc, Synapse, local), data size and format, cluster size, the job's goal, and the error or the slow stage from the Spark UI.

## 2. Basics

```python
from pyspark.sql import SparkSession, functions as F

spark = SparkSession.builder.appName("orders").getOrCreate()

orders = (
    spark.read.parquet("s3://lake/orders/")
    .where(F.col("order_date") >= "2026-01-01")          # filter early (partition pruning if order_date is a partition column, else Parquet pushdown)
    .select("order_id", "customer_id", "amount", "order_date")
)
customers = spark.read.parquet("s3://lake/customers/").select("customer_id", "region")

result = (
    orders.join(F.broadcast(customers), "customer_id", "left")   # small dimension → broadcast
    .groupBy("region", F.trunc("order_date", "month").alias("month"))
    .agg(F.sum("amount").alias("revenue"), F.countDistinct("customer_id").alias("customers"))
)

result.write.mode("overwrite").partitionBy("month").parquet("s3://lake/marts/revenue_by_region/")
```
Transformations are lazy; actions (`count`, `collect`, `write`, `show`) trigger execution. Never `collect()` large data to the driver; use `limit`/`show` to inspect. Define schemas explicitly for CSV/JSON (`schema=`) instead of inference on big data.

## 3. Performance

- **Prefer built-in functions** (`pyspark.sql.functions`) over Python UDFs (which serialize rows to Python); when Python is needed, use pandas UDFs (Arrow-based, vectorized).
- **Joins**: broadcast small tables (under the broadcast threshold or with `F.broadcast`), filter and select columns before joining, join on matching types.
- **Shuffles** are expensive: minimize wide transformations; tune `spark.sql.shuffle.partitions` (AQE can coalesce partitions automatically when enabled, the default in Spark 3.2+).
- **Skew**: one task much slower than others in a stage; AQE skew join handling, salting hot keys (add a random suffix 0..N-1 to the key on the large side, replicate the small side across the same N values, join on key + salt), or splitting hot keys out.
- **Caching**: `cache()`/`persist()` only DataFrames reused multiple times, and `unpersist()` after.
- **Files**: columnar formats (Parquet, Delta, Iceberg), partition by low-cardinality columns used in filters (date), avoid too many small files (compact/`OPTIMIZE` in Delta, `coalesce`/`repartition` before writing sensibly).
- Read the plan: `df.explain("formatted")` for scans with pushed filters, broadcast vs. sort-merge joins, exchanges (shuffles).

## 4. Table formats

Delta Lake and Apache Iceberg add ACID transactions, schema evolution, time travel and MERGE (upserts); use `MERGE INTO` for incremental upserts, `VACUUM`/snapshot expiration for storage cleanup with retention awareness.

## 5. Streaming (Structured Streaming)

Sources (Kafka, files, Delta), checkpoints (required for exactly-once sinks; one checkpoint location per query), watermarks for late data and bounded state, triggers (`availableNow` for incremental batch), and idempotent or transactional sinks.

## 6. Debugging failures

- **OutOfMemoryError (executor)**: skewed partitions, huge shuffles, too few partitions, oversized broadcast; increase partitions, fix skew, adjust `spark.executor.memory` and `spark.executor.memoryOverhead`.
- **Driver OOM**: `collect()`, `toPandas()` on big data, broadcast of large tables, too many tasks' metadata.
- **AnalysisException**: column names/case, ambiguous columns after joins (alias DataFrames), missing tables.
- **Py4J / Python worker errors**: exceptions inside UDFs (check executor logs), version mismatches between driver and workers.
- **Slow stage**: Spark UI → stage → task duration distribution (skew), shuffle read/write sizes, spill to disk.
- Spark 4 ANSI mode errors (`CAST_INVALID_INPUT`, divide by zero): use SQL `try_cast`/`try_divide` (Spark 3.2+; Python `F.try_divide` 3.5+, `Column.try_cast` 4.0+, else `F.expr("try_cast(x AS int)")`) or fix data.

## 7. When not to use Spark

For data that fits on one machine (up to tens of GB), pandas/Polars/DuckDB are simpler and often faster; Spark shines for large-scale distributed processing and lakehouse pipelines.

## Output

PySpark code using built-in functions with explanations of shuffles and joins, performance recommendations backed by the plan or Spark UI evidence, configuration suggestions, table-format usage, and step-by-step fixes for errors.
