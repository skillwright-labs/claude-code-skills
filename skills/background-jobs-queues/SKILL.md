---
name: background-jobs-queues
description: Design and implement background jobs, task queues and scheduled work reliably, covering when to move work out of the request path, choosing a tool (Celery, RQ, Dramatiq, Sidekiq, BullMQ, Laravel queues, Oban, Hangfire, cloud queues like SQS, Cloud Tasks and Pub/Sub, Temporal for durable workflows), brokers (Redis, RabbitMQ, Postgres-backed queues), idempotency and at-least-once delivery, retries with exponential backoff and dead-letter queues, timeouts, concurrency and rate limits, job priorities, scheduling and cron, the transactional outbox pattern, long-running and multi-step workflows, observability (queue depth, latency, failure rates), graceful shutdown and deployments, and debugging stuck or duplicated jobs. Use when someone needs to send emails, process uploads, call slow APIs, run nightly tasks, or fix jobs that run twice, get lost, or pile up.
---

# Background Jobs and Queues

## 1. Context

Stack and framework, hosting, what the jobs do (emails, image processing, webhooks, reports, syncs), volume and latency needs, whether order matters, consequences of duplicates or losses, and current infrastructure (Redis? Postgres? cloud provider?).

## 2. When to use a background job

Anything slow (over a few hundred ms), unreliable (third-party APIs), resource-heavy, or scheduled: send the response quickly and process asynchronously, with a way to report status (polling endpoint, WebSocket, email when done).

## 3. Choosing a tool

- **Python**: Celery (feature-rich, Redis/RabbitMQ), RQ or Dramatiq (simpler), Huey.
- **Ruby**: Sidekiq (Redis), Solid Queue (database-backed, Rails 8 default), GoodJob (Postgres).
- **Node**: BullMQ (Redis).
- **Elixir**: Oban (Postgres, also SQLite/MySQL). **.NET**: Hangfire. **PHP**: Laravel queues. **Go**: River (Postgres), Asynq (Redis).
- **Cloud**: SQS + Lambda/workers, Google Cloud Tasks/Pub/Sub, Azure Queue Storage/Service Bus.
- **Durable workflows** (multi-step, long-running, human waits): Temporal, Inngest, AWS Step Functions, Restate.
- **Postgres-backed queues** (`SELECT ... FOR UPDATE SKIP LOCKED`) are great for moderate volume and give transactional enqueueing with your data.

## 4. The core rule: make jobs idempotent

Most queues deliver **at least once**: a job may run twice (worker crash after doing work but before acknowledging, retries, visibility timeouts). Design so running twice is safe:
- Use idempotency keys (e.g. `email_sent` flag or unique constraint on `(order_id, type)`).
- Check-then-act inside a transaction or with unique constraints.
- Pass IDs, not full objects; reload current state in the job.
- External APIs: send idempotency keys when supported (Stripe and many payment APIs do).

## 5. Retries, failures and dead letters

Retry transient errors with exponential backoff and jitter; cap attempts; don't retry permanent errors (validation, 4xx except 429); send exhausted jobs to a **dead-letter queue** with the error and payload; alert on DLQ growth; build a way to inspect and replay.

```python
# Celery example
@app.task(bind=True, autoretry_for=(TimeoutError, ConnectionError),
          retry_backoff=True, retry_jitter=True, max_retries=5, acks_late=True)
def send_receipt(self, order_id):
    order = Order.objects.get(id=order_id)
    if order.receipt_sent_at:
        return                      # idempotent: already done
    mailer.send_receipt(order)
    Order.objects.filter(id=order_id, receipt_sent_at__isnull=True).update(receipt_sent_at=now())
```
(`acks_late` acknowledges after the task finishes, so a crash causes redelivery: pair it with idempotency. Note a crash between sending and saving can still send twice; use the provider's idempotency key where possible.)

## 6. Enqueueing safely: the outbox pattern

Problem: you save an order and enqueue a job, but one succeeds and the other fails (or the job runs before the transaction commits and can't find the row). Solutions: enqueue **after commit** (`transaction.on_commit` in Django, `after_commit` in Rails), use a database-backed queue in the same transaction, or write events to an **outbox table** in the same transaction and have a relay publish them.

## 7. Timeouts, concurrency and limits

Set job timeouts (hard and soft); visibility timeout longer than the max job duration (SQS); limit concurrency per queue and per external API (rate-limit tokens); separate queues by priority and workload (fast emails vs. slow reports) so slow jobs don't block urgent ones; unique jobs/locks to prevent overlapping runs of the same task.

## 8. Scheduling

Cron-style schedulers (Celery beat, sidekiq-cron, BullMQ Job Schedulers (`queue.upsertJobScheduler`; the older repeatable-jobs API is deprecated), Kubernetes CronJobs, cloud schedulers); ensure only one scheduler instance runs (or use locks); make scheduled jobs idempotent and catch up safely after downtime; use UTC and be careful with DST.

## 9. Long and multi-step work

Break into smaller jobs (fan-out/fan-in), checkpoint progress, report progress to users, and consider a workflow engine when steps span hours/days or need compensation (sagas) on failure.

## 10. Observability

Metrics: queue depth/backlog, job latency (time waiting), duration, success/failure/retry rates, DLQ size, worker utilization. Logs with job ID and correlation ID from the originating request. Dashboards (Flower for Celery, Sidekiq Web, Bull Board) and alerts on backlog age.

## 11. Deployments and shutdown

Workers should finish or requeue current jobs on SIGTERM (graceful shutdown with a timeout); keep job payloads backward compatible across deploys (old jobs in the queue may run on new code); version job arguments; scale workers on queue depth.

## 12. Debugging

- **Jobs run twice**: at-least-once delivery, visibility timeout shorter than job duration, scheduler running on multiple instances, or retries after partial success.
- **Jobs lost**: in-memory broker without persistence, acks before processing with crashes, enqueue inside a rolled-back transaction.
- **Jobs stuck/piling up**: too few workers, one slow queue blocking others, deadlocks, external API rate limits, poison messages retrying forever.
- **Job can't find the record**: enqueued before the transaction committed.

## Output

Tool recommendation for their stack, job design with idempotency, retry/DLQ configuration, safe enqueueing approach, queue layout and concurrency limits, scheduling setup, monitoring metrics, deployment notes, and diagnosis of their specific failure.
