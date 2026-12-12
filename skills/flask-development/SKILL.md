---
name: flask-development
description: Build, structure, secure and deploy Flask web apps and APIs, covering project layout with the application factory and blueprints, configuration per environment, routing and request handling, Jinja templates, forms and CSRF protection (Flask-WTF), databases with SQLAlchemy 2.x (Flask-SQLAlchemy) and migrations (Flask-Migrate/Alembic), authentication (Flask-Login, sessions, password hashing), JSON APIs and validation, error handlers, testing with pytest and the test client, async views caveats, security settings and secret management, running in production with Gunicorn behind a reverse proxy, and common errors (application context, circular imports). Use when someone is building or fixing a Flask app, structuring a growing Flask codebase, adding auth or a database, or deploying Flask to production.
---

# Flask Development

## 1. Context

Flask and Python versions (`flask --version`), app purpose (server-rendered site, JSON API, both), database, auth needs, deployment target, existing structure, and the full traceback for errors.

## 2. Structure: application factory + blueprints

```
myapp/
  pyproject.toml
  src/myapp/
    __init__.py        # create_app()
    config.py
    extensions.py      # db, migrate, login_manager instances
    models.py
    auth/__init__.py   # auth blueprint
    main/__init__.py   # main blueprint
    templates/
  tests/
```
```python
# src/myapp/extensions.py
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager

db = SQLAlchemy()
migrate = Migrate()
login_manager = LoginManager()
```
```python
# src/myapp/__init__.py
from flask import Flask, jsonify
from .extensions import db, migrate, login_manager

def create_app(config_object="myapp.config.Config"):
    app = Flask(__name__)
    app.config.from_object(config_object)
    app.config.from_prefixed_env()          # e.g. FLASK_SECRET_KEY from the environment

    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)

    from .main import bp as main_bp
    from .auth import bp as auth_bp
    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp, url_prefix="/auth")

    @app.errorhandler(404)
    def not_found(error):
        return jsonify(error="not found"), 404

    return app
```
```python
# src/myapp/main/__init__.py
from flask import Blueprint

bp = Blueprint("main", __name__)

@bp.get("/health")
def health():
    return {"status": "ok"}
```
Extensions are created unbound and initialized in the factory; blueprints are imported inside it to avoid circular imports. The JSON 404 handler suits APIs; for server-rendered sites, render a template instead.

## 3. Configuration and secrets

`SECRET_KEY` from the environment (long random value; never committed), separate config classes for development/testing/production, debug mode off in production (the interactive debugger allows code execution).

## 4. Database (Flask-SQLAlchemy 3.x, SQLAlchemy 2.x style)

```python
from sqlalchemy.orm import Mapped, mapped_column
from .extensions import db

class User(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(db.String(255), unique=True, index=True)
    password_hash: Mapped[str] = mapped_column(db.String(255))

user = db.session.execute(db.select(User).filter_by(email=email)).scalar_one_or_none()
user = db.get_or_404(User, user_id)
```
Migrations: `flask db init` once, then `flask db migrate -m "msg"`, **review the generated script**, then `flask db upgrade`. Avoid N+1 queries with `selectinload`.

## 5. Auth and security

Hash passwords with `werkzeug.security.generate_password_hash`/`check_password_hash` (or argon2); Flask-Login for sessions (`login_required`, `current_user`) with a user loader:
```python
@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))
```
 CSRF protection for forms (Flask-WTF `CSRFProtect`); production cookie settings (`SESSION_COOKIE_SECURE=True`, `SESSION_COOKIE_HTTPONLY=True`, `SESSION_COOKIE_SAMESITE="Lax"`); Jinja autoescaping (never mark user input `|safe`); ORM or parameterized queries; rate-limit login (Flask-Limiter); security headers via Flask-Talisman or the reverse proxy. For APIs used by other clients, token auth instead of cookie sessions, and narrowly configured CORS.

## 6. APIs

Return dicts/lists (auto-JSON), validate input (marshmallow, pydantic or explicit checks) with clear 400 errors, a consistent error format, pagination for lists. For larger APIs, flask-smorest or APIFlask generate OpenAPI docs; consider FastAPI if async and typed validation are central.

## 7. Testing

```python
import pytest
from myapp import create_app
from myapp.extensions import db

@pytest.fixture
def app():
    app = create_app("myapp.config.TestConfig")   # e.g. in-memory SQLite, WTF_CSRF_ENABLED = False
    with app.app_context():
        db.create_all()
        yield app
        db.drop_all()

@pytest.fixture
def client(app):
    return app.test_client()

def test_health(client):
    assert client.get("/health").status_code == 200
```

## 8. Async and background work

Flask supports `async def` views (install `flask[async]`), but each request still occupies a worker; for websockets or heavy concurrent I/O consider Quart (Flask-like ASGI) or FastAPI. Use Celery, RQ or another task queue for background jobs, not threads started in requests.

## 9. Deployment

Never use the development server in production. Run Gunicorn (`gunicorn -w 4 -b 0.0.0.0:8000 "myapp:create_app()"`) behind Nginx or a platform load balancer; add Werkzeug's `ProxyFix` middleware when behind a proxy so scheme and client IPs are correct (`app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1)`, matching the number of proxies); serve static files via the proxy or a CDN; configure via environment variables; add a health route; log to stdout; containerize with a slim Python image.

## 10. Common errors

- `RuntimeError: Working outside of application context`: wrap scripts in `with app.app_context():` or use Flask CLI commands.
- Circular imports: extensions in their own module, blueprints imported inside the factory.
- `The CSRF token is missing`: include `{{ form.csrf_token }}` or send the `X-CSRFToken` header.
- `OperationalError: no such table`: run migrations.
- `TemplateNotFound`: check template folders relative to the app or blueprint.

## Output

Project structure and factory code, blueprints, models and the migration workflow, auth and security configuration, API patterns, pytest fixtures, production deployment commands, and fixes for tracebacks.
