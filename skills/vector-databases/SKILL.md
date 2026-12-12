---
name: vector-databases
description: Choose, design and operate vector databases and vector search for semantic search, RAG and recommendations, covering embeddings basics (dimensions, distance metrics cosine, dot product, L2, normalization), choosing a store (pgvector in Postgres, SQLite-vec, Qdrant, Weaviate, Milvus, Pinecone, Chroma, LanceDB, Elasticsearch/OpenSearch, Redis, MongoDB Atlas, cloud services), approximate nearest neighbor indexes (HNSW parameters m, ef_construction, ef_search; IVF lists and probes; quantization), metadata filtering and multi-tenancy, hybrid search combining BM25 keywords with vectors (reciprocal rank fusion) and reranking, chunk and schema design, ingestion and re-embedding when models change, measuring recall and latency, scaling and cost, and common problems. Use when someone is picking a vector database, setting up pgvector, tuning HNSW, adding hybrid search, or debugging poor or slow semantic search results.
---

# Vector Databases

## 1. Context

Use case (RAG over documents, semantic search, recommendations, deduplication, image search), number of vectors now and in a year, embedding model and dimensions, update frequency, filtering needs (tenant, permissions, dates), latency and recall targets, existing infrastructure (already on Postgres? Elasticsearch?), and budget/ops capacity. For the full RAG pipeline, see rag-llm-apps.

## 2. Embedding basics

Vectors from an embedding model represent meaning; similar items are close. Use the **same model** for documents and queries (some models need query vs. document prefixes/instructions). Distance: cosine for most text embeddings (normalize vectors and use dot product for speed); match the metric the model was trained for. Dimensions affect storage and speed (e.g. 384–3072); some models support shorter "Matryoshka" truncation with small quality loss.

## 3. Choosing a store

- **Already on Postgres and under ~tens of millions of vectors**: **pgvector** (HNSW/IVFFlat indexes, SQL joins, transactions, filtering with regular columns); managed in Supabase, Neon, RDS, Cloud SQL, Azure.
- **Local/embedded or small apps**: SQLite-vec, Chroma, LanceDB, DuckDB VSS.
- **Dedicated engines** (high scale, advanced filtering, quantization, multi-tenancy): Qdrant, Weaviate, Milvus/Zilliz; **managed serverless**: Pinecone, Turbopuffer, cloud vector search services.
- **Already using search engines**: Elasticsearch/OpenSearch (kNN + BM25 hybrid), Redis, MongoDB Atlas Vector Search.
Start simple (pgvector or the database you have); move when you hit measured limits.

## 4. pgvector quick start

```sql
CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE chunks (
  id bigserial PRIMARY KEY,
  doc_id bigint NOT NULL,
  tenant_id bigint NOT NULL,
  content text NOT NULL,
  embedding vector(1024) NOT NULL
);

CREATE INDEX ON chunks USING hnsw (embedding vector_cosine_ops) WITH (m = 16, ef_construction = 64);
CREATE INDEX ON chunks (tenant_id);

-- query: <=> is cosine distance
SET hnsw.ef_search = 100;
SELECT id, content, 1 - (embedding <=> $1) AS similarity
FROM chunks
WHERE tenant_id = $2
ORDER BY embedding <=> $1
LIMIT 10;
```
Notes: build HNSW indexes after bulk loading for speed (raise `maintenance_work_mem`); `halfvec` halves storage; with selective filters, HNSW may return fewer results than requested: use iterative index scans (`hnsw.iterative_scan`, added in 0.8; on by default for HNSW in pgvector 1.0) or partial indexes/partitioning per tenant.

## 5. ANN index tuning

- **HNSW**: `m` (connections per node; higher = better recall, more memory), `ef_construction` (build quality), `ef_search` (query-time recall vs. latency). Raise `ef_search` first when recall is low.
- **IVF**: `lists` (clusters; often around rows/1000 for up to 1M rows in pgvector guidance) and `probes` at query time (default sqrt(lists) in pgvector 1.0); needs training data present before index build.
- **Quantization** (scalar/int8, binary, product quantization) cuts memory a lot; rescore top candidates with full vectors to recover accuracy.
Measure **recall@k** against exact (brute-force) search on a sample of queries while tuning.

## 6. Filtering and multi-tenancy

Store filterable metadata (tenant, permissions, language, date, source) alongside vectors; apply filters inside the vector query (pre-filtering) rather than after retrieval to avoid empty results; for strong isolation use separate collections/namespaces/partitions per tenant; always enforce permissions server-side.

## 7. Hybrid search and reranking

Vectors miss exact terms (product codes, names, rare words); keyword search (BM25) misses paraphrases. Combine: run both and merge with **reciprocal rank fusion** (score = Σ 1/(k + rank), k often 60), or use engines with built-in hybrid search. Then **rerank** the top ~50 with a cross-encoder reranker model for better top-5 quality.

## 8. Data design and ingestion

Chunk sensibly (by structure, a few hundred tokens with overlap where helpful), keep source references (doc ID, URL, page), store the text or a pointer, deduplicate, batch embedding calls, make ingestion idempotent (upserts by stable IDs), and track the **embedding model version** per vector: changing models requires re-embedding everything (vectors from different models aren't comparable); plan dual-write/backfill for migrations.

## 9. Evaluation

Build a test set of queries with known relevant documents; measure recall@k, MRR or nDCG, and end-to-end answer quality for RAG; check latency p50/p95 under expected load; re-run after tuning or model changes.

## 10. Scaling and cost

Memory is the main cost (vectors × dimensions × bytes, plus index overhead, often 1.5–2× raw for HNSW); reduce with lower dimensions, halfvec/quantization, or disk-based indexes (e.g. DiskANN-style); shard/replicate for throughput; managed services price by storage, reads and writes: estimate with your numbers.

## 11. Common problems

- Irrelevant results: wrong metric, mismatched query/document prefixes, poor chunking, need for hybrid search or reranking, or the embedding model is weak for the domain/language.
- Missing exact matches: add keyword search.
- Fewer results than `LIMIT` with filters: post-filtering on HNSW candidates; enable iterative scans, raise `ef_search`, or use partitioned indexes.
- Slow queries: no index used (check `EXPLAIN`), `ef_search` too high, index doesn't fit in memory.
- Results changed after model upgrade: mixed embeddings from two models.

## Output

A store recommendation with reasons, schema and index definitions, query code with filtering, HNSW/IVF settings with a tuning method, hybrid search and reranking plan, ingestion and re-embedding strategy, an evaluation set and metrics, cost estimate, and fixes for their issues.
