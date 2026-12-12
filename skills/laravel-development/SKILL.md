---
name: laravel-development
description: Build and debug Laravel PHP applications, covering routing and controllers, Eloquent models, relationships and eager loading, migrations and seeders, validation with Form Requests, authentication starter kits and authorization (policies, gates), Blade and Livewire or Inertia front ends, queues and jobs, events, the scheduler, API resources and Sanctum, testing with Pest or PHPUnit, configuration and security, and deployment. Use when someone is writing Laravel code, has an Eloquent or migration problem, a slow page with N+1 queries, or is building an API with Laravel.
---

# Laravel Development

## 1. Context

Laravel and PHP versions (`composer.json`, `php artisan --version`), front-end stack (Blade, Livewire, Inertia with Vue/React), auth setup (Laravel 12+ React/Vue/Livewire starter kits; Breeze/Jetstream on older apps; Sanctum, Fortify), database, queue driver, and testing framework (Pest or PHPUnit). Follow the project's conventions and directory structure.

## 2. Routes, controllers, validation

```php
// routes/web.php
Route::middleware('auth')->group(function () {
    Route::resource('projects', ProjectController::class);
});

// app/Http/Requests/StoreProjectRequest.php
public function authorize(): bool
{
    return true; // make:request generates false (403); use a policy check if needed
}

public function rules(): array
{
    return [
        'name' => ['required', 'string', 'max:120'],
        'due_date' => ['nullable', 'date', 'after:today'],
    ];
}

// app/Http/Controllers/ProjectController.php
public function store(StoreProjectRequest $request)
{
    $project = $request->user()->projects()->create($request->validated());
    return redirect()->route('projects.show', $project)->with('status', 'Project created.');
}
```
Use Form Requests for validation and `$request->validated()` (never `$request->all()` into `create`), resource controllers, named routes, route model binding.

## 3. Eloquent

- Define `$fillable` (or guarded) carefully to prevent mass assignment; casts for dates, enums, JSON and encrypted fields.
- Relationships (`hasMany`, `belongsTo`, `belongsToMany`) and **eager loading** (`with('author', 'comments')`) to avoid N+1 queries; enable `Model::preventLazyLoading(! app()->isProduction())` to catch them in development.
- Query scopes for reusable filters; `chunk`/`lazy` for large datasets; transactions with `DB::transaction()`.
- Migrations: one change per migration, foreign keys with `constrained()->cascadeOnDelete()` where appropriate, never edit migrations already run in production; seeders and factories for test data.

## 4. Authorization

Policies per model (`php artisan make:policy ProjectPolicy --model=Project`), `Gate::authorize('update', $project)` (Laravel 11+ base controllers lack the `AuthorizesRequests` trait; add it to use `$this->authorize`), `@can` in Blade; always scope queries to the current user/tenant. Never trust IDs from the request without an authorization check.

## 5. Front end

Blade components and layouts; Livewire for reactive server-driven UI; Inertia for Vue/React SPAs with Laravel routing. Escape output (`{{ }}`); avoid `{!! !!}` with user content. Vite for assets.

## 6. Queues, events, scheduler

Jobs for slow work (emails, imports, API calls) with retries, backoff and `failed()` handling; run workers with a process manager (or Horizon for Redis). Events/listeners for decoupling. Scheduler in `routes/console.php` (recent versions) with a single cron entry running `schedule:run` every minute.

## 7. APIs

API Resources for consistent JSON, Sanctum for SPA cookies or token auth, rate limiting via `RateLimiter`, versioned route groups, pagination.

## 8. Testing

Pest or PHPUnit feature tests (`$this->actingAs($user)->post(...)->assertRedirect()`), `RefreshDatabase`, factories, `Queue::fake()`/`Mail::fake()`/`Http::fake()`, testing authorization (other users get 403/404).

## 9. Configuration, security, deployment

`.env` never committed; `config:cache`, `route:cache`, `view:cache` in production; `APP_DEBUG=false`; HTTPS and secure cookies; keep Laravel and packages updated (`composer audit`); migrations with `--force` in deploy scripts; storage link and permissions; queue workers restarted on deploy (`queue:restart`). Hosting options include Laravel Forge/Cloud, Docker, or a standard PHP-FPM + Nginx server.

## Output

Code in the project's conventions (routes, controller, Form Request, model, migration, policy), artisan commands to run, and feature tests.
