---
name: golang-development
description: Write, review and debug Go code, covering project layout and modules, idiomatic error handling and wrapping, interfaces, goroutines, channels and sync, context cancellation and timeouts, HTTP servers and clients with net/http, JSON, database access, testing with table tests and the race detector, generics, profiling with pprof, and building small static binaries. Use when someone is writing Go services or CLIs, learning Go, fixing a Go bug or data race, or reviewing Go code.
---

# Go Development

## 1. Context

Go version (`go.mod` `go` directive; recent versions add features like range-over-func and enhanced `net/http` routing), module path, project type (CLI, HTTP service, library), dependencies, and how it's built and deployed. Match the codebase's existing style; `gofmt` is non-negotiable.

## 2. Layout and modules

Start simple: `main.go` + packages as needed; `cmd/<app>/main.go` for multiple binaries, `internal/` for non-exported packages. `go mod init`, `go get pkg@version`, `go mod tidy`. Prefer the standard library before adding dependencies.

## 3. Errors

```go
cfg, err := loadConfig(path)
if err != nil {
    return fmt.Errorf("load config %q: %w", path, err)
}
```
Return errors, don't panic (panic for programmer bugs only); wrap with `%w` to add context; check with `errors.Is` (sentinel errors) and `errors.As` (typed errors); handle each error once (log *or* return, not both).

## 4. Interfaces and types

Small interfaces defined where they're used ("accept interfaces, return structs"), `io.Reader`/`io.Writer` composition, struct embedding sparingly, zero values that are useful, generics for type-safe containers and helpers (not to replace simple interfaces).

## 5. Concurrency

- Goroutines are cheap but must have a clear exit: use `context.Context` for cancellation and deadlines, pass `ctx` as the first parameter.
- Channels for ownership transfer and pipelines; `sync.Mutex` for shared state; `sync.WaitGroup` or `errgroup.Group` (golang.org/x/sync) to wait for goroutines and collect errors; bounded worker pools to limit concurrency.
- Don't leak goroutines (blocked sends with no receiver); close channels from the sender side only.
- Run tests with `-race` to detect data races.

## 6. HTTP

```go
mux := http.NewServeMux()
mux.HandleFunc("GET /items/{id}", func(w http.ResponseWriter, r *http.Request) {
    id := r.PathValue("id")
    w.Header().Set("Content-Type", "application/json")
    json.NewEncoder(w).Encode(map[string]string{"id": id})
})
srv := &http.Server{Addr: ":8080", Handler: mux, ReadHeaderTimeout: 5 * time.Second}
if err := srv.ListenAndServe(); err != nil && !errors.Is(err, http.ErrServerClosed) {
    log.Fatal(err)
}
```
Imports: encoding/json, errors, log, net/http, time. Method and path-parameter patterns need Go 1.22+. Set server timeouts; use `http.Client` with a `Timeout` (the default client has none); always close response bodies; graceful shutdown with `srv.Shutdown(ctx)` on signals. Databases: `database/sql` with a driver or `pgx`; use context-aware queries and parameter placeholders, never string-built SQL.

## 7. Testing

Table-driven tests with `t.Run`, `t.Helper()`, `httptest` for handlers, `testing/fstest` and fakes behind interfaces, `go test ./... -race -cover`, benchmarks with `testing.B`, fuzzing with `go test -fuzz=FuzzName` (one package at a time). `go vet` and `staticcheck`/`golangci-lint` in CI.

## 8. Performance and builds

Profile before optimizing (`net/http/pprof`, `go test -cpuprofile`, `go tool pprof`); reduce allocations (preallocate slices, reuse buffers with care); `GOOS/GOARCH` cross-compilation; `CGO_ENABLED=0` for static binaries in scratch/distroless images; `-ldflags "-s -w"` to shrink binaries; embed version info via `-ldflags "-X main.version=..."`.

## Output

gofmt-formatted code with error handling, tests, the commands to run (`go test -race ./...`), and notes on Go version requirements for any newer features used.
