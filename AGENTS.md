# Agent instructions

## Repository

This repository is primarily a static cookbook project. The daily calorie application is under `plan/`.

Read these documents before changing the application:

- [Specification](plan/SPECIFICATION.md)
- [Code style](plan/CODE_STYLE.md)
- [Latest test report](plan/TEST.md)

## Required workflow

1. Inspect the relevant existing files before editing.
2. Keep changes scoped to the requested behavior.
3. Follow the specification and code style.
4. Validate with the smallest relevant browser or test command.
5. Update `plan/TEST.md` after the latest test run.

## Files

- `plan/index.html`: application shell
- `plan/app.js`: state, rendering, navigation, calculations, and event handlers
- `plan/styles.css`: visual design and responsive layout
- `plan/data/meals.js`: preset meal catalog
- `plan/data/ingredients.js`: extra-food catalog
- `plan/SPECIFICATION.md`: functional and behavioral requirements
- `plan/CODE_STYLE.md`: implementation conventions
- `plan/TEST.md`: latest browser test run

## Change guidance

- Preserve the Finnish user interface and existing localStorage keys.
- Preserve state migration and reset behavior.
- Reuse existing render and update helpers.
- Keep the application free of framework and build dependencies unless the task explicitly requires a change.
- Do not modify recipe content or unrelated cookbook pages as part of plan changes.
- Report any pre-existing issue separately instead of folding an unrelated fix into the requested change.

## Validation

At minimum, verify:

- Setup sliders and target calculations
- Preset and manual meal flows
- Extra-food search and steppers
- Summary and persistence
- Reset behavior
- Browser console errors
- Horizontal overflow at 320, 390, 768, and 1440 px

The latest known result is documented in [plan/TEST.md](plan/TEST.md). When a test run produces a newer result, replace or update that report and state the test date and environment.
