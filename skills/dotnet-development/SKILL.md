---
name: dotnet-development
description: Build, debug and modernize C# and .NET applications, including ASP.NET Core minimal APIs and controllers, Entity Framework Core, dependency injection, async/await pitfalls, configuration and secrets, testing with xUnit, and upgrading from .NET Framework. Use when the user works on a C#, .NET, ASP.NET Core or EF Core project or hits a .NET build or runtime error.
---

# .NET Development

## First, check the project

- Target framework in the `.csproj` (e.g. `<TargetFramework>net10.0</TargetFramework>`) and the installed SDKs (`dotnet --list-sdks`); a `global.json` may pin the SDK. Prefer the current LTS release for new projects and check Microsoft's support policy before recommending a version.
- `<Nullable>enable</Nullable>` and `<ImplicitUsings>`: respect them; don't silence nullable warnings with `!` without a reason.
- Follow the solution's existing structure (layers, naming, test projects). Use `dotnet build`, `dotnet test`, `dotnet run` from the solution folder.

## ASP.NET Core

```csharp
// using Microsoft.EntityFrameworkCore;  (package: Npgsql.EntityFrameworkCore.PostgreSQL)
// AppDb, IOrderService and OrderService are placeholders for the project's own types.
var builder = WebApplication.CreateBuilder(args);
builder.Services.AddDbContext<AppDb>(o => o.UseNpgsql(builder.Configuration.GetConnectionString("Db")));
builder.Services.AddScoped<IOrderService, OrderService>();
builder.Services.AddProblemDetails();

var app = builder.Build();
app.UseExceptionHandler();

app.MapGet("/orders/{id:int}", async (int id, IOrderService svc) =>
    await svc.FindAsync(id) is { } order ? Results.Ok(order) : Results.NotFound());

app.Run();
```
- Minimal APIs for small services; controllers when the project already uses them. Don't mix styles without reason.
- DI lifetimes: `Singleton` (stateless, thread-safe), `Scoped` (per request, e.g. DbContext), `Transient`. Never inject a scoped service into a singleton ("captive dependency").
- Return DTOs, validate input (DataAnnotations or FluentValidation if already used), and use ProblemDetails for errors.
- Configuration: `appsettings.json` + environment-specific files + environment variables. Secrets in **User Secrets** (`dotnet user-secrets`) during development and a vault/environment variables in production, never in `appsettings.json` in git.

## Async/await pitfalls

- Never `.Result` or `.Wait()` on tasks in request code (thread-pool starvation, deadlocks in older sync contexts). Go async all the way.
- Avoid `async void` except event handlers.
- Pass `CancellationToken` through to EF Core and HttpClient calls.
- Use `IHttpClientFactory` (or a typed client) instead of `new HttpClient()` per request.

## Entity Framework Core

- Migrations: `dotnet ef migrations add Name`, review the generated code, then `dotnet ef database update` (needs the `dotnet-ef` tool). Never edit applied migrations; add new ones.
- N+1 queries: `Include`/`ThenInclude` or project with `Select` into DTOs. Log SQL in development to check.
- Use `AsNoTracking()` for read-only queries.
- A `DbContext` is not thread-safe: don't share one across parallel tasks.
- Raw SQL: `FromSql($"... {param}")` (EF Core 7+; `FromSqlInterpolated` in EF Core 6 and earlier), which is interpolated and parameterized. Never concatenate user input into SQL strings.

## Common errors

- **CS8618 / nullable warnings**: initialize, mark `required`, or make the type nullable deliberately.
- **"A second operation was started on this context"**: concurrent use of one DbContext; await each call or use separate scopes.
- **"Unable to resolve service for type X"**: missing DI registration or a lifetime mismatch.
- **NU1605 / package downgrade, assembly version conflicts**: align package versions (consider Central Package Management, `Directory.Packages.props`).
- **Works locally, 500 in production**: check `ASPNETCORE_ENVIRONMENT`, connection strings, and logs. Enable the developer exception page only in Development.

## Testing

xUnit (or the project's framework), FluentAssertions only if already used, NSubstitute or Moq for mocks. `WebApplicationFactory<Program>` for integration tests of the API; Testcontainers for a real database when the provider's behavior matters (EF's in-memory provider isn't a relational database).

## Upgrading from .NET Framework

Inventory dependencies first (which NuGet packages have modern versions), use Microsoft's current modernization tooling (GitHub Copilot app modernization for .NET, the successor to the deprecated .NET Upgrade Assistant) and the official migration guides, migrate class libraries before the app, replace `System.Web`-dependent code, and keep the app running at each step. Explain to the user that WebForms needs a rewrite (e.g. Razor Pages or Blazor) and WCF services need porting to CoreWCF or moving to gRPC/REST, not just a retarget.

## Done means

`dotnet build` with no new warnings, `dotnet test` passing, and no secrets in committed config.
