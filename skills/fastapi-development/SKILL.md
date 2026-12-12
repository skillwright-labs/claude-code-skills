---
name: fastapi-development
description: Build and debug Python APIs with FastAPI, covering path operations, Pydantic v2 models for validation and responses, dependency injection, async vs. sync endpoints, database access with SQLAlchemy 2.0 (sync or async) and migrations with Alembic, authentication (OAuth2/JWT, API keys), error handling, background tasks, settings management, testing with TestClient/httpx, project structure, and deployment with Uvicorn. Use when someone is writing a FastAPI service, has a validation or async problem, or wants to structure or test a FastAPI project.
---

# FastAPI Development

## 1. Context

Python, FastAPI and Pydantic versions (v2 assumed), database and ORM (SQLAlchemy 2.0, SQLModel), sync vs. async drivers, auth method, and deployment target. Follow the existing structure (routers per domain).

## 2. Endpoint basics

```python
from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

# assumes: Item (SQLAlchemy model) and SessionLocal (sessionmaker) defined elsewhere
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

router = APIRouter(prefix="/items", tags=["items"])

class ItemIn(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    price_cents: int = Field(ge=0)

class ItemOut(ItemIn):
    id: int
    model_config = {"from_attributes": True}

@router.post("", response_model=ItemOut, status_code=status.HTTP_201_CREATED)
def create_item(data: ItemIn, db: Annotated[Session, Depends(get_db)]):
    item = Item(**data.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

@router.get("/{item_id}", response_model=ItemOut)
def get_item(item_id: int, db: Annotated[Session, Depends(get_db)]):
    item = db.get(Item, item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return item
```
Separate input and output models (never return ORM objects with secrets directly; `response_model` filters fields), use `Annotated` dependencies, and status codes that match the action.

## 3. Async vs. sync

`async def` endpoints must only await non-blocking IO (async DB driver, httpx.AsyncClient). Calling blocking code (requests, sync DB sessions, heavy CPU) inside `async def` blocks the event loop for everyone. If the libraries are sync, write plain `def` endpoints (FastAPI runs them in a threadpool) or offload with `run_in_threadpool`. Don't mix sync sessions into async code paths.

## 4. Database

SQLAlchemy 2.0 style (`select()`, `Session.execute`, `Mapped[...]` typed models), one session per request via a dependency with `yield` that closes it, transactions explicit, Alembic for migrations (`alembic revision --autogenerate`, review, `alembic upgrade head`). Avoid N+1 queries with `selectinload`/`joinedload`.

## 5. Auth and security

OAuth2 password flow + JWT or session cookies, or API keys via a dependency; hash passwords with Argon2 via pwdlib (the FastAPI docs' current recommendation; avoid passlib, which is unmaintained), short-lived access tokens, verify token signature/expiry/audience, authorization checks per resource. CORS configured with explicit origins (not `*` with credentials). Rate limiting at the proxy or with a library. Secrets from environment via `pydantic-settings`.

## 6. Errors and responses

`HTTPException` for expected errors, custom exception handlers for domain errors, consistent error body; validation errors return 422 automatically (customize if the API contract requires). Document with the auto-generated OpenAPI (`/docs`); add examples and descriptions to models.

## 7. Background work

`BackgroundTasks` for small post-response jobs (emails, logging); a real queue (Celery, RQ, Arq, Dramatiq) for anything long, retried or critical. Lifespan events (`lifespan` context manager) for startup/shutdown resources like DB pools and HTTP clients.

## 8. Testing

`TestClient` (sync) or `httpx.AsyncClient` with `ASGITransport` for async tests; override dependencies (`app.dependency_overrides[get_db] = ...`) to use a test database; factories for data; test auth failures and validation errors, not only happy paths.

## 9. Deployment

`uvicorn app.main:app --host 0.0.0.0 --port 8000` behind a reverse proxy, or `fastapi run`; multiple workers via `fastapi run --workers N` or Gunicorn with the `uvicorn-worker` package; health endpoint; structured logging; run migrations as a release step.

## Output

Routers, schemas, dependencies and models in the project's structure, notes on sync vs. async choices, tests with dependency overrides, and run commands.
