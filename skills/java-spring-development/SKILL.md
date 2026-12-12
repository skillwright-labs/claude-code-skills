---
name: java-spring-development
description: Write, debug and modernize Java and Spring Boot code. Covers modern Java (records, sealed types, pattern matching, virtual threads), Spring Boot REST APIs, validation, JPA/Hibernate pitfalls like N+1 and LazyInitializationException, testing with JUnit 5, Mockito and Testcontainers, Maven/Gradle builds, and reading stack traces. Use when the user works on a Java or Spring Boot project or hits a Java error.
---

# Java & Spring Boot Development

## First, check the project

- Java version (`java -version`, `<java.version>` in pom.xml or `toolchain` in build.gradle) and Spring Boot version. Spring Boot 3.x and 4.x need Java 17+ and use `jakarta.*`, not `javax.*`. Boot 4 (Nov 2025; Jakarta EE 11, Jackson 3) removes `@MockBean` and moves test slices into separate starters (e.g. `spring-boot-starter-webmvc-test`). For upgrades, go to the latest 3.5.x first, fix deprecation warnings, then follow the official Boot 4 migration guide.
- Build tool: use the wrapper (`./mvnw`, `./gradlew`) so versions match the project.
- Follow the existing package structure and style; don't introduce Lombok or new libraries unless the project already uses them.

## Modern Java (use when the version allows)

- `record` for immutable data carriers/DTOs (16+).
- `var` for local variables when the type is obvious.
- Switch expressions and pattern matching (`if (o instanceof Customer c)`, `switch` patterns in 21+).
- `sealed` interfaces for closed hierarchies (17+).
- Text blocks `"""` for SQL/JSON.
- Virtual threads (21+) for blocking I/O-heavy servers: `spring.threads.virtual.enabled=true` in Boot 3.2+.
- `Optional` as a return type for "may be absent", never as a field or parameter.

## Spring Boot REST

```java
@RestController
@RequestMapping("/api/orders")
class OrderController {
    private final OrderService service;
    OrderController(OrderService service) { this.service = service; }   // constructor injection

    @GetMapping("/{id}")
    OrderDto get(@PathVariable long id) { return service.find(id); }

    @PostMapping
    @ResponseStatus(HttpStatus.CREATED)
    OrderDto create(@Valid @RequestBody CreateOrderRequest req) { return service.create(req); }
}
```
- Constructor injection, not field `@Autowired`.
- Validate input with `jakarta.validation` annotations + `@Valid`.
- Return DTOs, not JPA entities (avoids lazy-loading surprises and leaking internals).
- Central error handling with `@RestControllerAdvice` returning `ProblemDetail` (RFC 9457).
- Config in `application.yml` with profiles; secrets from environment variables or a secrets manager, never committed.

## JPA / Hibernate pitfalls

- **N+1 queries**: enable SQL logging in dev (`spring.jpa.show-sql` or `logging.level.org.hibernate.SQL=debug`), then fix with `JOIN FETCH`, `@EntityGraph`, or a DTO projection.
- **LazyInitializationException**: the session closed before a lazy field was read. Fetch what you need in the query or map to a DTO inside the `@Transactional` service method. Don't "fix" it with `open-in-view` or `FetchType.EAGER` everywhere; consider setting `spring.jpa.open-in-view=false`.
- `@Transactional` on public service methods; it doesn't apply to self-invocation within the same class.
- Use migrations (Flyway or Liquibase), not `ddl-auto=update`, outside of throwaway prototypes.

## Reading stack traces

Read the **last "Caused by:"** first: it's the root cause. Then find the first frame in the project's own packages. Common ones: `NullPointerException` (helpful NPE messages, on by default from Java 15, name the null expression; local variable names need compiling with `-g`), `BeanCreationException`/`UnsatisfiedDependencyException` (missing bean, circular dependency, or a bad config value), `ClassNotFoundException`/`NoSuchMethodError` (dependency version conflict: run `./mvnw dependency:tree` or `./gradlew dependencies`).

## Testing

- JUnit 5 + AssertJ for assertions; Mockito for unit-level mocks.
- Slice tests: `@WebMvcTest` for controllers (with `@MockitoBean`, Boot 3.4+; `@MockBean` was deprecated in 3.4 and removed in 4.0), `@DataJpaTest` for repositories.
- Testcontainers for real databases instead of H2 when SQL dialect matters.
- `@SpringBootTest` sparingly: it's slow.

## Done means

`./mvnw verify` (or `./gradlew build`) passes, no new compiler warnings, tests added for the change, and no secrets or credentials in code or config files.
