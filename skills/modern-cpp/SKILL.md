---
name: modern-cpp
description: Write, review and debug modern C++ (C++17/20/23), covering RAII and smart pointers, value semantics and move semantics, the rule of zero/five, const-correctness, the standard library containers and algorithms, ranges, std::optional/variant/expected, string_view and span lifetimes, templates and concepts, error handling strategies, concurrency (threads, mutexes, atomics, jthread), CMake builds and package managers (vcpkg, Conan), sanitizers and static analysis, undefined behaviour pitfalls, and performance profiling. Use when someone is writing or fixing C++ code, has a crash, memory error or compiler error, or wants to modernize legacy C++.
---

# Modern C++

## 1. Context

Standard version (`-std=c++20` etc.), compiler and version (GCC, Clang, MSVC), build system (CMake, Meson, Bazel), platform, libraries, and the full compiler error or crash output (with a sanitizer report if possible). Template errors are long: find the first error and the "required from here" lines.

## 2. Resource management

- **RAII**: every resource (memory, file, lock, socket) owned by an object whose destructor releases it.
- `std::unique_ptr` for sole ownership (`std::make_unique`), `std::shared_ptr` only for genuinely shared ownership (`std::make_shared`), raw pointers/references for non-owning access. Avoid `new`/`delete` in application code.
- **Rule of zero**: let members manage resources so the compiler-generated copy/move/destructor are correct; if you must write one of destructor/copy/move operations, consider all five.
- Pass by value for cheap types and sink parameters, `const&` for large read-only inputs, `std::string_view`/`std::span` for read-only views (never return or store a view to a temporary).

## 3. Example

```cpp
#include <algorithm>
#include <cstdio>
#include <expected>      // C++23; use a library such as tl::expected on older standards
#include <fstream>
#include <ranges>
#include <string>
#include <vector>

struct Order { std::string id; double total; };

std::expected<std::vector<Order>, std::string> load_orders(const std::string& path) {
    std::ifstream in(path);
    if (!in) return std::unexpected("cannot open " + path);
    std::vector<Order> orders;
    std::string id; double total{};
    while (in >> id >> total) orders.push_back({id, total});
    return orders;
}

int main() {
    auto result = load_orders("orders.txt");
    if (!result) { std::fprintf(stderr, "%s\n", result.error().c_str()); return 1; }
    auto& orders = *result;
    std::ranges::sort(orders, std::ranges::greater{}, &Order::total);
    for (const auto& o : orders | std::views::take(3)) std::printf("%s %.2f\n", o.id.c_str(), o.total);
}
```
(Or use `std::println` from `<print>`: GCC 14+, Clang 18+ with libc++, MSVC 17.7+.)

## 4. Error handling

Pick a consistent strategy per codebase: exceptions for exceptional failures (with RAII ensuring cleanup), `std::expected`/`std::optional` or error codes where exceptions are disabled or failures are routine. Never ignore return values of functions that report errors (`[[nodiscard]]`).

## 5. Undefined behaviour to watch

Out-of-bounds access, use-after-free and dangling references (especially views, iterators invalidated by `push_back`, lambdas capturing locals by reference that outlive them), signed integer overflow, uninitialized variables, data races, strict aliasing violations, and modifying a container while iterating. Detect with **AddressSanitizer/UndefinedBehaviorSanitizer** (`-fsanitize=address,undefined -g`), ThreadSanitizer for races, Valgrind, and compiler warnings (`-Wall -Wextra -Wpedantic`, `/W4`).

## 6. Templates and concepts

Constrain templates with concepts (`template <std::integral T>` or `requires` clauses) for clearer errors; prefer `auto` and CTAD where it improves readability; `constexpr`/`consteval` for compile-time computation.

## 7. Concurrency

`std::jthread` (C++20, auto-joins, stop tokens), `std::mutex` with `std::scoped_lock`, `std::atomic` for simple shared counters/flags, condition variables with predicates, thread pools or task libraries for many tasks; avoid sharing mutable state where possible.

## 8. Builds and tooling

Modern CMake: targets with `target_link_libraries`, `target_compile_features(app PRIVATE cxx_std_20)`, no global flags; dependencies via vcpkg or Conan (or `FetchContent`); clang-format, clang-tidy, and CI with sanitizers. Profile before optimizing (perf, VTune, Instruments, Visual Studio profiler); typical wins are algorithmic, avoiding copies and allocations (`reserve`, move), and cache-friendly data layout.

## Output

Compiling code for the stated standard with includes, an explanation of ownership and lifetime choices, the build command or CMake snippet, sanitizer commands for debugging, and notes where features need a newer standard or compiler.
