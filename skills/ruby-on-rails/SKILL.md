---
name: ruby-on-rails
description: Build and debug Ruby on Rails applications, covering Rails conventions and generators, Active Record models, associations, validations and callbacks, migrations, query optimization and N+1 detection, controllers with strong parameters, routing, views with Hotwire (Turbo and Stimulus), authentication (the built-in generator) and authorization, background jobs with Active Job and Solid Queue, caching, Action Mailer, testing with Minitest or RSpec, security, credentials, and deployment with Kamal or a PaaS. Use when someone is writing Rails code, upgrading Rails, or fixing slow queries, migrations or Turbo issues.
---

# Ruby on Rails

## 1. Context

Rails and Ruby versions (`bin/rails -v`; Rails 8 adds the authentication generator, Solid Queue/Cache/Cable defaults and Kamal 2 deploys; Rails 7 introduced Hotwire defaults), database, front-end approach (Hotwire, importmap, jsbundling, React/Inertia), test framework, and the full error with backtrace. Follow Rails conventions; they're the framework's leverage.

## 2. Models

```ruby
class Order < ApplicationRecord
  belongs_to :customer
  has_many :line_items, dependent: :destroy
  has_many :products, through: :line_items

  enum :status, { pending: "pending", paid: "paid", refunded: "refunded" }, default: :pending

  validates :total_cents, numericality: { greater_than_or_equal_to: 0 }

  scope :recent, -> { where(created_at: 30.days.ago..) }
end
```
Validations in models and constraints in the database (`null: false`, foreign keys, unique indexes) for integrity; money as integer cents or decimals; callbacks sparingly (prefer explicit service objects or methods for side effects like emails, and `after_commit` when side effects must follow a successful transaction).

## 3. Migrations

`bin/rails g migration AddStatusToOrders status:string:index`, review, `bin/rails db:migrate`; reversible `change` methods; add foreign keys and indexes; on Postgres 11+ a constant default doesn't rewrite the table (volatile defaults do), backfill in batches (`in_batches`), add indexes concurrently on Postgres (`algorithm: :concurrently` with `disable_ddl_transaction!`); the `strong_migrations` gem catches risky operations. Never edit migrations already run in production.

## 4. Queries and N+1

`includes`/`preload`/`eager_load` for associations used in loops; detect N+1 with the `bullet` gem or Rails' `strict_loading`; `pluck`/`select` for only needed columns; `exists?` instead of loading; `find_each` for large batches; counter caches for counts; database-level aggregation (`group`, `sum`, `count`). Read `to_sql` and `explain` for slow queries.

## 5. Controllers and routes

RESTful `resources` routes; thin controllers; **strong parameters** (`params.expect(order: [:customer_id, :notes])` in Rails 8, or `require(...).permit(...)`); scope records to the current user (`current_user.orders.find(params[:id])` with Devise; the Rails 8 generator provides `Current.user` instead, so `Current.user.orders.find(...)`) for authorization, or use Pundit/Action Policy; respond with proper status codes (`status: :unprocessable_content`, i.e. 422, on failed form submissions so Turbo renders errors; older Rack: `:unprocessable_entity`).

## 6. Hotwire

Turbo Drive for fast navigation, Turbo Frames to update parts of a page, Turbo Streams for multiple targeted updates (also over WebSockets via `broadcasts`), Stimulus controllers for small JS behaviours. Common issues: forms not showing errors (return 422), frames not matching IDs, JS initialized on `DOMContentLoaded` instead of Stimulus `connect()`.

## 7. Auth, jobs, mail, caching

Rails 8 `bin/rails generate authentication` for session-based auth (gives `Current.user`, `allow_unauthenticated_access`, password reset; no sign-up, add that yourself) (or Devise in existing apps); `has_secure_password`; rate limiting with `rate_limit` in controllers (7.2+). Active Job with Solid Queue (or Sidekiq) for slow work, idempotent jobs, retries with `retry_on`; Action Mailer with `deliver_later`; fragment and low-level caching (`Rails.cache.fetch`) with cache keys from records.

## 8. Testing

Minitest (default) or RSpec; model tests for validations/scopes, request/integration tests for controllers, system tests with Capybara for key flows, fixtures or FactoryBot, and tests for authorization (another user's record returns 404).

## 9. Security and deployment

`bin/rails credentials:edit` (never commit `master.key`), Brakeman and `bundler-audit` in CI, CSRF protection on, avoid `html_safe`/`raw` on user input, parameterized queries (never string-interpolate SQL). Deploy with Kamal (Docker to your own servers) or a PaaS; run migrations as part of deploy; `RAILS_ENV=production`, assets precompiled, logs and error tracking.

## Output

Code in Rails conventions (models, migrations, controllers, routes, views/Turbo, jobs) with the generator commands, query optimizations explained, tests, and version notes for newer APIs.
