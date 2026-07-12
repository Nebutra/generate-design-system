# Validation

## Contents

1. Structural gates
2. Token and code gates
3. Accessibility gates
4. Visual and interaction gates
5. Asset and font gates
6. Handoff reporting

## 1. Structural Gates

- Ensure every `required` inventory item exists and every omission has a reason.
- Reject TODOs, placeholder copy, fake metrics presented as research, dead controls, missing downloads, and empty adapter folders.
- Confirm Compact is genuinely concise and Extended is genuinely complete.
- Confirm copied/downloaded explorer sources exactly match checked-in files.
- Run `scripts/validate_delivery.py` with flags matching the declared contract.

## 2. Token And Code Gates

- Parse all JSON and validate expected DTCG `$value`/`$type` structures.
- Resolve aliases and detect missing or circular references.
- Compare generated CSS, Tailwind, framework adapters, and explorer source data with the canonical token source.
- Validate CSS syntax, TypeScript types, native resources, and framework adapters using the project's real toolchain.
- Scan for hardcoded component values that should consume semantic tokens.
- Verify modes do not leave semantic tokens unresolved.

## 3. Accessibility Gates

- Validate normal text at WCAG 2.2 AA minimum and large text/UI boundaries at applicable thresholds.
- Test focus indicators, keyboard order, tab/tabpanel semantics, menus, dialogs, tooltips, toggles, segmented controls, and icon-only buttons.
- Test target sizes and spacing.
- Test reduced motion, forced colors/high contrast, color-vision simulations, zoom, and text enlargement.
- Ensure every status has a non-color channel.
- Use automated accessibility tooling plus manual keyboard inspection; neither replaces the other.

## 4. Visual And Interaction Gates

- Render the Explorer and Demo in real browsers.
- Capture desktop and mobile screenshots at representative widths.
- Check text overflow, clipping, overlap, blank media, incorrect crops, layout shifts, scroll traps, and fixed-size instability.
- Exercise hover, press, focus, copy, download, theme, tabs, Compact/Extended switching, dialogs, error states, and responsive navigation.
- Compare critical screenshots after changes.
- Verify embedded demos remain usable inside their container, not only as full pages.

## 5. Asset And Font Gates

- Confirm local asset paths resolve offline when portability is promised.
- Ensure bundled fonts load rather than silently falling back.
- Match every font asset with its license and attribution.
- Check subset coverage for the product's languages and symbols.
- Optimize size without deleting required variable axes or glyphs.
- Remove unused, rejected, stale, or legacy assets from product-consumable paths.

## 6. Handoff Reporting

Report only checks actually run. Use language such as:

```text
Verified: JSON parse, token alias resolution, Chrome desktop/mobile render,
keyboard tab flow, local font loading, copy/download parity.

Not verified: Safari rendering, packaged native adapter, real user research.

Residual risk: CJK font asset not bundled; relies on documented system fallback.
```

Never convert “not tested” into “should work.”
