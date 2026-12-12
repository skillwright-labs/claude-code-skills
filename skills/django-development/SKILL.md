---
name: django-development
description: Build and debug Django web apps and APIs, covering project structure and apps, models and migrations, the ORM and query optimization (select_related, prefetch_related, N+1 queries), views and URL routing, forms and validation, templates, authentication and permissions, the admin, Django REST Framework serializers and viewsets, settings and secrets per environment, testing, security settings for production, and deployment. Use when someone is writing Django code, has a migration or ORM problem, a slow Django page, or is building an API with DRF.
---

# Django Development

## 1. Context

Django and Python versions (Django 6.0 requires Python 3.12+; 5.2 is the current LTS), DRF or Django Ninja if any, database (PostgreSQL recommended for production), settings structure, how the app is run and deployed. Follow existing app boundaries and code style.

## 2. Models and migrations

```python
class Order(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending"
        PAID = "paid"

    customer = models.ForeignKey("customers.Customer", on_delete=models.PROTECT, related_name="orders")
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING, db_index=True)
    total = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        constraints = [models.CheckConstraint(condition=models.Q(total__gte=0), name="order_total_non_negative")]
```
(`condition=` is required from Django 6.0; 5.1–5.2 also accept the deprecated `check=`; before 5.1 only `check=`.) Use `DecimalField` for money, explicit `on_delete`, `related_name`s, constraints in the database. Migrations: `makemigrations`, review the generated file, `migrate`; data migrations with `RunPython` (use `apps.get_model`, not direct imports); for large tables plan zero-downtime changes (add nullable column → backfill → add constraint). Don't edit migrations that have been applied elsewhere.

## 3. ORM performance

- N+1 queries: `select_related` for foreign keys/one-to-one, `prefetch_related` for many-to-many/reverse relations. Find them with django-debug-toolbar or `assertNumQueries` in tests.
- Only fetch what you need (`only`, `values`), aggregate in the database (`annotate`, `aggregate`, `F`, `Q`, `Subquery`), use `exists()` and `count()` instead of loading rows, `bulk_create`/`bulk_update` for many rows, `iterator()` for large scans, indexes for filtered/ordered fields.
- Transactions: `transaction.atomic()`; `select_for_update()` for row locks; `on_commit` for side effects like sending emails.

## 4. Views, forms, templates

Class-based generic views or function views (match the project), `get_object_or_404`, `LoginRequiredMixin`/`@login_required`, permission checks on every object access (filter querysets by the current user/tenant), ModelForms with `clean_*` validation, CSRF token in forms, template auto-escaping (avoid `|safe` on user content).

## 5. Django REST Framework

ModelSerializers with explicit `fields`, validation in `validate_*`, viewsets/routers or generic views, permission classes (`IsAuthenticated`, object-level permissions), pagination, filtering (django-filter), throttling, and `select_related` in `get_queryset`. Return consistent error formats; version the API if public.

## 6. Settings and security

Settings per environment from environment variables (django-environ or plain `os.environ`), never commit `SECRET_KEY`; production: `DEBUG=False`, `ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS`, `SECURE_SSL_REDIRECT`, `SESSION_COOKIE_SECURE`, `CSRF_COOKIE_SECURE`, HSTS, and `python manage.py check --deploy`. Keep Django patched (security releases), use the ORM or parameterized queries (never format SQL strings), validate uploads.

## 7. Testing

`TestCase` (transaction per test), `Client`/`APIClient`, factories (factory_boy), pytest-django if the project uses pytest, `assertNumQueries` for performance-critical views, test permissions (another user's object returns 404/403).

## 8. Deployment

Gunicorn/uvicorn (ASGI for async), static files with WhiteNoise or a CDN (`collectstatic`), media files in object storage, migrations run as a release step, background jobs with Celery/RQ, or the Django 6.0+ `django.tasks` API (it ships no worker: needs a third-party backend such as django-tasks' database backend), logging and error tracking (Sentry).

## Output

Models, migrations notes, views/serializers and URLs in the project's style, query optimizations explained, tests, and any settings changes, with Django version requirements noted.
