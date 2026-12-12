---
name: rust-programming
description: Write, fix and explain Rust code, covering ownership, borrowing and lifetimes, fixing borrow checker errors, error handling with Result, Option and the ? operator (thiserror/anyhow), traits and generics, iterators, async with Tokio, Cargo workspaces and features, testing, clippy and rustfmt, unsafe basics, and performance. Use when someone is learning Rust, stuck on a compiler or borrow-checker error, writing a Rust CLI, service or library, or porting code to Rust.
---

# Rust Programming

## 1. Context

Rust edition (`edition` in Cargo.toml; 2021 or 2024) and toolchain (`rustc --version`), crate type (binary, library, workspace), async runtime if any, target (native, WASM, embedded `no_std`), and the full compiler error text. The compiler's error explanation (`rustc --explain E0502`) is often the fastest guide.

## 2. Ownership in practice

- Each value has one owner; moving transfers ownership; borrowing is either **many `&T`** or **one `&mut T`** at a time.
- Common fixes for borrow errors:
  - Shorten borrows: finish using a reference before mutating (scope blocks, collect indices first).
  - Clone small data when it simplifies code (and isn't hot), or pass references instead of values.
  - Split borrows across struct fields; use `std::mem::take`/`replace` to move out of `&mut`.
  - Use indices or IDs instead of references for graph-like structures; `Rc<RefCell<T>>` (single-threaded) or `Arc<Mutex<T>>` (threads) when shared mutable ownership is genuinely needed.
- Lifetimes: most are elided; add explicit ones when returning references derived from inputs (`fn first<'a>(a: &'a str, b: &str) -> &'a str`). Owned types (`String`, `Vec<T>`) in structs avoid lifetime complexity for application code.

## 3. Error handling

```rust
use anyhow::{Context, Result};

fn read_config(path: &str) -> Result<Config> {
    let text = std::fs::read_to_string(path)
        .with_context(|| format!("reading config from {path}"))?;
    let cfg: Config = toml::from_str(&text).context("parsing config")?;
    Ok(cfg)
}
```
Crates for this example: anyhow, toml, serde (features = ["derive"]), with `#[derive(serde::Deserialize)]` on `Config`. Libraries: define error enums with `thiserror`; applications: `anyhow` for context-rich errors. Avoid `unwrap()`/`expect()` outside tests, prototypes, and true invariants (document why with `expect("...")`).

## 4. Idioms

Iterators over index loops (`iter().filter().map().collect()`), `match`/`if let`/`let else` for control flow, `Option` combinators (`map`, `and_then`, `unwrap_or_default`), `impl Trait` in argument/return position, derive common traits (`Debug, Clone, PartialEq, Default, serde::Serialize/Deserialize`), newtypes for domain values, `&str`/`&[T]` parameters for flexibility.

## 5. Async (Tokio)

`#[tokio::main] async fn main()`, `tokio::spawn` (tasks need `'static + Send` data: move owned values or `Arc`s in), `tokio::select!`, `tokio::sync::Mutex` only when holding a lock across `.await` (otherwise `std::sync::Mutex` is fine), don't block the runtime with CPU-heavy or blocking IO work (`spawn_blocking`). HTTP: `reqwest` client, `axum` server.

## 6. Tooling

`cargo new`, `cargo add <crate>`, `cargo build --release`, `cargo test`, `cargo clippy -- -D warnings`, `cargo fmt`, `cargo doc --open`, `cargo tree` for dependency issues, features to make optional dependencies, workspaces for multi-crate projects. Check crates' maintenance and licences; `cargo audit` (install with `cargo install cargo-audit`) for known vulnerabilities.

## 7. Tests

Unit tests in a `#[cfg(test)] mod tests` beside the code, integration tests in `tests/`, doc tests in `///` examples, `proptest`/`quickcheck` for property tests, `#[tokio::test]` for async.

## 8. unsafe and performance

Avoid `unsafe` unless necessary (FFI, proven hot paths); keep it small, document the invariants (`// SAFETY:`), and test with Miri where possible. Performance: measure with `criterion` benchmarks and profilers first; common wins are avoiding needless clones/allocations, `with_capacity`, borrowing instead of owning, and release builds (debug builds are much slower).

## Output

Compiling code (state the crates and versions to add), an explanation of the ownership/borrowing reasoning behind fixes, and tests. When fixing a compiler error, quote the error, explain the cause in plain words, and show the minimal change.
