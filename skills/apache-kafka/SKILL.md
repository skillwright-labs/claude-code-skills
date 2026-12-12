---
name: apache-kafka
description: Design, build and troubleshoot Apache Kafka event streaming, covering topics, partitions and keys, replication and min.insync.replicas, producer settings (acks, idempotence, batching, compression), consumer groups and rebalancing, offset commits and delivery semantics (at-most-once, at-least-once, exactly-once with transactions), consumer lag, ordering guarantees, retention and compaction, schemas with Avro/Protobuf/JSON Schema and a schema registry, Kafka Connect, Kafka Streams and ksqlDB/Flink basics, KRaft mode (no ZooKeeper), security (TLS, SASL, ACLs), sizing partitions, managed options (Confluent Cloud, MSK, Redpanda-compatible), and common errors. Use when someone is designing event-driven systems with Kafka, writing producers/consumers, debugging lag or rebalances, or operating a cluster.
---

# Apache Kafka

## 1. Context

Kafka version and mode (Kafka 4.x runs only in KRaft mode; ZooKeeper was removed), managed vs. self-hosted, client language/library (Java, librdkafka-based clients like confluent-kafka-python and Go, KafkaJS), throughput and latency needs, ordering and delivery requirements, and the exact error or symptom (lag graphs, rebalance logs).

## 2. Data modelling

- **Topic** per event type or domain stream; **partitions** set parallelism (consumers in a group ≤ partitions are active).
- **Keys** determine partitions: same key → same partition → ordered. Choose keys by the entity that needs ordering (order_id, account_id); beware hot keys.
- Events should be facts ("OrderPlaced") with IDs, timestamps and schema versions; avoid giant payloads (store blobs elsewhere, send references).
- **Retention** (time/size) vs. **compaction** (keep latest value per key, for changelog/state topics).

## 3. Producers

```python
from confluent_kafka import Producer

p = Producer({
    "bootstrap.servers": "broker:9092",
    "enable.idempotence": True,   # implies acks=all, safe retries without duplicates per partition
    "compression.type": "zstd",
    "linger.ms": 10,
})

def on_delivery(err, msg):
    if err:
        print(f"delivery failed: {err}")

p.produce("orders", key=order_id, value=payload_bytes, on_delivery=on_delivery)
p.poll(0)        # serve delivery callbacks
p.flush(10)      # before exit
```
`acks=all` with topic `replication.factor=3` and `min.insync.replicas=2` for durability; handle delivery failures (retry/dead-letter); transactions for exactly-once across topics (consume-transform-produce).

## 4. Consumers

```python
from confluent_kafka import Consumer

c = Consumer({
    "bootstrap.servers": "broker:9092",
    "group.id": "billing",
    "auto.offset.reset": "earliest",
    "enable.auto.commit": False,
})
c.subscribe(["orders"])
try:
    while True:
        msg = c.poll(1.0)
        if msg is None:
            continue
        if msg.error():
            print(msg.error()); continue
        process(msg)                   # make this idempotent
        c.commit(message=msg, asynchronous=False)
finally:
    c.close()
```
Commit **after** processing for at-least-once (per-message synchronous commits are slow: commit every N messages, or asynchronously plus a synchronous commit on shutdown); make processing idempotent (dedupe by event ID, upserts) because duplicates happen on retries and rebalances. Keep processing time under `max.poll.interval.ms` or the consumer is kicked out (rebalance); reduce rebalance disruption with static membership (`group.instance.id`) and, on Kafka 4.x brokers with librdkafka ≥ 2.10, `group.protocol=consumer` (KIP-848 incremental server-side rebalances; ignores `partition.assignment.strategy`), otherwise `partition.assignment.strategy=cooperative-sticky`.

## 5. Ordering and semantics

Ordering is per partition only. Retries with idempotence preserve ordering; without idempotence, `max.in.flight.requests.per.connection > 1` can reorder. Exactly-once requires transactions or idempotent sinks: producer with `transactional.id`, `init_transactions()`, then per batch `begin_transaction()`, produce, `send_offsets_to_transaction(c.position(c.assignment()), c.consumer_group_metadata())`, `commit_transaction()` (abort on error); downstream consumers read with `isolation.level=read_committed` (librdkafka's default; Java defaults to read_uncommitted).

## 6. Schemas and evolution

Use a schema registry with Avro/Protobuf/JSON Schema; enforce compatibility (BACKWARD is common: add optional fields with defaults, don't remove or rename required fields); version event types.

## 7. Integration and processing

Kafka Connect for databases (Debezium CDC), object storage and search sinks; single message transforms for light changes; Kafka Streams (Java) or Flink for stateful processing (joins, windows, aggregations); dead-letter topics for poison messages.

## 8. Operations

Monitor consumer lag (per partition), under-replicated partitions, request latency, disk usage; plan partition counts for peak throughput and consumer parallelism (adding partitions later changes key→partition mapping); security with TLS, SASL (SCRAM/OAUTHBEARER) and ACLs; quotas for noisy clients; tiered storage for long retention where supported.

## 9. Common problems

Growing lag (slow processing, too few partitions/consumers, hot partition), rebalance storms (long processing, short session timeouts, deployments), duplicates (commit after processing + idempotency), lost messages (auto-commit before processing, `acks=1`), `NOT_ENOUGH_REPLICAS` (min ISR unmet), message too large (`message.max.bytes`/`max.request.size`), and serialization errors from schema drift.

## Output

Topic and key design with partition/replication settings, producer and consumer code with safe configs, delivery-semantics explanation for the use case, schema and evolution plan, monitoring checklist, and diagnosis of lag/rebalance issues.
