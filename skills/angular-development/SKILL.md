---
name: angular-development
description: Build and debug modern Angular apps, covering standalone components, signals (signal, computed, effect, input, output, model), the new control flow (@if, @for, @switch, @defer), dependency injection with inject(), services and HttpClient, routing with lazy loading and guards, reactive and typed forms, RxJS interop with signals, change detection (OnPush, zoneless), SSR and hydration, testing, and migrating from NgModules or older Angular versions. Use when someone is writing Angular code, upgrading Angular, or fixing change detection, RxJS or form problems.
---

# Angular Development

## 1. Context

Angular version (`ng version`; recent releases default to standalone components and recommend signals; zoneless change detection became stable in v20.2 as `provideZonelessChangeDetection()`, and new projects are zoneless by default from v21), NgModule vs. standalone codebase, state approach (signals, NgRx/SignalStore, services with RxJS), SSR, and testing setup. Match the project's existing patterns; use `ng update` for upgrades one major version at a time with the official update guide.

## 2. Standalone component with signals

```typescript
import { Component, computed, inject, input, output, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';

export interface Item { id: number; name: string; }

@Component({
  selector: 'app-item-list',
  imports: [FormsModule],
  template: `
    <input [ngModel]="query()" (ngModelChange)="query.set($event)" placeholder="Search" aria-label="Search items" />
    <ul>
      @for (item of filtered(); track item.id) {
        <li><button type="button" (click)="selected.emit(item.id)">{{ item.name }}</button></li>
      } @empty {
        <li>No items match.</li>
      }
    </ul>
  `,
})
export class ItemListComponent {
  items = input.required<Item[]>();
  max = input(10);
  selected = output<number>();
  query = signal('');
  filtered = computed(() =>
    this.items().filter(i => i.name.toLowerCase().includes(this.query().toLowerCase())).slice(0, this.max()));
}
```
Signals: read by calling (`count()`), write with `set`/`update`; `computed` for derived state; `effect` only for side effects (logging, syncing to storage), not for setting other signals. `@for` requires `track`. Two-way binding: `value = model(0)` in the child and `[(value)]="rating"` in the parent; `linkedSignal` for derived state that can be reset or overridden.

## 3. Services, DI and HTTP

`@Injectable({ providedIn: 'root' })` services, `inject()` instead of constructor parameters in new code, `provideHttpClient(withInterceptors([...]))` in `app.config.ts`, functional interceptors for auth headers and error handling. Convert observables to signals with `toSignal()` (handles unsubscription) and back with `toObservable()`; `httpResource`/`resource` APIs for signal-based fetching in recent versions (check stability for the installed version).

## 4. RxJS hygiene

Prefer the `async` pipe or `toSignal` over manual `subscribe`; when subscribing, use `takeUntilDestroyed()`; choose flattening operators deliberately (`switchMap` for search/typeahead, `concatMap` for ordered writes, `exhaustMap` for submit buttons, `mergeMap` for parallel); handle errors with `catchError` so streams don't die silently.

## 5. Routing

Standalone routes with `loadComponent`/`loadChildren` for lazy loading, functional guards (`canActivate: [() => inject(AuthService).isLoggedIn() || inject(Router).createUrlTree(['/login'])]`), resolvers sparingly, `withComponentInputBinding()` to receive route params as inputs. Security note: guards are UX; the server must enforce authorization.

## 6. Forms

Reactive forms with typed `FormGroup`/`FormControl` (`nonNullable` where appropriate), built-in and custom validators, cross-field validators on the group, error messages tied to controls, `updateOn: 'blur'` where useful, and disabled submit while pending. (Signal Forms, `@angular/forms/signals`, shipped as experimental in v21: check status before using.)

## 7. Performance and change detection

`ChangeDetectionStrategy.OnPush` (default-friendly with signals), zoneless (`provideZonelessChangeDetection()`) where the app and libraries support it, `@defer` blocks to lazy-load heavy template sections, `track` in `@for`, `NgOptimizedImage` for images, bundle budgets in `angular.json`, and SSR with hydration (`provideClientHydration()`) plus event replay for public pages.

## 8. Testing

Vitest is the default runner for new CLI projects from v21 (Karma and the experimental Jest builder are deprecated; keep the existing runner in older projects), `TestBed` with standalone imports, `HttpTestingController` for HTTP, component harnesses for Angular Material, Playwright or Cypress for end-to-end.

## 9. Migrations

Schematics: `ng generate @angular/core:standalone`, `:control-flow`, `:signal-input-migration`, `:inject` (run, review, test). Upgrade dependencies (Angular Material, NgRx) in lockstep.

## Output

Components/services/routes in the project's style (standalone + signals for new code unless the project differs), notes on change detection and subscription handling, version requirements for newer APIs, and tests.
