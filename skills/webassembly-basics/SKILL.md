---
name: webassembly-basics
description: Build and use WebAssembly (Wasm) in browsers, servers and edge platforms, covering when Wasm helps (CPU-heavy code, porting existing C/C++/Rust libraries, sandboxed plugins) and when it doesn't, compiling Rust with wasm-pack and wasm-bindgen, C/C++ with Emscripten, Go and TinyGo, AssemblyScript, loading modules in JavaScript (instantiateStreaming), passing data across the JS boundary (linear memory, strings, typed arrays) and minimizing crossings, bundler integration (Vite, webpack), threads and SIMD, debugging and profiling, binary size optimization (wasm-opt), WASI and the component model for server-side Wasm, runtimes (Wasmtime, Wasmer, WasmEdge, Node), edge platforms (Cloudflare Workers, Fastly Compute, Fermyon Spin), Wasm plugins (Extism), and security considerations. Use when someone wants to run Rust or C++ in the browser, speed up a hot JavaScript path, use Wasm on the server or edge, or debug a Wasm build.
---

# WebAssembly Basics

## 1. Context

Goal (performance, reuse an existing native library, sandboxed plugins, portable server workloads), source language, target (browser, Node, edge, standalone runtime), and the hot path or library involved.

**When Wasm helps**: CPU-bound computation (image/video/audio processing, compression, cryptography, physics, parsing, simulation), porting mature C/C++/Rust libraries (SQLite, ffmpeg, image codecs), running untrusted plugins safely, consistent behavior across platforms.
**When it doesn't**: DOM-heavy UI work (Wasm must call JS for DOM access), small functions called extremely often across the JS boundary (crossing overhead), I/O-bound code. Profile first: optimized JavaScript is often fast enough.

## 2. Rust → browser (most common path)

```bash
cargo install wasm-pack
cargo new --lib imgtools && cd imgtools
```
`Cargo.toml`:
```toml
[lib]
crate-type = ["cdylib", "rlib"]

[dependencies]
wasm-bindgen = "0.2"
```
`src/lib.rs`:
```rust
use wasm_bindgen::prelude::*;

#[wasm_bindgen]
pub fn grayscale(pixels: &mut [u8]) {
    for px in pixels.chunks_exact_mut(4) {
        let y = (0.299 * px[0] as f32 + 0.587 * px[1] as f32 + 0.114 * px[2] as f32) as u8;
        px[0] = y; px[1] = y; px[2] = y;
    }
}
```
```bash
wasm-pack build --target web --release
```
```js
import init, { grayscale } from "./pkg/imgtools.js";
await init();
const img = ctx.getImageData(0, 0, w, h);
grayscale(img.data);              // Uint8ClampedArray → &mut [u8]: copied in and back out
ctx.putImageData(img, 0, 0);
```
From TypeScript, the generated types expect `Uint8Array`; use `wasm_bindgen::Clamped<&mut [u8]>` for canvas data to match `Uint8ClampedArray`. (The old rustwasm GitHub org was archived in 2025; wasm-bindgen and wasm-pack continue under new maintainers.) Use `web-sys`/`js-sys` for browser APIs, `serde-wasm-bindgen` for structured data, and `console_error_panic_hook` for readable panics.

## 3. C/C++ with Emscripten

`emcc lib.c -O3 -sEXPORTED_FUNCTIONS=_process,_malloc,_free -sEXPORTED_RUNTIME_METHODS=ccall,cwrap -sMODULARIZE -o lib.js`; Emscripten provides libc, a virtual filesystem and many POSIX shims, useful for porting large codebases (`-sALLOW_MEMORY_GROWTH` if memory needs vary).

## 4. Other languages

Go (`GOOS=js GOARCH=wasm` for browsers, `GOOS=wasip1 GOARCH=wasm` for WASI; binaries are large), **TinyGo** (much smaller), AssemblyScript (TypeScript-like), Zig, C#/.NET (Blazor), Kotlin/Wasm, Python via Pyodide (CPython compiled to Wasm).

## 5. Loading and the JS boundary

- Load with `WebAssembly.instantiateStreaming(fetch("m.wasm"), imports)` (serve with `Content-Type: application/wasm`); bundlers (Vite with `vite-plugin-wasm` or `?init` imports, webpack 5 async WebAssembly) handle this.
- Wasm sees one linear memory (an `ArrayBuffer`); JS strings and objects must be encoded/copied into it. Minimize crossings: pass big buffers once, do lots of work inside Wasm, return results once. Use typed array views over Wasm memory to avoid extra copies (re-create views after memory growth).
- Run heavy Wasm in a **Web Worker** to keep the UI responsive.

## 6. Performance features

SIMD (`-C target-feature=+simd128` in Rust; supported in all major browsers), threads via SharedArrayBuffer (requires cross-origin isolation headers COOP/COEP) and `wasm-bindgen-rayon`, release builds with LTO, and profiling with browser DevTools (Wasm frames appear in the Performance panel; DWARF debug info with the C/C++ DevTools extension).

## 7. Size optimization

Release profile with `opt-level = "z"` or `"s"`, `lto = true`, `codegen-units = 1`, `panic = "abort"` (where acceptable); run `wasm-opt -Oz` (Binaryen; wasm-pack runs it by default); avoid heavy dependencies (formatting machinery, regex) in size-sensitive builds; check with `twiggy`; serve compressed (Brotli).

## 8. Server-side: WASI and the component model

**WASI** gives Wasm modules system interfaces (files, clocks, sockets in WASI 0.2/Preview 2) with capability-based security (a module only gets the directories and permissions you grant). The **component model** (WIT interfaces) enables language-agnostic components that compose. Runtimes: **Wasmtime** (Bytecode Alliance), Wasmer, WasmEdge, Node's WASI support (preview1 only; use jco to run components in JavaScript). Rust: `cargo build --target wasm32-wasip2` (or `cargo component`).

## 9. Edge and plugins

Cloudflare Workers (Rust via `workers-rs`, or Wasm modules imported in JS Workers), Fastly Compute, Fermyon Spin/SpinKube, and plugin systems via **Extism** or embedding Wasmtime: run user-supplied code with memory/time limits (fuel/epoch interruption) and only the host functions you expose.

## 10. Security notes

Wasm is memory-safe with respect to the host (sandboxed), but code inside can still have bugs (C buffer overflows corrupt Wasm memory and can affect logic); validate inputs crossing the boundary; limit resources for untrusted modules; keep runtimes updated.

## 11. Debugging common problems

- `TypeError: Failed to execute 'compile'... Incorrect response MIME type`: serve `.wasm` as `application/wasm` (or use `instantiate` on an ArrayBuffer).
- `unreachable` trap: a Rust panic or C abort; add `console_error_panic_hook` or debug builds for stack traces.
- Memory errors after growth: stale `Uint8Array` views; recreate after calls that may grow memory.
- SharedArrayBuffer undefined: missing COOP/COEP headers.
- Slower than JS: too many boundary crossings, debug build, or JS was already JIT-optimized; profile.

## Output

A recommendation on whether Wasm fits, a toolchain and project setup for their language and target, working build and loading code, boundary/data-passing design, worker integration, size and performance optimizations, server/edge deployment notes, and fixes for their errors.
