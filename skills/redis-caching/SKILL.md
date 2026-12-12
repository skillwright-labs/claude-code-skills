---
name: redis-caching
description: Use Redis (and compatible servers like Valkey) well for caching and fast data structures, covering what to cache, cache-aside and write-through patterns, key naming, TTLs and expiry jitter, invalidation, cache stampede protection, data structures (strings, hashes, lists, sets, sorted sets, streams), rate limiting, distributed locks and their limits, sessions, queues and pub/sub, memory limits and eviction policies, persistence (RDB/AOF), replication and clustering basics, security, and debugging slow or memory-heavy Redis. Use when someone is adding a cache, designing Redis keys, building a rate limiter or leaderboard, or troubleshooting Redis.
---

# Redis Caching

## 1. Context

Redis or Valkey version and hosting (self-managed, ElastiCache/MemoryDB, Upstash, Redis Cloud), client library, data sizes and request rates, whether data in Redis is a cache (rebuildable) or primary data (needs persistence/backups), and the problem (latency, DB load, memory, errors). Note licensing: Redis changed licences in 2024 (and added AGPL as an option in Redis 8); Valkey is the BSD-licensed fork; both speak the same protocol for common use.

## 2. What to cache

Expensive, frequently read, tolerably stale data: computed results, API responses, rendered fragments, session data, lookup tables. Don't cache without measuring; define acceptable staleness per item; never treat a cache as the source of truth unless designed as primary storage.

## 3. Cache-aside (most common)

```python
import json, random
import redis

r = redis.Redis(host="localhost", port=6379, decode_responses=True)

def get_product(product_id: int) -> dict:
    key = f"product:v1:{product_id}"
    cached = r.get(key)
    if cached is not None:
        return json.loads(cached)
    product = db_fetch_product(product_id)          # your DB call
    if product is None:
        r.set(key, "null", ex=30)                   # cache misses briefly
        return None
    ttl = 300 + random.randint(0, 60)              # jitter avoids synchronized expiry
    r.set(key, json.dumps(product), ex=ttl)
    return product

def update_product(product_id: int, data: dict) -> None:
    db_update_product(product_id, data)
    r.delete(f"product:v1:{product_id}")          # invalidate after the write commits
```
Key naming: `object:version:id` (bump the version to invalidate a whole shape after schema changes). Always set TTLs on cache keys. Cache "not found" briefly to stop repeated misses for missing IDs.

## 4. Stampedes and hot keys

When a popular key expires, many requests hit the database at once. Mitigations: TTL jitter, a short lock so one request rebuilds (`SET lock:key token NX PX 5000`) while others serve stale data or wait briefly, early probabilistic refresh, or background refresh for known hot keys. Hot keys in a cluster: local in-process caching with a short TTL.

## 5. Data structures for common jobs

- **Hashes**: objects with fields (`HSET user:42 name Ada plan pro`).
- **Sorted sets**: leaderboards and time-ordered indexes (`ZADD`, `ZRANGE ... REV WITHSCORES`).
- **Sets**: unique membership, tags.
- **Lists**: simple queues (`LPUSH` / `BRPOP`), but **Streams** (`XADD`, consumer groups, `XACK`) for reliable processing with acknowledgement.
- **Rate limiting**: fixed window with `INCR` + `EXPIRE` (set the expiry when the counter is created, atomically: a Lua script, `SET key 0 EX 60 NX` + `INCR` inside one `MULTI`/`EXEC`, or `INCR` then `EXPIRE key 60 NX` (Redis 7+); a bare SET-then-INCR can leave a counter with no TTL if the key expires in between), or sliding window with sorted sets.
- **Pub/Sub**: fire-and-forget messages (lost if no subscriber is connected); use Streams when delivery matters.

## 6. Locks

`SET lock:resource <unique-token> NX PX 30000`, release only if the token matches (Lua script compare-and-delete). Single-instance locks are fine for efficiency (avoiding duplicate work); for correctness-critical mutual exclusion, locks can fail under failover/pauses: use fencing tokens or a database constraint instead.

## 7. Memory, eviction, persistence

Set `maxmemory` and an eviction policy (`allkeys-lru`/`allkeys-lfu` for pure caches; `volatile-*` or `noeviction` when Redis also holds data that must not be evicted). Find big keys with `redis-cli --bigkeys`/`--memkeys` and `MEMORY USAGE key`. Persistence: none for pure caches; RDB snapshots and/or AOF for durability; backups tested if Redis holds primary data.

## 8. Operations and security

Avoid `KEYS *` in production (use `SCAN`); watch `SLOWLOG GET`, `INFO` stats (hit rate, evictions, memory, connected clients), latency and connection counts (use pooling). Security: never expose Redis to the internet; require auth (ACL users with least privilege), TLS where supported, block dangerous commands via ACLs (`-@dangerous`; rename-command is legacy), private networking. Replication + Sentinel or managed failover for high availability; Cluster for sharding (multi-key operations need keys in the same hash slot via `{hashtags}`).

## Output

Key schema with TTLs, code for the chosen pattern in the person's language and client, invalidation strategy, stampede protection where traffic warrants it, memory/eviction settings, and monitoring commands, with the risks of serving stale data stated.
