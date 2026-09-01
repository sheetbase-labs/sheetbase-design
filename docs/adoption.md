# Adopting `sheetbase-design`

The preferred architecture is:

```text
sheetbase-design
  ├─ design.md                 judgment
  └─ product-design skill      agent workflow

sheetbase-eln
  ├─ product/domain docs       truth
  ├─ accepted ADRs             decisions
  ├─ mockups                   visual evidence
  ├─ components/tokens         mechanics
  └─ tests/checks              deterministic enforcement
```

## Why keep this separate?

A separate repository makes the design-agent contract:
- easy to review;
- easy to version;
- reusable across agents;
- independent of a particular coding tool;
- less likely to be buried in application documentation.

It should remain intentionally small.

## Recommended consumer setup

### Option A — Git submodule

Add the repo under a predictable path such as:

```text
.agent/design/
```

Then add to the consumer `AGENTS.md`:

```markdown
For user-facing product-design work, read:
- `.agent/design/skills/product-design/SKILL.md`
- `.agent/design/design.md`
```

### Option B — Git subtree

Use if you want the guidance available without submodule ergonomics.

### Option C — vendored copy

Acceptable for simple consumers, but automate synchronization to prevent drift.

## Keep mechanics in Sheetbase

When a design rule can be encoded in a component, token, or deterministic check, prefer that over repeatedly telling an agent about it.

Examples:

- Button height belongs in the Button component.
- Focus behavior belongs in primitives/tests.
- Standard table density belongs in Table/DataGrid.
- Notebook block hover chrome belongs in NotebookBlock.
- Colour tokens belong in theme variables.

`design.md` should explain *why and when*, not duplicate every CSS declaration.

## Suggested next checks in `sheetbase-eln`

Over time, add deterministic checks for recurring regressions that agents actually produce. Examples:

- prevent new hard-coded brand colours outside theme files;
- flag raw `<button>` use where the Sheetbase button primitive is required;
- flag feature-local shadows/radii that bypass tokens;
- accessibility tests for icon-only controls;
- visual regression coverage for canonical workbench/document/registry surfaces.

Only add a check after observing a real recurring failure.
