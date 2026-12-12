---
name: prisma-drizzle-orm
description: Model, query and migrate databases from TypeScript with Prisma ORM and Drizzle ORM, covering choosing between them (Prisma schema language and generated client vs. Drizzle SQL-like TypeScript schema), schema design (relations, enums, indexes, unique constraints, composite keys), migrations in development and production (prisma migrate dev/deploy, drizzle-kit generate/migrate/push), type-safe queries (filters, relations with include/select or relational queries, pagination, aggregations), transactions, raw SQL safely, N+1 avoidance, connection pooling and serverless/edge setups (driver adapters, Neon, PlanetScale, Turso, Supabase, Cloudflare D1), seeding, testing with real databases, performance and logging, and common errors. Use when someone is setting up Prisma or Drizzle, designing a schema, writing a tricky query, fixing a migration, or debugging connection limits in serverless.
---

# Prisma and Drizzle ORM

## 1. Context

Database (PostgreSQL, MySQL, SQLite, SQL Server, MongoDB for Prisma 6 only; Prisma 7 has no MongoDB support), framework (Next.js, Remix/React Router, NestJS, Express, Hono), runtime (Node, Bun, serverless, edge), team SQL comfort, and existing schema.

**Choosing**:
- **Prisma**: declarative `schema.prisma`, generated fully-typed client, great DX and migrations, Prisma Studio; abstracts SQL more; Prisma 7 is Rust-free: every client needs a driver adapter (e.g. `@prisma/adapter-pg`), CLI config lives in `prisma.config.ts` (seed under `migrations.seed`), the generator is `provider = "prisma-client"` with a required `output` path, and `.env` isn't loaded automatically (check current docs; Prisma 8 is in release candidate).
- **Drizzle**: schema in TypeScript, SQL-like query builder plus a relational query API, thin runtime, very edge/serverless friendly; you think in SQL.
Both are solid; pick by team preference for abstraction vs. SQL closeness.

## 2. Prisma schema example

```prisma
model User {
  id        String   @id @default(cuid())
  email     String   @unique
  name      String?
  posts     Post[]
  createdAt DateTime @default(now())
}

model Post {
  id        Int      @id @default(autoincrement())
  title     String
  published Boolean  @default(false)
  author    User     @relation(fields: [authorId], references: [id], onDelete: Cascade)
  authorId  String
  @@index([authorId])
}
```
Queries:
```ts
const posts = await prisma.post.findMany({
  where: { published: true, author: { email: { endsWith: "@example.com" } } },
  include: { author: { select: { name: true } } },
  orderBy: { id: "desc" },
  take: 20,
  cursor: lastId ? { id: lastId } : undefined,
  skip: lastId ? 1 : 0,
});
```

## 3. Drizzle schema example

```ts
import { pgTable, text, integer, boolean, timestamp, index, serial } from "drizzle-orm/pg-core";
import { relations } from "drizzle-orm";   // stable 0.x API; Drizzle 1.0 (RC) uses defineRelations and drizzle({ relations })

export const users = pgTable("users", {
  id: text("id").primaryKey(),
  email: text("email").notNull().unique(),
  name: text("name"),
  createdAt: timestamp("created_at").defaultNow().notNull(),
});

export const posts = pgTable("posts", {
  id: serial("id").primaryKey(),
  title: text("title").notNull(),
  published: boolean("published").default(false).notNull(),
  authorId: text("author_id").notNull().references(() => users.id, { onDelete: "cascade" }),
}, (t) => [index("posts_author_idx").on(t.authorId)]);

export const usersRelations = relations(users, ({ many }) => ({ posts: many(posts) }));
export const postsRelations = relations(posts, ({ one }) => ({
  author: one(users, { fields: [posts.authorId], references: [users.id] }),
}));
```
Queries:
```ts
import { eq, desc } from "drizzle-orm";
const rows = await db.select({ id: posts.id, title: posts.title, author: users.name })
  .from(posts).innerJoin(users, eq(posts.authorId, users.id))
  .where(eq(posts.published, true)).orderBy(desc(posts.id)).limit(20);

const withAuthors = await db.query.posts.findMany({ with: { author: true }, limit: 20 });
```

## 4. Migrations

- **Prisma**: `prisma migrate dev --name add_posts` (creates and applies the SQL migration; in Prisma 7 it no longer runs `prisma generate` or seeding, so run them yourself); `prisma migrate deploy` in CI/production; never `migrate dev` or `db push` against production; review generated SQL; `prisma db pull` to introspect existing databases.
- **Drizzle**: `drizzle-kit generate` (SQL files from schema diff) + `drizzle-kit migrate`, or `drizzle-kit push` for quick prototyping only; `drizzle-kit pull` to introspect.
- Both: commit migrations; for zero-downtime changes use expand/contract (add nullable column → backfill → enforce constraint → remove old column later); renames can be generated as drop+add: edit the migration to rename instead of losing data.

## 5. Transactions and raw SQL

Prisma: `prisma.$transaction(async (tx) => { ... })` (interactive) or array form; Drizzle: `db.transaction(async (tx) => { ... })`. Raw SQL: Prisma `` prisma.$queryRaw`SELECT ... WHERE id = ${id}` `` (tagged template is parameterized; never use `$queryRawUnsafe` with user input), Drizzle `` sql`...${value}` `` (parameterized).

## 6. Performance

- Avoid N+1: fetch relations in one query (`include`/`with`) or batch with `in` filters; don't query inside loops.
- Select only needed columns; add indexes for filters, joins and sort columns (check with `EXPLAIN ANALYZE`).
- Cursor pagination for large tables instead of large offsets.
- Log queries in development (Prisma `log: ["query"]`; Drizzle `logger: true`).

## 7. Serverless and edge

Serverless functions open many connections: use a pooler (PgBouncer, Supabase pooler, Neon pooled endpoint, Prisma Accelerate) or HTTP/WebSocket drivers (Neon serverless driver, PlanetScale, Turso/libSQL, Cloudflare D1/Hyperdrive). Instantiate the client once per process (global singleton in Next.js dev to avoid "too many clients" during hot reload).

## 8. Seeding and testing

Seed scripts (Prisma `prisma db seed` configured in config; Drizzle `drizzle-seed` or a custom script); test against a real database (Docker/Testcontainers or a branch database) rather than mocking the ORM; reset between tests with transactions rolled back or truncation.

## 9. Common errors

- Prisma `P2002` unique constraint failed; `P2025` record not found (for update/delete); `P1001` can't reach database (URL, network, SSL); "Prisma Client did not initialize yet" (run `prisma generate`, check output path).
- Too many connections in serverless: pooler/driver adapters, singleton client.
- Drizzle type errors after schema changes: regenerate migrations and restart the TS server; relation queries need `relations` defined and passed in `drizzle({ schema })`.
- Migration drift (database differs from migration history): don't edit applied migrations; create a new one; in dev, reset.
- Date/timezone surprises: store UTC (`timestamptz` in Postgres).

## Output

An ORM recommendation, schema for their domain with relations and indexes, typed query examples for their use cases, migration workflow for dev and production, transaction and raw SQL patterns, serverless connection setup, testing approach, and fixes for their errors.
