---
name: elixir-phoenix
description: Write and debug Elixir and Phoenix applications, covering Elixir fundamentals (pattern matching, immutability, pipes, with, tagged tuples), OTP (processes, GenServer, Supervisor trees, Task, Registry), Mix projects, Ecto schemas, changesets, queries and migrations, Phoenix contexts, controllers and routes, Phoenix LiveView (assigns, events, streams, PubSub), authentication with phx.gen.auth, testing with ExUnit, background jobs with Oban, releases and deployment, and observability. Use when someone is learning Elixir, building a Phoenix or LiveView app, or debugging processes, Ecto or LiveView behaviour.
---

# Elixir and Phoenix

## 1. Context

Elixir/Erlang OTP versions (`elixir --version`), Phoenix and LiveView versions (generators and conventions changed in Phoenix 1.7/1.8 and LiveView 1.0), database, deployment target, and the full error (Elixir errors and stack traces are usually precise; read the first line and the `** (FunctionClauseError)`-style reason).

## 2. Elixir idioms

```elixir
defmodule Shop.Pricing do
  @spec total_cents([map()], String.t() | nil) :: {:ok, non_neg_integer()} | {:error, atom()}
  def total_cents(items, coupon \\ nil)

  def total_cents([], _coupon), do: {:error, :empty_cart}

  def total_cents(items, coupon) do
    with {:ok, subtotal} <- subtotal(items),
         {:ok, discount} <- discount(subtotal, coupon) do
      {:ok, max(subtotal - discount, 0)}
    end
  end

  defp subtotal(items) do
    items
    |> Enum.map(fn %{price_cents: p, qty: q} -> p * q end)
    |> Enum.sum()
    |> then(&{:ok, &1})
  end

  defp discount(_subtotal, nil), do: {:ok, 0}
  defp discount(subtotal, "TENOFF"), do: {:ok, div(subtotal, 10)}
  defp discount(_subtotal, _other), do: {:error, :invalid_coupon}
end
```
Pattern matching in function heads, `{:ok, value}`/`{:error, reason}` tuples, `with` for happy-path chains, pipes for data transformation, immutable data (rebind, don't mutate), `case`/`cond` for branching, typespecs + Dialyzer (or the type system arriving in recent Elixir versions) for checks.

## 3. OTP

Processes are cheap and isolated; let them crash and be restarted by supervisors ("let it crash" for unexpected errors, explicit handling for expected ones). GenServer for stateful processes (`handle_call` for synchronous requests, `handle_cast`/`handle_info` for async messages); keep work out of GenServer callbacks if it would become a bottleneck (one process = one mailbox processed sequentially). `Task.async_stream` for concurrent work with limits, `Registry`/`DynamicSupervisor` for dynamic processes, ETS for fast shared reads.

## 4. Ecto

Schemas with changesets for validation (`cast`, `validate_required`, `validate_length`, `unique_constraint` backed by a unique index), `Repo` operations returning tagged tuples, `Ecto.Multi` or `Repo.transaction` for multi-step writes, queries with `from` or pipe syntax, `preload` to avoid N+1, migrations with indexes and constraints (`mix ecto.gen.migration`, `mix ecto.migrate`).

## 5. Phoenix

Contexts (`Accounts`, `Catalog`) as the boundary for business logic; controllers and LiveViews call contexts, not Repo directly. Generators (`mix phx.gen.live`, `phx.gen.context`, `phx.gen.json`, `phx.gen.auth`; in 1.8 it generates magic-link login plus `Scope` structs, so use `@current_scope` and pass the scope into context functions) as starting points. Verified routes (`~p"/products/#{product}"`), function components with `attr`/`slot`, Tailwind v4 + daisyUI and esbuild by default; 1.8 LiveViews wrap content in `<Layouts.app flash={@flash} current_scope={@current_scope}>`.

## 6. LiveView

State in `socket.assigns` (`assign/3`), events via `phx-click`/`phx-submit`/`phx-change` handled in `handle_event/3`, forms with `to_form` and changesets (validate on change), **streams** (`stream/3`) for large or growing collections to avoid keeping everything in memory, PubSub for real-time updates across users (`Phoenix.PubSub.subscribe` in `mount` when `connected?(socket)`), `push_navigate`/`push_patch` for navigation, JS commands for client-side interactions without round trips. `mount` runs twice (static render, then connected): avoid duplicate side effects.

## 7. Jobs, testing, deployment

Oban for durable background jobs (Postgres-backed, retries, scheduling). ExUnit with `async: true` where safe, `Ecto.Adapters.SQL.Sandbox` for DB tests, `Phoenix.LiveViewTest` for LiveViews, Mox for behaviour-based mocks. Releases with `mix release` (runtime config in `config/runtime.exs`), Docker or platforms like Fly.io/Gigalixir/Render, clustering with libcluster/DNS for distributed PubSub, telemetry and LiveDashboard for metrics.

## Output

Idiomatic Elixir with pattern matching and tagged tuples, Phoenix code organized by contexts, LiveView modules with assigns/events/streams, Ecto changesets and migrations, ExUnit tests, and the mix commands to run.
