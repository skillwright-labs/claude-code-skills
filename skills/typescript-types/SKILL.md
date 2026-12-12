---
name: typescript-types
description: Write and fix TypeScript with strong, readable types, covering tsconfig strict settings, fixing type errors, narrowing and type guards, unions and discriminated unions, generics and constraints, utility types (Partial, Pick, Omit, Record, ReturnType), mapped and conditional types, satisfies and as const, typing APIs and JSON with runtime validation (Zod, Valibot), typing React components, declaration files, and migrating JavaScript to TypeScript. Use when someone has a TypeScript error, wants better types, is configuring tsconfig, or is converting a JS project.
---

# TypeScript Types

## 1. Context

TypeScript version, `tsconfig.json` (especially `strict`, `noUncheckedIndexedAccess`, `module`/`moduleResolution`, `target`), framework (React, Node, Deno/Bun), and the exact error message with code (e.g. TS2322). Fix the cause, not the symptom: avoid `any`, `as` casts and `// @ts-ignore` unless justified; prefer `unknown` + narrowing and `@ts-expect-error` with a reason when unavoidable.

## 2. Strict config baseline

`"strict": true` (includes `strictNullChecks`, `noImplicitAny`), plus consider `noUncheckedIndexedAccess`, `exactOptionalPropertyTypes` (stricter, may need code changes), `noImplicitOverride`, `verbatimModuleSyntax` with modern bundlers. For Node ESM: `"module": "NodeNext"`, `"moduleResolution": "NodeNext"`; for bundlers: `"moduleResolution": "Bundler"`.

## 3. Narrowing

`typeof`, `instanceof`, `in`, equality checks, truthiness (careful with `0` and `""`), and custom type guards:
```ts
type Result = { ok: true; data: User } | { ok: false; error: string };

function handle(r: Result) {
  if (r.ok) return r.data.name;   // narrowed by the discriminant
  return `Failed: ${r.error}`;
}

function assertNever(x: never): never { throw new Error(`Unexpected: ${JSON.stringify(x)}`); }
```
Discriminated unions + exhaustive `switch` with `assertNever` make impossible states unrepresentable.

## 4. Generics and utility types

```ts
function groupBy<T, K extends PropertyKey>(items: T[], key: (item: T) => K): Partial<Record<K, T[]>> {
  const out: Partial<Record<K, T[]>> = {};
  for (const item of items) (out[key(item)] ??= []).push(item);
  return out;
}
```
`Partial` because a key may have no items (a plain `Record` would claim every key exists). Modern runtimes also have the built-in `Object.groupBy` (ES2024 lib, TS 5.4+). Constrain generics (`extends`), let inference work (avoid explicit type arguments when unnecessary), and reach for utilities: `Partial`, `Required`, `Pick`, `Omit`, `Record`, `Readonly`, `ReturnType`, `Parameters`, `Awaited`, `NonNullable`, `Extract`/`Exclude`. Mapped types (`{ [K in keyof T]: ... }`) and conditional types (`T extends U ? X : Y`, `infer`) for library-level typing; keep application types simple.

## 5. `satisfies` and `as const`

```ts
const routes = {
  home: "/",
  item: "/items/:id",
} as const satisfies Record<string, `/${string}`>;
```
`satisfies` checks a value against a type without widening it; `as const` keeps literal types for config objects and tuples.

## 6. Runtime data

Types disappear at runtime: validate external data (API responses, form input, env vars, JSON files) with a schema library (Zod, Valibot, ArkType) and infer the type from the schema (`type User = z.infer<typeof UserSchema>`). Don't `as`-cast `JSON.parse` results.

## 7. React

Type props with an interface/type, children as `React.ReactNode`, events (`React.ChangeEvent<HTMLInputElement>`), `useState<User | null>(null)`, generic components when needed, `ComponentProps<'button'>` to extend native props. Avoid `React.FC` if the codebase doesn't use it.

## 8. Migrating JS

Enable `allowJs` + `checkJs` gradually or rename files one at a time starting from leaf modules; turn on `strict` early in new files; add types for dependencies (`@types/*` or local `.d.ts` declarations); track remaining `any` with lint rules (`@typescript-eslint/no-explicit-any`).

## Output

Corrected code with an explanation of why the error happened, the type-level reasoning in plain words, and `tsc --noEmit` as the check to run.
