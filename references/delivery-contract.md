# Delivery Contract

## Contents

1. Applicability method
2. Core system documents
3. Engineering outputs
4. Visual proof and demos
5. Variants and adapters
6. Specialized outputs
7. Handoff inventory

## 1. Applicability Method

Create a material inventory before implementation. Mark every line item:

- `required`: necessary for the requested system to be usable.
- `optional`: useful enhancement with an explicit reason and priority.
- `not applicable`: irrelevant to this product or stack, with a short explanation.
- `external handoff`: requires legal, research, font procurement, native tooling, print proofing, or another qualified owner.

Completeness means resolving every applicable item, not producing every possible file.

## 2. Core System Documents

| Deliverable | Default | Required content |
| --- | --- | --- |
| `DESIGN.md` | Required | Thesis, principles, voice, foundations, semantics, typography, layout, components, motion, accessibility, imagery, implementation rules |
| `COLOR-SCIENCE.md` | Conditional | Source evidence, perceptual method, harmony rationale, contrast results, gamut/fallback decisions |
| Inventory/manifest | Required | Selected material list, applicability status, source of truth, version, validation summary |
| Component contract | Required for UI | Anatomy, variants, sizes, states, behavior, content, accessibility, responsive rules |
| Migration notes | Required for redesign | Old-to-new mapping, compatibility, deprecations, legacy cleanup |

Keep claims evidence-scoped. A design rationale is not user research. A contrast calculation is not a full accessibility audit.

## 3. Engineering Outputs

### Canonical tokens

Deliver a DTCG-compatible JSON source or the project's established equivalent. Include, as applicable:

- color primitives and semantic aliases;
- light, dark, high-contrast, brand, or product modes;
- font family, size, weight, line height, and tracking;
- spacing, size, breakpoints/containers, radius, border, elevation;
- motion durations, easing, transitions;
- focus, disabled, selection, state, and data-visualization semantics;
- component-level tokens for high-value components.

### Generated/consumer formats

Select formats based on actual consumers:

- `variables.css` for framework-neutral web use;
- `tailwind-v4.css` using documented `@theme` namespaces;
- TypeScript theme objects and types;
- Style Dictionary or token-transformer outputs when already present;
- SwiftUI, Android XML/Compose, Flutter, React Native, or desktop-native resources;
- component-library themes such as Astryx only when used or requested.

Record which file is canonical and how the others are generated. Add drift validation.

### Fonts and assets

- Bundle redistributable fonts only when licenses allow it.
- Include license files and accurate attribution.
- Define language-aware fallback stacks and loading behavior.
- Include only approved, product-consumable imagery and icons.
- Keep source masters separate from generated outputs when both are needed.

## 4. Visual Proof And Demos

### Design System Explorer

For a portable web delivery, `design-system.html` should normally provide:

- project/brand identification;
- representative interactive product demo near the top;
- color palette with names, values, roles, and copy affordances;
- contrast evidence;
- complete type scale and font roles;
- spacing, sizing, shape, elevation, surface, and motion specimens;
- semantic state matrix;
- component recipes and do/don't guidance;
- source tabs for documents, tokens, CSS, Tailwind, and adapters;
- exact copy and format-labelled download actions;
- Compact/Extended switching when both are delivered;
- responsive desktop/mobile behavior and keyboard access.

Do not add redundant “open full demo” controls when the embedded demo is already an obvious interactive target.

### Product Demo

Build an actual product workflow rather than a marketing page. Include enough state to test the system:

- navigation and hierarchy;
- primary and secondary actions;
- data or content surfaces;
- selected, hover, focus, empty, loading, error, and disabled behavior where relevant;
- responsive behavior;
- theme switching when multiple modes are delivered.

## 5. Variants And Adapters

### Compact

Provide a concise, stable contract for agents and implementers:

- core principles;
- public semantic tokens;
- essential typography and geometry;
- component rules;
- accessibility minimums;
- minimal adapter source.

Compact must be a genuinely smaller source, not the same content hidden by the viewer.

### Extended

Provide the complete rationale and implementation surface:

- research/evidence boundaries;
- full foundations and modes;
- complete type scale and font details;
- state and component matrices;
- motion, visualization, imagery, localization, accessibility;
- framework integration and governance.

### Framework adapters

Include only relevant adapters. Each adapter should contain build/import guidance, theme source, global styles if required, and one real usage example. Compile or type-check it when possible.

## 6. Specialized Outputs

Select based on context:

- Figma variables, styles, component libraries, and Code Connect;
- Storybook or native component catalogs;
- chart palettes and visualization grammar;
- email, docs, presentation, or marketing UI subsets;
- white-label/multi-brand themes;
- internationalization and CJK typography specifications;
- print/export color specifications;
- motion prototypes and reduced-motion alternatives;
- governance, maturity, ownership, versioning, and deprecation metadata.

## 7. Handoff Inventory

The final response and manifest should state:

- delivery location;
- canonical source file;
- generated files and regeneration command;
- implemented modes and platforms;
- locally bundled assets and licenses;
- tests and visual checks actually run;
- skipped checks and residual risks;
- external handoffs still required.
