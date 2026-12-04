# Agent code style

## Scope

This style guide applies to the browser application in `plan/` and repository documentation for that application.

## HTML

- Use Finnish user-facing text.
- Use semantic elements (`header`, `main`, `section`, `form`, `button`, `label`) where appropriate.
- Keep static shell markup in `index.html`; generate dynamic step markup in `app.js`.
- Use `aria-live`, `aria-label`, and `aria-current` for state that changes without navigation.
- Button elements must include `type="button"` unless they are form submit buttons.
- Do not add inline event handlers.

## JavaScript

- Keep the application dependency-free and browser-native.
- Use `const` by default and `let` only when reassignment is required.
- Use descriptive English-independent Finnish-neutral names consistently with the existing codebase.
- Use double quotes for JavaScript strings and semicolons at statement ends.
- Prefer small focused functions for rendering, calculation, persistence, and event binding.
- Preserve the existing state shape and localStorage keys unless the specification is updated.
- Guard browser storage access with `try/catch`.
- Check numeric input with `Number.isFinite`.
- Round kcal totals and selections when they leave the calculation logic.
- Escape or sanitize dynamic text if new user-generated content is inserted with `innerHTML`.
- Use `textContent` for plain text and `innerHTML` only for known markup.
- Remove or reset stale classes and state when views change.
- Avoid introducing build dependencies for small behavioral changes.

## CSS

- Use the existing CSS custom properties in `:root`.
- Keep layout and component styles grouped in `styles.css`.
- Prefer existing utility patterns such as border, shadow, and radius variables.
- Use `clamp()` for responsive type where appropriate.
- Use flex and grid layouts for controls and cards.
- Include keyboard-focus and active states for interactive controls.
- Keep media queries at the end of `styles.css`.
- Test at 320, 390, 768, and 1440 px widths at minimum.
- Do not hide controls merely to reduce clutter on mobile.

## Data

- Keep preset meals in `data/meals.js`.
- Keep extra ingredients in `data/ingredients.js`.
- Meal objects use `nimi` and `kcal`.
- Ingredient objects use `id`, `nimi`, `kcal`, `yksikko`, and optional `favorite`.
- Mark popular choices with `favorite: true`.
- Sort meals and ingredients through the existing favorite-then-Finnish-name behavior.
- Do not duplicate calculation constants across files.

## State

- Use `state.selections[mealId]` for meal or extras selections.
- Use `state.currentStep`, `state.completed`, and `state.setupDone` for workflow navigation.
- Persist state after a selection or workflow transition.
- Preserve totals and targets in the existing counter model.
- Reset only the application state that the reset action specifies.
- Add migration logic for persisted state shape changes instead of silently discarding selections.

## Testing

- Use browser automation or direct Playwright checks for UI behavior.
- Test preset selection, manual entry, extras, summary, persistence, reset, and responsive overflow.
- Keep test assertions measurable and independent from presentation timing.
- Record console and uncaught page errors.
- Update [TEST.md](TEST.md) after every latest test run.
- Report failed checks honestly, including the expected and actual values.

