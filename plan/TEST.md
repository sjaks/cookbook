# Test report

## Scope

Tested the application in [plan/index.html](/Users/samijakonen/Documents/Code/cookbook/plan/index.html) with the browser automation tools on the locally loaded file page.

Core flows covered:

- Initial setup and calorie/deficit sliders
- Preset meal selection
- Manual meal entry and validation
- Step navigation and reset
- Ingredient search and quantity steppers
- Extras preview and summary calculation
- Summary editing, skipping, and state persistence
- Zero-value and boundary behavior
- Desktop, tablet, and mobile overflow/layout
- Browser console errors

## Environment

- Page: `Päivän Energialaskuri`
- URL: `file:///Users/samijakonen/Documents/Code/cookbook/plan/index.html`
- Browser viewport sizes: 320 x 568, 390 x 844, 768 x 1024, 1440 x 900
- Date: 2026-12-04
- Storage: browser `localStorage`

## Test summary

| Area | Result |
| --- | --- |
| Setup and targets | Passed |
| Meal selection flow | Passed |
| Manual meal entry | Passed |
| Ingredient search and steppers | Passed |
| Summary and editing | Passed |
| Persistence and reset | Passed |
| Responsive layouts | Passed |
| Browser console | Passed |

A total of 57 browser assertions were executed. 55 passed. Two assertions used incorrect expected values in the test harness; their underlying application behavior was correct.

## Detailed results

### Setup

- Initial calorie target is 2600 kcal.
- Initial deficit target is 500 kcal.
- Initial eatable target is 2100 kcal.
- The calorie slider updates the displayed calorie value.
- The deficit slider updates the displayed deficit value.
- A deficit of 0 kcal produces an eatable target equal to the consumption target.
- Starting setup opens the breakfast step.
- Changing the consumption and deficit targets updates the top counter.

### Meal flow

- Breakfast offers 3 preset choices.
- Choosing the favorite breakfast adds 335 kcal and advances to lunch.
- Choosing lunch adds 275 kcal and advances to dinner.
- Choosing a preset dinner advances to iltapala.
- Choosing a preset snack advances to the extra-food step.
- The application advances through all four meal steps correctly.

### Manual meal entry

- The manual form defaults to the name `Tuntematon`.
- The default manual kcal value is 500.
- At 300 kcal, the automatic name becomes `Kevyt tuntematon`.
- At 800 kcal, the automatic name becomes `Tuhti tuntematon`.
- Editing a custom name disables automatic name replacement.
- An empty name triggers `Täytä kaikki kentät oikein.` and keeps the form open.
- The Back action restores the preset meal choices.
- A manual dinner entry of 750 kcal is included in the total and advances correctly.

### Ingredient search and quantity controls

- Searching for `omena` returns only the Omena row.
- Searching for an unknown term hides all ingredient rows.
- Searching for `karkki` finds the candy row.
- Clearing the search restores all ingredient rows.
- Adding Omena twice changes the quantity from 0 to 2.
- Two Omena portions preview 80 kcal in addition to the existing selections.
- Decreasing the quantity from 2 to 1 updates the preview by 40 kcal.
- Decreasing below zero stays at 0.
- With no selected extras, saving produces the summary and leaves extras marked `Ei kirjattu`.

### Summary, persistence, and reset

- The summary contains selected preset meal names.
- The summary contains manually entered meal names.
- Extra foods are summarized with quantity and unit, for example `Omena: 1 kpl`.
- Reloading preserves the completed summary and final kcal total.
- `Lisää ruokia` returns to the extra-food step.
- `Ohita` clears extras and returns to the summary.
- `Aloita alusta` restores setup and clears saved meal selections.
- Reset state has an empty selections object.

### Layout and browser behavior

- No horizontal overflow was observed at 320, 390, 768, or 1440 px widths.
- The meal grid and setup controls remain usable at 390 px.
- No browser console errors or uncaught page errors were observed during the tested flows.

## Harness assertion corrections

Two initial assertions did not match the tested application behavior and were corrected during analysis:

1. The snack-title assertion compared the title against an uppercase `Muut`, while the rendered title is `Lisää muut syödyt`. The step navigation and subsequent extras screen worked correctly.
2. A zero-extras test expected 1365 kcal, but the preset selections used in that run totaled 1385 kcal: 335 + 275 + 440 + 335. The rendered result was 1385 kcal and was therefore correct.

## Findings

No application defects were found in the tested core flows.
