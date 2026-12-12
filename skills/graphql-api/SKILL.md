---
name: graphql-api
description: Design, build and consume GraphQL APIs, covering schema design (types, nullability, input types, enums, interfaces and unions), queries, mutations and subscriptions, resolvers, the N+1 problem and DataLoader, pagination with connections/cursors, error handling patterns, authentication and field-level authorization, query depth/complexity limits and persisted queries, caching, schema evolution and deprecation, federation basics, testing, and client usage with Apollo Client, urql or Relay plus code generation. Use when someone is building a GraphQL server, writing queries on a client, debugging resolvers or performance, or deciding between GraphQL and REST.
---

# GraphQL API

## 1. Context

Server library (Apollo Server, GraphQL Yoga, Mercurius, Strawberry, Graphene, gqlgen, Hot Chocolate, Pothos/Nexus code-first, or SDL-first), client (Apollo Client, urql, Relay, plain fetch), data sources, auth, and whether the API is public or internal. GraphQL suits many clients with different data needs; REST may be simpler for basic CRUD, file-heavy or cache-at-CDN APIs.

## 2. Schema design

```graphql
type Query {
  product(id: ID!): Product
  products(first: Int = 20, after: String, filter: ProductFilter): ProductConnection!
}

type Mutation {
  createProduct(input: CreateProductInput!): CreateProductPayload!
}

type Product {
  id: ID!
  name: String!
  priceCents: Int!
  category: Category
  reviews(first: Int = 10, after: String): ReviewConnection!
}

input CreateProductInput { name: String!, priceCents: Int!, categoryId: ID }

type CreateProductPayload { product: Product, errors: [UserError!]! }
type UserError { field: [String!], message: String! }
```
Model the domain for clients, not the database; nullable by default for fields that can fail independently, non-null where guaranteed; input types and payload types for mutations; enums for fixed sets; descriptions on types and fields; avoid generic `JSON` scalars.

## 3. Resolvers and N+1

Resolving `products { category { name } }` naively runs one category query per product. Use **DataLoader** (or the framework's batching) per request to batch and cache lookups by key; create loaders per request (not globally) so caches don't leak between users. Keep resolvers thin: delegate to services that also enforce authorization.

## 4. Pagination

Cursor-based connections (`edges { node cursor }`, `pageInfo { hasNextPage endCursor }`) for large or changing lists; cap `first` (e.g. max 100).

## 5. Errors

Expected business errors (validation, not found, permission) as typed results in payloads (`UserError`, or union result types) so clients handle them; unexpected failures in the `errors` array with an error code in `extensions` and no stack traces/internal messages in production.

## 6. Security and performance

- Authenticate per request (context), authorize in the business layer or per field, never rely on hiding fields from the schema.
- Limit query depth, complexity/cost and pagination size; timeouts; rate limit per client.
- Disable introspection in production for private APIs if your threat model calls for it (it's not a security boundary by itself); use persisted queries/trusted documents for first-party clients to block arbitrary queries.
- Caching: per-request DataLoader caches, response caching with care for user-specific data, CDN caching for public persisted GET queries.

## 7. Evolution

Add fields freely; deprecate with `@deprecated(reason: "Use priceCents")` and monitor usage before removing; never change a field's meaning or type in place; schema checks in CI (e.g. GraphQL Inspector, Apollo/Hive schema registry) to catch breaking changes. Federation/supergraphs combine services owned by different teams.

## 8. Clients

Write named operations with only the fields needed; use fragments colocated with components; generate types with GraphQL Code Generator (or Relay compiler); normalize caches by `id` + `__typename`; update the cache after mutations (refetch, cache update functions or returning the changed objects).

## 9. Testing

Unit test services; integration-test the schema by executing operations against a test server with seeded data; test authorization (another user's data returns null/error), N+1 query counts, and complexity limits.

## Output

Schema SDL (or code-first equivalent) with descriptions, resolvers with DataLoader batching, error-handling pattern, auth checks, limits configuration, example client operations with generated types, and tests.
