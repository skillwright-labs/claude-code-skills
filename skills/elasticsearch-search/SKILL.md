---
name: elasticsearch-search
description: Build and tune search with Elasticsearch or OpenSearch, covering index design and mappings (text vs. keyword, multi-fields, dynamic mapping pitfalls), analyzers and tokenizers (language analyzers, synonyms, edge n-grams for autocomplete), the Query DSL (match, multi_match, bool with must/should/filter, term vs. match), relevance tuning (BM25, boosting, function_score), pagination with search_after and point in time, aggregations, highlighting, vector and hybrid search (dense_vector, kNN, semantic search), bulk indexing, aliases and reindexing for zero-downtime mapping changes, shards and replicas sizing, index lifecycle management, security basics, and common errors. Use when someone is building search features, writing Elasticsearch/OpenSearch queries or mappings, improving relevance, or debugging cluster health or slow queries.
---

# Elasticsearch Search

## 1. Context

Engine and version (Elasticsearch 8.x/9.x or OpenSearch 2.x/3.x: APIs are similar but diverge in licensing, vector search and some features), hosting (self-managed, Elastic Cloud, Amazon OpenSearch Service), data volume and update rate, search use case (site search, logs, e-commerce, autocomplete, semantic search), languages, and the failing request with its response.

## 2. Mappings

Define explicit mappings; dynamic mapping guesses types and can explode field counts.
```json
PUT products
{
  "settings": {
    "analysis": {
      "filter": {
        "en_synonyms":   { "type": "synonym_graph", "synonyms": ["tv, television", "laptop, notebook"] },
        "en_possessive": { "type": "stemmer", "language": "possessive_english" },
        "en_stop":       { "type": "stop", "stopwords": "_english_" },
        "en_stem":       { "type": "stemmer", "language": "english" }
      },
      "analyzer": {
        "en_search": { "tokenizer": "standard", "filter": ["en_possessive", "lowercase", "en_synonyms", "en_stop", "en_stem"] }
      },
      "normalizer": { "lc": { "type": "custom", "filter": ["lowercase"] } }
    }
  },
  "mappings": {
    "dynamic": "strict",
    "properties": {
      "name":        { "type": "text", "analyzer": "english", "search_analyzer": "en_search",
                       "fields": { "raw": { "type": "keyword" } } },
      "description": { "type": "text", "analyzer": "english" },
      "brand":       { "type": "keyword", "normalizer": "lc" },
      "price":       { "type": "scaled_float", "scaling_factor": 100 },
      "in_stock":    { "type": "boolean" },
      "created_at":  { "type": "date" }
    }
  }
}
```
`text` = analyzed full-text search; `keyword` = exact values for filters, sorting and aggregations. Multi-fields give both. Mappings for existing fields can't be changed in place: create a new index and reindex.

## 3. Queries

```json
GET products/_search
{
  "query": {
    "bool": {
      "must":   [{ "multi_match": { "query": "wireless headphones", "fields": ["name^3", "description"], "type": "best_fields" } }],
      "filter": [{ "term": { "in_stock": true } }, { "range": { "price": { "lte": 200 } } }],
      "should": [{ "term": { "brand": { "value": "acme", "boost": 2 } } }]
    }
  },
  "aggs": { "brands": { "terms": { "field": "brand", "size": 20 } } },
  "highlight": { "fields": { "name": {}, "description": {} } },
  "size": 20
}
```
`filter` clauses don't score and are cached: use them for yes/no conditions. `term` on `text` fields usually fails to match (the indexed tokens are analyzed): use `match` for text, `term` for keyword.

## 4. Relevance tuning

Build a judgment list of real queries and expected results, measure (precision@k, NDCG with the rank evaluation API), then tune: field boosts, phrase matching boosts (`match_phrase` in `should`), synonyms, stemming choice, `function_score` for popularity/recency, and `minimum_should_match`. Use the `_explain` API and `"explain": true` to understand scores. Change one thing at a time.

## 5. Autocomplete and typos

`search_as_you_type` field type or edge n-gram analyzers (index-time) for prefix matching, completion suggester for fast suggestions, `fuzziness: "AUTO"` in match queries for typo tolerance (watch performance and false positives).

## 6. Vector and hybrid search

`dense_vector` fields with kNN search (HNSW), embedding at ingest (inference pipelines) or in the application; hybrid search combining BM25 and vectors (reciprocal rank fusion or weighted scores) usually beats either alone; quantization to cut memory; filter-aware kNN.

## 7. Pagination and large results

`from`/`size` for shallow pages (default max window 10,000); `search_after` with a point in time (PIT) for deep pagination and exports; avoid the scroll API for user-facing pagination.

## 8. Indexing and operations

Bulk API with batches of ~5–15 MB, refresh interval relaxed during large loads, aliases for zero-downtime reindexing (`products` alias → `products_v2`), shard sizing (aim for roughly 10–50 GB per shard; avoid thousands of tiny shards), replicas for availability and read throughput, ILM/ISM for time-series data (rollover, delete), snapshots to object storage for backups, security with TLS, authentication and role-based access (never expose the cluster publicly).

Zero-downtime mapping change:
```json
POST _reindex
{ "source": { "index": "products_v1" }, "dest": { "index": "products_v2" } }

POST _aliases
{ "actions": [
    { "remove": { "index": "products_v1", "alias": "products" } },
    { "add":    { "index": "products_v2", "alias": "products" } }
] }
```
(Create `products_v2` with the new mapping first; the alias swap is atomic.)

## 9. Common problems

Cluster `yellow` (unassigned replicas; normal on a single node) or `red` (unassigned primaries: check `_cluster/allocation/explain`), disk watermarks blocking writes (`flood_stage` makes indices read-only), mapping explosion, `circuit_breaking_exception` (memory pressure from large aggregations), slow queries (use the slow log and profile API; wildcard and regex queries on large text fields are expensive), and version conflicts on concurrent updates.

## Output

Index mappings and analyzers, Query DSL requests with explanations, relevance tuning plan with an evaluation method, autocomplete and vector search setups, reindexing via aliases, shard sizing guidance, and diagnosis of cluster or query issues.
