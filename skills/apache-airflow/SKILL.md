---
name: apache-airflow
description: Write, structure and debug Apache Airflow pipelines, covering Airflow 2.x and 3.x differences, DAG definition with the TaskFlow API, scheduling (cron, timetables, data-aware/asset scheduling), logical dates and data intervals, catchup and backfills, idempotent tasks, XComs and their limits, operators, sensors and deferrable operators, connections, variables and secrets backends, retries, SLAs (Airflow 2) or Deadline Alerts (3.1+), alerts and callbacks, dynamic task mapping, task groups, pools and concurrency, testing DAGs, deployment (Docker, Helm, managed services like MWAA, Cloud Composer, Astronomer), and common errors. Use when someone is writing or debugging an Airflow DAG, scheduling data pipelines, or upgrading Airflow.
---

# Apache Airflow

## 1. Context

Airflow version (Airflow 3 changed imports to the `airflow.sdk` namespace, renamed datasets to **assets**, removed direct metadata-DB access from tasks, and replaced `execution_date` with `logical_date`), executor (Local, Celery, Kubernetes), deployment (Docker Compose, Helm, MWAA, Composer, Astronomer), and the error from the task log (UI → task instance → Logs) or the scheduler/DAG processor log for import errors.

## 2. A TaskFlow DAG

```python
from datetime import datetime, timedelta
from airflow.sdk import dag, task   # Airflow 3; in Airflow 2: from airflow.decorators import dag, task

@dag(
    schedule="0 6 * * *",
    start_date=datetime(2026, 1, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["sales"],
)
def daily_sales():
    @task
    def extract(data_interval_start=None, data_interval_end=None) -> str:
        if data_interval_start is None:   # asset-triggered or manual runs in Airflow 3 may have none
            raise ValueError("needs a scheduled run with a data interval")
        # Query only this run's interval so reruns are idempotent
        path = f"s3://lake/sales/{data_interval_start:%Y-%m-%d}.parquet"
        ...
        return path            # pass references, not big data, through XCom

    @task
    def load(path: str) -> None:
        ...                    # upsert/overwrite the partition for this interval

    load(extract())

daily_sales()
```

## 3. Scheduling concepts

A run for a given **data interval** starts after the interval ends (a daily DAG's run for Jan 1 executes on Jan 2 by default). `catchup=False` prevents creating runs for past intervals on deploy; use backfills deliberately (`airflow backfill create` in Airflow 3, `airflow dags backfill` in 2). Asset/dataset scheduling triggers DAGs when upstream tasks update an asset. Keep `start_date` static (never `datetime.now()`).

## 4. Task design rules

- **Idempotent**: rerunning a task for the same interval produces the same result (overwrite partitions, upsert, use the interval in queries).
- **Atomic**: write to a temp location and swap, or use transactions.
- **No heavy work at the top level** of DAG files (it runs on every parse): no API or DB calls outside tasks.
- **XCom** for small metadata (paths, IDs), not datasets; use object storage for data.
- Use provider operators/hooks (e.g. `apache-airflow-providers-amazon`, `-google`, `-postgres`) and connections rather than hard-coded credentials; secrets in a secrets backend (Vault, AWS Secrets Manager, GCP Secret Manager).

## 5. Sensors and deferral

Prefer deferrable operators/sensors (`deferrable=True`) or `mode="reschedule"` so waiting doesn't hold worker slots; set timeouts.

## 6. Dynamic and grouped tasks

Dynamic task mapping (`process.expand(file=list_files())`) for variable numbers of parallel tasks; `task_group` for organization; pools and `max_active_tasks`/`max_active_runs` to protect downstream systems.

## 7. Reliability and alerting

Retries with backoff, `execution_timeout`, failure callbacks (Slack/email/PagerDuty via providers), data quality checks as tasks (SQL check operators, Great Expectations, dbt tests), and clear ownership tags.

## 8. Testing and CI

Import test: load the `DagBag` and assert no import errors; unit-test task functions as plain Python; `dag.test()` to run a DAG locally in one process; lint with Ruff's Airflow rules (AIR) to catch deprecated imports when upgrading; pin provider versions with constraints files.

## 9. Common errors

- DAG not showing: import error (check the UI banner / DAG processor logs), file not in the DAGs folder, `dag` object not created at module level.
- Tasks stuck queued: no workers or pool slots, executor misconfiguration, `max_active_runs` reached.
- Zombie/killed tasks: memory limits (Kubernetes OOM), heartbeats.
- Wrong dates: confusing logical date with run time; use `data_interval_start/end`.
- Upgrade breakages (2 → 3): imports, removed `SubDagOperator`, `schedule_interval`/`timetable` arguments removed (use `schedule=`), `catchup` now defaults to False, context variable renames, direct DB access from tasks no longer allowed (use the Task SDK/API).

## Output

Complete DAG files with TaskFlow tasks, idempotent interval-based logic, retries and alerts, explanation of schedule/interval semantics for the case, tests, and fixes for errors with the relevant logs to check.
