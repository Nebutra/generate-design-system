# Design Method

## Contents

1. Evidence hierarchy
2. Product fit
3. Foundations
4. Semantic architecture
5. Typography
6. Color and visibility
7. Components and behavior
8. Responsive and localization
9. Governance

## 1. Evidence Hierarchy

Label decisions by evidence level:

1. User-supplied fact or explicit direction.
2. Repository/product evidence.
3. Measured artifact finding.
4. Standards-backed requirement.
5. Design hypothesis requiring validation.

Do not upgrade level 5 into market research or user insight. When evidence conflicts, prioritize explicit product constraints, accessibility, and real implementation behavior over aesthetic preference.

## 2. Product Fit

Before selecting visual language, answer:

- Who uses the product, in what environment, for how long, and under what pressure?
- What must be scanned, compared, trusted, remembered, or acted on quickly?
- Is the interface operational, consumer, editorial, expressive, ceremonial, educational, spatial, or mixed?
- Which surfaces carry brand expression, and which must remain quiet?
- What are the platform, performance, localization, and accessibility constraints?

Operational systems favor stable dimensions, compact hierarchy, restrained surfaces, persistent navigation, tables, inspectors, explicit states, and low visual fatigue. Expressive products may use richer imagery, motion, or illustration when those choices serve the task.

## 3. Foundations

Define foundations as interoperable contracts:

- Color: primitives, semantic roles, modes, states, visualization.
- Typography: display, UI/body, mono/data, locale fallbacks, scale, weight, leading.
- Space: base unit, scale, control heights, page and reading widths.
- Shape: borders, radii, icon geometry, container grammar.
- Elevation: surface steps before shadows; explicit overlay behavior.
- Motion: duration, easing, choreography, reduced-motion replacement.
- Imagery: subject, composition, crop, lighting, authenticity, exclusions.

Avoid one-note palettes and default visual trends. A system may be monochrome, colorful, warm, cool, editorial, utilitarian, or playful when that matches the project.

## 4. Semantic Architecture

Prefer this dependency direction:

```text
measured/source evidence
→ primitives
→ semantic aliases by mode
→ component tokens by state
→ framework adapters
→ visual specimens and product UI
```

Do not let component code depend directly on image-derived or brand-narrative color names. Use semantic roles such as background, surface, text, border, accent, focus, success, warning, danger, selected, and capability/category roles.

Use one canonical source and deterministic generation. If generation is not implemented, add parity tests that compare duplicated values.

## 5. Typography

Choose type based on function:

- Display/brand: distinction, voice, optical behavior, headline languages.
- UI/body: legibility, density, numeral quality, language coverage, variable/static availability.
- Mono/data: tabular alignment, ambiguous glyph distinction, code coverage.

Check licenses before bundling. Include `font-display`, subsets, fallbacks, and local assets when portability matters. Test mixed scripts, punctuation, long words, numeric tables, zoom, and browser rasterization.

Use uncommon variable weights only when browser and downstream tool support are verified. Public cross-tool contracts are usually safer with named 400/500/600/700 steps.

## 6. Color And Visibility

Use perceptual color spaces such as OKLCH for ramp construction and perceived-lightness control. Preserve sRGB-compatible fallbacks when required by the stack.

Treat harmony and legibility as separate problems:

- Harmony organizes relationships and brand expression.
- WCAG contrast validates readable foreground/background and UI boundaries.
- Status requires color plus label, icon, shape, pattern, or position.
- Data visualization requires direct labels, ordered lightness for sequential data, and distinguishable categories.

Calculate contrast for actual states, not only foundation swatches. Include focus, hover, pressed, disabled, placeholder, selection, charts, and overlays.

## 7. Components And Behavior

For every high-value component, specify:

- anatomy and content slots;
- variants and semantic intent;
- sizes and stable dimensions;
- default, hover, pressed, focus-visible, disabled, loading, selected, error, and success states;
- keyboard and pointer interaction;
- accessible name and state announcement;
- truncation, wrapping, overflow, empty, and long-content behavior;
- responsive/container behavior;
- theming and localization behavior.

Use native controls and familiar icons where possible. Cards should represent discrete objects, grouped options, or genuinely framed tools, not arbitrary page sections.

## 8. Responsive And Localization

- Define content-driven breakpoints and container behavior.
- Verify mobile, tablet, laptop, wide desktop, zoom, and text enlargement.
- Prevent fixed-format elements from shifting when values change.
- Define CJK and other locale fallback stacks explicitly.
- Test mixed-script baselines, full-width punctuation, RTL when applicable, pluralization, and text expansion.
- Avoid hiding essential commands merely to fit a narrow viewport.

## 9. Governance

Record:

- version and change policy;
- token/component owner;
- maturity status: draft, beta, stable, deprecated;
- deprecation and migration process;
- browser/platform support;
- source-of-truth and generation commands;
- contribution and review criteria;
- objective gates for adding new primitives or components.

Prefer extending semantic coverage over adding visually similar one-off tokens.
