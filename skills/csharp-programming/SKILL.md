---
name: csharp-programming
description: Write, review and debug modern C# code (C# 12 and later on .NET 8 and later), covering language features (records, pattern matching, nullable reference types, primary constructors, collection expressions, required members, file-scoped namespaces), LINQ, async/await correctness, exceptions, generics and interfaces, dependency injection, unit testing with xUnit/NUnit and mocking, performance (Span<T>, allocations, BenchmarkDotNet), analyzers and code style, and common mistakes such as async void, blocking on tasks, multiple enumeration and disposal bugs. Use when someone is writing or reviewing C# code, learning C#, debugging a C# error, or modernizing older C# code. For ASP.NET Core web apps, pair with web-specific .NET guidance.
---

# C# Programming

## 1. Context

.NET and C# versions (prefer .NET 10 LTS; .NET 8 and 9 support ended Nov 2026; check whether a newer release is out) (`dotnet --version`, `<TargetFramework>` and `<LangVersion>`), project type (console, library, web, desktop, Unity: Unity uses its own C# version and runtime constraints), nullable setting, and the full exception with stack trace or compiler error code (CS0xxx).

## 2. Modern C#

```csharp
namespace Shop;

public enum OrderStatus { Pending, Paid, Refunded }

public sealed record OrderLine(string Sku, int Quantity, decimal UnitPrice)
{
    public decimal Total => Quantity * UnitPrice;
}

public sealed record Order(Guid Id, IReadOnlyList<OrderLine> Lines, OrderStatus Status)
{
    public decimal Total => Lines.Sum(l => l.Total);

    public string Label => Status switch
    {
        OrderStatus.Pending => "Awaiting payment",
        OrderStatus.Paid => "Paid",
        OrderStatus.Refunded => "Refunded",
        _ => throw new ArgumentOutOfRangeException(nameof(Status), Status, null),
    };
}

public interface IOrderRepository
{
    Task<Order?> FindAsync(Guid id, CancellationToken ct = default);
}

public sealed class OrderService(IOrderRepository repository)
{
    public async Task<decimal> GetTotalAsync(Guid id, CancellationToken ct = default)
    {
        var order = await repository.FindAsync(id, ct)
            ?? throw new KeyNotFoundException($"Order {id} not found");
        return order.Total;
    }
}
```
Records for immutable data, `switch` expressions and pattern matching (`is { Status: OrderStatus.Paid }`), primary constructors for DI-heavy classes (parameters are captured, not readonly fields: assign to a field if mutation must be prevented), collection expressions (`int[] xs = [1, 2, 3];`), `required` members (the usual fix for CS8618 on DTOs, or initialise in the constructor), file-scoped namespaces, `decimal` for money. Record equality compares collection properties by reference: override `Equals` or use a value-equality collection if contents matter.

## 3. Nullable reference types

Enable `<Nullable>enable</Nullable>`; treat warnings as design feedback; use `?` for nullable references, guard with `ArgumentNullException.ThrowIfNull`, avoid `!` (null-forgiving) except where you can prove non-null.

## 4. Async correctness

`async Task` (never `async void` except event handlers), await all the way (no `.Result`/`.Wait()` which can deadlock or starve threads), pass `CancellationToken` through, `ConfigureAwait(false)` in libraries, `Task.WhenAll` for concurrency, `IAsyncEnumerable<T>` with `await foreach` for streams, `ValueTask` only when measured to help, and don't fire-and-forget without handling exceptions.

## 5. LINQ and collections

Know deferred execution (queries run when enumerated; materialize with `ToList()` once to avoid multiple enumeration), avoid N+1 queries in EF Core (`Include`, projections with `Select`), prefer `Any()` over `Count() > 0`, `IReadOnlyList<T>`/`IReadOnlyCollection<T>` in APIs, and `Dictionary<TKey,TValue>.TryGetValue`.

## 6. Exceptions and resources

Throw specific exceptions, catch only what you can handle, don't swallow exceptions, use `throw;` to rethrow (preserves stack trace), `using`/`using var` and `await using` for `IDisposable`/`IAsyncDisposable`, `HttpClient` via `IHttpClientFactory` or a long-lived instance (not per request).

## 7. Testing

xUnit or NUnit with descriptive test names (Arrange/Act/Assert), mocking with NSubstitute or Moq for interfaces, built-in assertions, Shouldly or AwesomeAssertions (FluentAssertions v8+ needs a paid licence for commercial use; v7 is Apache-2.0), test async methods with `async Task` tests, integration tests with `WebApplicationFactory` or Testcontainers.

## 8. Performance

Measure first (BenchmarkDotNet, dotnet-counters, dotnet-trace), reduce allocations in hot paths (`Span<T>`, `stackalloc`, `ArrayPool<T>`, `StringBuilder`), avoid boxing, use `struct` carefully, sealed classes, and source-generated serializers/regex (`[GeneratedRegex]`, System.Text.Json source generation).

## 9. Quality

`dotnet format`, built-in analyzers (`<AnalysisLevel>latest</AnalysisLevel>`, `<TreatWarningsAsErrors>` in CI), `.editorconfig` conventions (PascalCase for public members, `_camelCase` for private fields, `Async` suffix), and central package management for multi-project solutions.

## Output

Idiomatic, nullable-safe C# with async correctness, tests, explanations of compiler errors and exceptions with fixes, and modernization suggestions tied to the project's C#/.NET version.
