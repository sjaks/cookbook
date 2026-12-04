# Päivän Energialaskuri specification

## Product purpose

Päivän Energialaskuri is a Finnish, client-side daily calorie planning application. It guides the user through the day's meals, accepts preset or custom meals, adds foods outside meals, and presents a final calorie summary.

## Application shell

- Display the brand `Päivän Energialaskuri` in the top bar.
- Show the step title in the top bar.
- Show consumed calories and the calculated eatable target as `consumed/target`.
- Show a progress indicator for setup, breakfast, lunch, dinner, snack, extras, and summary.
- Do not require authentication, backend services, or API calls.
- Use `localStorage` for persistence.

## Setup

The setup step is shown until `setupDone` is true.

- Consumption target:
  - Range: 1600–3000 kcal
  - Step: 50 kcal
  - Default: 2600 kcal
- Deficit target:
  - Range: 0–600 kcal
  - Step: 10 kcal
  - Default: 500 kcal
- Eatable target equals consumption target minus deficit target.
- Clamp the eatable target to zero or above.
- Persist the selected targets when setup is started.
- Starting setup advances to breakfast.

## Daily workflow

The workflow contains these steps:

1. Setup
2. Breakfast
3. Lunch
4. Dinner
5. Snack
6. Extra foods
7. Summary

Selecting or recording a meal advances one step. Selecting no extra foods or choosing `Ohita` also advances to summary.

## Preset meals

- Meals are loaded from `data/meals.js`.
- Breakfast and snack use `MEAL_OPTIONS.aamu_ilta`.
- Lunch and dinner use `MEAL_OPTIONS.lounas_illallinen`.
- Sort options by favorite status first, then by Finnish name.
- A preset selection stores name, kcal, type `valmis`, and an empty products array.
- Favorite meals display the `Yleinen valinta` badge.

## Manual meals

- Manual meals have a name and an energy value.
- Name defaults to `Tuntematon`.
- kcal range: 0–1500
- kcal step: 10
- kcal default: 500
- Automatic name behavior:
  - Up to 350 kcal: `Kevyt tuntematon`
  - 351–500 kcal: `Tuntematon`
  - Above 500 kcal: `Tuhti tuntematon`
- Automatic name replacement stops after the user edits the name.
- Empty names or invalid kcal values must show a validation alert and keep the form open.
- A manual selection stores type `manual`, name, kcal, and an empty products array.

## Extra foods

- Ingredients are loaded from `data/ingredients.js`.
- Each ingredient has id, Finnish name, kcal per unit, and unit.
- Ingredient rows support quantities starting at zero.
- Decrease actions must not produce negative quantities.
- Quantities are previewed against the top counter without persisting until summary calculation.
- Search matching is case-insensitive and accent-insensitive.
- An empty search shows all ingredients.
- `Laske summa` stores only ingredients with a quantity greater than zero.
- Custom extras store type `custom`, name `Muut`, total kcal, and product details.
- `Ohita` removes the extras selection.

## Summary

The summary contains all workflow meal entries and extra foods.

- Use `Aamiainen`, `Lounas`, `Päivällinen`, `Iltapala`, and `Muut` labels.
- A missing entry shows `Ei kirjattu`.
- Extra-food details show the ingredient name, quantity, and unit.
- `Lisää ruokia` returns to the extras step for editing.
- `Aloita alusta` resets all state.

## Persistence

Use these localStorage keys:

- `paivanKalorilaskuri_v1`: complete application state
- `paivanKalorilaskuri_calorieTarget`: selected consumption target
- `paivanKalorilaskuri_deficitTarget`: selected deficit target

Persisted state must include the state version, date, setup status, completion status, current step, targets, and selections.

The application should recover safely when storage contains invalid or unavailable data.

## Calculations

- Meal and extra entries contribute kcal to the total.
- The counter preview subtracts already persisted extras before adding the live extra quantities.
- Progress colors in review mode:
  - Red: difference below -400 kcal or kcal reaches/exceeds consumption
  - Orange: difference below -200 kcal or difference above 100 kcal
  - Green: otherwise

## Responsive behavior

- Preserve access to all controls at 320 px viewport width and above.
- Do not introduce horizontal page overflow.
- Use a two-column or wrapped layout for top controls on narrow screens.
- Keep the sticky top bar usable on mobile.
- Preserve readable text and touch-sized controls.

## Accessibility

- Use semantic labels for inputs and buttons.
- Keep the top counter live for assistive technology.
- Mark the active progress step with `aria-current="step"`.
- Provide text alternatives or accessible names for icon-only stepper buttons.
- Preserve keyboard operability for controls.

## Quality gates

Before completion, agents must:

1. Run the smallest relevant test or browser verification.
2. Perform core-flow browser testing after behavior changes.
3. Check desktop and mobile layout, including horizontal overflow.
4. Check browser console and uncaught page errors.
5. Update [TEST.md](TEST.md) after the latest test run.

