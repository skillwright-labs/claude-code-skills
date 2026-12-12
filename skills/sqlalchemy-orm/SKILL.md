---
name: sqlalchemy-orm
description: Use SQLAlchemy 2.0 effectively in Python applications, covering engines and connection pools, sessions and the unit of work, declarative models with Mapped and mapped_column type annotations, relationships (one-to-many, many-to-many, back_populates, cascades), 2.0-style queries with select(), where, joins and scalars, loading strategies to prevent N+1 queries (selectinload, joinedload, raiseload), inserts, upserts and bulk operations, transactions and session lifecycle in web apps (FastAPI dependencies, Flask-SQLAlchemy), async SQLAlchemy with asyncio drivers, Alembic migrations (autogenerate and its limits), testing with transactions rolled back, raw SQL with text(), performance and logging, and migrating from 1.x Query API. Use when someone is writing SQLAlchemy models or queries, fixing DetachedInstanceError or lazy-loading errors, setting up Alembic, or using SQLAlchemy with FastAPI or async.
---

# SQLAlchemy 2.0

## 1. Context

Database and driver (psycopg 3, asyncpg, mysqlclient/PyMySQL, sqlite), framework (FastAPI, Flask, scripts, Celery), sync or async, SQLAlchemy version (2.0/2.1 style strongly preferred), and existing models or legacy 1.x code.

## 2. Engine, models, session

```python
from datetime import datetime
from sqlalchemy import ForeignKey, String, create_engine, func, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column, relationship, selectinload

class Base(DeclarativeBase):
    pass

class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(255), unique=True)
    name: Mapped[str | None]
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    posts: Mapped[list["Post"]] = relationship(back_populates="author", cascade="all, delete-orphan")

class Post(Base):
    __tablename__ = "posts"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(200))
    author_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    author: Mapped["User"] = relationship(back_populates="posts")

engine = create_engine("postgresql+psycopg://user:pass@localhost/app", pool_pre_ping=True)

with Session(engine) as session:
    stmt = (
        select(User)
        .where(User.email.endswith("@example.com"))
        .options(selectinload(User.posts))      # avoid N+1
        .order_by(User.id)
        .limit(20)
    )
    for user in session.scalars(stmt):
        print(user.email, len(user.posts))
```
`Mapped[str | None]` makes a nullable column; non-Optional types are NOT NULL.

## 3. Sessions and transactions

- A Session is a unit of work: add/modify objects, then `commit()`; use `with Session(engine) as session, session.begin():` for automatic commit/rollback.
- One session per request (web) or per task (workers); never share sessions across threads or async tasks.
- `expire_on_commit=True` (default) reloads attributes after commit; accessing them after the session closes raises **DetachedInstanceError**: set `expire_on_commit=False` (common in web apps returning objects) or load what you need before closing.

## 4. Queries (2.0 style)

```python
session.get(User, 5)                                              # by primary key
session.scalars(select(User).where(User.name.is_(None))).all()
session.execute(select(User.id, User.email)).all()                # rows of tuples
session.scalar(select(func.count()).select_from(Post))
select(Post).join(Post.author).where(User.email == "a@b.c")      # join via relationship
```
Legacy `session.query(...)` still works but new code should use `select()`.

## 5. Loading strategies

- `selectinload` (second query with `IN`): best default for collections.
- `joinedload`: single query with JOIN; good for many-to-one; with collections it multiplies rows (use `.unique()` on results).
- `raiseload("*")` to fail fast on accidental lazy loads, especially in async code where lazy loading raises errors.
- Turn on SQL logging (`echo=True` or logging `sqlalchemy.engine`) to spot N+1 patterns.

## 6. Inserts, upserts, bulk

`session.add_all([...])`; bulk inserts with `session.execute(insert(User), [{"email": ...}, ...])`; Postgres upsert: `from sqlalchemy.dialects.postgresql import insert` then `.on_conflict_do_update(index_elements=["email"], set_={"name": stmt.excluded.name})`; bulk updates with `update(User).where(...).values(...)`.

## 7. FastAPI integration

```python
from collections.abc import Iterator
from fastapi import Depends
from sqlalchemy.orm import sessionmaker

SessionLocal = sessionmaker(engine, expire_on_commit=False)

def get_session() -> Iterator[Session]:
    with SessionLocal() as session:
        yield session

@app.get("/users/{user_id}")
def read_user(user_id: int, session: Session = Depends(get_session)):
    return session.get(User, user_id)
```
Flask: Flask-SQLAlchemy 3.x supports 2.0-style queries (`db.session.execute(db.select(User))`).

## 8. Async

install `sqlalchemy[asyncio]` (2.1 no longer pulls in greenlet), then `create_async_engine("postgresql+asyncpg://...")`, `async_sessionmaker`, `AsyncSession`; `await session.execute(...)`, `await session.scalars(...)`; lazy loading doesn't work implicitly: use eager loading (`selectinload`), `AsyncAttrs` with `await obj.awaitable_attrs.posts`, or `raiseload` to catch mistakes. Use `expire_on_commit=False`.

## 9. Alembic migrations

`alembic init migrations`; set `target_metadata = Base.metadata` in `env.py`; `alembic revision --autogenerate -m "add posts"`; **review every autogenerated migration** (it misses or guesses some changes: renames appear as drop+add, some type/server default changes, constraint names; enable `compare_type`); `alembic upgrade head` in deploys; use a naming convention for constraints in `MetaData(naming_convention=...)` so migrations are stable; expand/contract for zero-downtime changes.

## 10. Testing

Use a real database (Docker/Testcontainers); wrap each test in a transaction and roll back (bind a session to a connection with an outer transaction and `join_transaction_mode="create_savepoint"`); create schema once per test session; factories (factory_boy) for data.

## 11. Raw SQL and performance

`session.execute(text("SELECT ... WHERE id = :id"), {"id": 5})` (always bind parameters); pool settings (`pool_size`, `max_overflow`, `pool_recycle`, `pool_pre_ping`) matched to database connection limits and worker counts; indexes on foreign keys and filters; `yield_per` for streaming large results.

## 12. Common errors

- `DetachedInstanceError`: accessing unloaded attributes after the session closed (see section 3).
- `MissingGreenlet` / greenlet_spawn errors in async: implicit lazy load; eager load instead.
- `IntegrityError`: constraint violations; catch, roll back the session, return a clear error.
- `PendingRollbackError`: a previous flush failed; call `session.rollback()` before continuing.
- "QueuePool limit reached": leaked sessions (not closed) or pool too small; ensure sessions close (context managers).
- Mapper errors about relationships: mismatched `back_populates` names or missing foreign keys.

## Output

Models for their domain in 2.0 style, session setup for their framework (sync or async), query examples with proper loading strategies, upsert/bulk patterns, Alembic configuration and migration workflow, a testing fixture setup, pool tuning, and fixes for their errors.
