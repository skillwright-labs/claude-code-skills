---
name: mongodb-database
description: Design, query and tune MongoDB databases, covering document modelling (embedding vs. referencing, common schema patterns), CRUD and the aggregation pipeline, indexes (compound and the ESR rule, multikey, text, TTL, partial) and reading explain plans, schema validation, transactions, drivers and Mongoose, pagination, Atlas Search and vector search basics, replication and sharding concepts, backups, and security. Use when someone is designing a MongoDB schema, writing queries or aggregations, has a slow query, or is choosing between embedding and referencing.
---

# MongoDB Database

## 1. Context

MongoDB version and hosting (Atlas, self-managed), driver or ODM (Node driver, Mongoose, PyMongo/Motor, Spring Data), collection sizes and growth, read/write patterns, and for slow queries the query plus `explain("executionStats")` output and existing indexes (`db.coll.getIndexes()`).

## 2. Modelling: design for access patterns

- **Embed** data read together and owned by the parent (order line items, addresses) when the embedded array is bounded.
- **Reference** when data is shared, large, unbounded or updated independently (users ↔ orders, products in many carts).
- Avoid unbounded arrays (comments on a viral post): use a separate collection or the bucket pattern. Documents are limited to 16 MB.
- Useful patterns: extended reference (copy a few frequently read fields), computed (store totals updated on write), bucket (time series; or native time series collections), subset (recent items embedded, rest referenced), schema versioning field.
- Add `$jsonSchema` validation for critical fields even though MongoDB is flexible.

## 3. Queries and aggregation

```javascript
// Top 5 customers by revenue in 2026 (orders reference customers)
db.orders.aggregate([
  { $match: { status: "paid", createdAt: { $gte: ISODate("2026-01-01"), $lt: ISODate("2027-01-01") } } },
  { $group: { _id: "$customerId", revenue: { $sum: "$totalCents" }, orders: { $sum: 1 } } },
  { $sort: { revenue: -1 } },
  { $limit: 5 },
  { $lookup: { from: "customers", localField: "_id", foreignField: "_id", as: "customer" } },
  { $unwind: "$customer" },
  { $project: { _id: 0, name: "$customer.name", revenue: 1, orders: 1 } }
])
```
Put `$match` (and `$sort` + `$limit`) early so indexes are used; `$lookup` after reducing documents; project only needed fields. Store money as integers (cents) or `Decimal128`, dates as `Date`.

## 4. Indexes

- Compound index field order follows **ESR**: Equality fields first, then Sort fields, then Range fields. Example for `{status: "paid", createdAt: {$gte: …}}` sorted by `createdAt`: `{ status: 1, createdAt: -1 }`.
- Multikey indexes on arrays, TTL indexes for expiring data (`expireAfterSeconds`), partial indexes for subsets, unique indexes for integrity, text indexes or Atlas Search for full-text, Atlas Vector Search for embeddings.
- Read `explain("executionStats")`: `IXSCAN` vs. `COLLSCAN`, `totalDocsExamined` vs. `nReturned` (close to 1:1 is good), in-memory `SORT` stages (add an index matching the sort).
- Build indexes on large production collections during low traffic and monitor; remove unused indexes: check `$indexStats` on every member over a full business cycle (counters reset on restart), then `hideIndex()` before dropping.

## 5. Writes, transactions, consistency

Single-document operations are atomic, so modelling related data in one document often avoids transactions. Multi-document transactions exist (replica sets/sharded clusters; local dev needs a single-node replica set: `mongod --replSet rs0` then `rs.initiate()`) but keep them short. Use write concern `majority` for important writes and appropriate read concern/preference; upserts and `$inc`/`$push`/`$set` operators instead of read-modify-write races.

## 6. Pagination

Range-based pagination on an indexed field (`_id` or `createdAt` + `_id`): `find({ _id: { $gt: lastId } }).sort({ _id: 1 }).limit(20)` instead of large `skip()`.

## 7. Mongoose notes

Define schemas with types, validation and indexes; `lean()` for read-only queries (plain objects, faster); `populate` adds a query per populated path (nested or looped populates multiply them); beware middleware differences between document and query hooks.

## 8. Operations and security

Replica sets for high availability (3+ members); sharding for horizontal scale with a carefully chosen shard key (high cardinality, even distribution, matches common queries; changing it later is costly). Backups with point-in-time restore (Atlas) or tested `mongodump`/filesystem snapshots. Security: authentication on, role-based least-privilege users, TLS, never bind to public interfaces without auth (exposed databases get ransomed), IP access lists, encryption at rest, and sanitize user input to prevent operator injection (`{ $gt: "" }` in a login query): cast inputs to strings or use Mongoose `sanitizeFilter`.

## Output

A schema design with embedding/referencing choices explained, example documents, queries/aggregations, index definitions with ESR reasoning, explain-plan interpretation, and validation rules.
