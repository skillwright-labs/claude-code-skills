---
name: vue-nuxt-development
description: Build and debug Vue 3 and Nuxt apps, covering the Composition API with script setup, reactivity (ref, reactive, computed, watch) and its pitfalls, props and emits with TypeScript, composables, Pinia state, Vue Router, Nuxt pages, layouts, data fetching (useFetch, useAsyncData), server routes, SSR and hydration issues, forms, testing with Vitest and Vue Test Utils, and performance. Use when someone is writing Vue or Nuxt code, migrating from Vue 2/Options API, or fixing reactivity and hydration bugs.
---

# Vue and Nuxt Development

## 1. Context

Vue version (3.x), Nuxt version if any (Nuxt 3 vs 4 matters), Options vs. Composition API in the codebase, TypeScript, state library (Pinia), UI library, and build tool (Vite). Follow the project's existing API style.

## 2. Components (script setup)

```vue
<script setup lang="ts">
import { computed, ref } from 'vue'

const props = defineProps<{ items: { id: number; name: string }[]; max?: number }>()
const emit = defineEmits<{ select: [id: number] }>()
const query = ref('')
const filtered = computed(() =>
  props.items.filter(i => i.name.toLowerCase().includes(query.value.toLowerCase())).slice(0, props.max ?? 10))
</script>

<template>
  <input v-model="query" placeholder="Search" aria-label="Search items" />
  <ul>
    <li v-for="item in filtered" :key="item.id">
      <button type="button" @click="emit('select', item.id)">{{ item.name }}</button>
    </li>
  </ul>
</template>
```
`defineModel()` (Vue 3.4+) simplifies two-way binding for custom inputs. Use stable `:key`s; never mutate props (emit an event or use `defineModel`).

## 3. Reactivity pitfalls

- `ref` values need `.value` in script, not in templates.
- Destructuring a `reactive` object or props loses reactivity: use `toRefs`, or in Vue 3.5+ reactive props destructure works in `<script setup>`; otherwise access `props.x`.
- Prefer `computed` for derived values over `watch` that sets state; `watch` for side effects (fetching, storage), `watchEffect` when dependencies are implicit; clean up with `onWatcherCleanup()` (3.5+, call before any `await`) or the callback's `onCleanup` argument.
- Replacing a whole `reactive` object breaks references; use `ref` for values you replace.

## 4. Composables and state

Composables (`useX`) for reusable stateful logic (return refs). Pinia stores for shared app state; `storeToRefs(store)` when destructuring. Keep server data in a fetching layer (Nuxt `useFetch`, TanStack Query for Vue) rather than duplicating it in stores.

## 5. Nuxt specifics

- File-based routing in `pages/`, `layouts/`, auto-imported `components/` and `composables/` (Nuxt 4: these live under `app/`; `server/` stays at the root; `useFetch` data defaults to `undefined`, not `null`), server API routes in `server/api/` (`defineEventHandler`), runtime config via `useRuntimeConfig()` (secrets only in the server-side part, never `public`).
- Data: `useFetch('/api/items')` or `useAsyncData('key', () => $fetch(...))` for SSR-safe fetching (deduplicated and transferred to the client); plain `$fetch` in event handlers. Handle `pending`/`status` and `error`.
- Rendering modes per route with `routeRules` (prerender, SWR/ISR-style caching, SPA).
- **Hydration mismatches**: browser-only APIs (`window`, `localStorage`) during SSR, dates/random values differing between server and client, invalid HTML nesting. Use `onMounted`, `<ClientOnly>`, or `import.meta.client` checks.

## 6. Forms and accessibility

`v-model` with native inputs and labels, validation (VeeValidate + Zod, or FormKit), disabled/pending states, error messages tied to fields with `aria-describedby`, keyboard-accessible custom components.

## 7. Testing and performance

Vitest + Vue Test Utils (`mount`, find by text/role, `await nextTick()` after state changes); `@nuxt/test-utils` for Nuxt; Playwright for end-to-end. Performance: `v-memo`/`shallowRef` for large data, lazy-load routes and heavy components (`defineAsyncComponent`, Nuxt `Lazy` prefix), virtualize long lists, check bundle size.

## 8. Migrating from Vue 2

Vue 2 is end-of-life. Use the migration build where helpful, replace filters and `$listeners`, update `v-model` usage on components, move from Vuex to Pinia, and update libraries to Vue 3-compatible versions.

## Output

Components and composables in the project's style with TypeScript, notes on reactivity choices, SSR considerations for Nuxt, and a test.
