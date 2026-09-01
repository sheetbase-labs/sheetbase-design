---
name: product-design
description: >
  Design, implement, review, or harden Sheetbase user-facing product surfaces.
  Use for any task where layout, interaction, hierarchy, component choice,
  scientific presentation, user-facing state, or product copy materially changes.
---

# Sheetbase Product Design Skill

Use this skill for Sheetbase product-design work.

The purpose is not to make agents "more creative." It is to make product decisions more deliberate, evidence-based, on-brand, and verifiable.

## Required references

Read, in order:

1. `design.md` in this repository.
2. The relevant `phlohouse/sheetbase-eln` product/domain documentation.
3. The existing implementation of the affected surface.
4. Accepted design ADRs/decisions.
5. Relevant current mockups.
6. Adjacent shipped patterns that solve a similar job.

Do not infer product behavior from a mockup when the code or product docs establish otherwise.

Do not infer visual quality from source code alone.

## Pick one mode

Choose the narrowest mode that matches the task.

### Shape

Use when deciding how a new feature, flow, or surface should work before implementation.

Deliver:
- user/job/object;
- desired outcome;
- non-goals;
- action and consequence;
- surface map;
- reachable states;
- chosen composition;
- unresolved decisions.

Do not prematurely specify low-level styling that shared components should own.

### Implement

Use when changing shipped UI.

Before coding:
- identify the user job;
- inspect existing components and adjacent patterns;
- map relevant states;
- identify consequences and permissions;
- pick the smallest coherent intervention.

During implementation:
- reuse Sheetbase components;
- preserve scientific semantics;
- avoid introducing feature-local design primitives;
- keep work dominant over chrome.

Before completion:
- inspect the rendered result;
- test narrow and wide layouts where relevant;
- test keyboard/focus;
- test reachable empty/loading/error/validation states.

### Review

Use when critiquing an existing surface without silently changing it.

Review in this order:

1. **Job** — is the primary task clear?
2. **Behavior** — does the interaction match the object and consequence?
3. **Hierarchy** — does work dominate chrome?
4. **Composition** — is the right surface/archetype used?
5. **Density** — is space used efficiently without harming legibility?
6. **States** — are real reachable states handled?
7. **Scientific meaning** — are units, precision, validation, and provenance clear?
8. **Accessibility** — keyboard, focus, semantics, contrast.
9. **Brand** — does it match Sheetbase rather than generic SaaS?

Convert vague feedback into observable corrections.

Bad:
- "make this cleaner"
- "make it more premium"

Good:
- "reduce the page header from 148px to a compact title + metadata row so the grid begins above the fold"
- "replace four nested cards with one bounded section and row dividers"
- "let the results table use the full work area instead of constraining it to prose width"

### Copy

Use for meaningful user-facing product language.

Priorities:
- exact object names;
- exact consequences;
- concise scientific language;
- useful errors;
- no vague enterprise prose;
- consistent terminology.

For destructive or regulated actions, state scope and consequence precisely.

### Harden

Use when the direction is already accepted and the task is to make it robust.

Check:
- loading;
- empty;
- sparse;
- large/extreme data;
- long labels;
- validation;
- error recovery;
- permissions;
- unsaved state;
- destructive behavior;
- narrow viewport;
- keyboard/focus;
- dark mode if supported;
- overflow;
- performance-sensitive density.

Do not turn hardening into an unsolicited redesign.

## Mandatory design brief

For material work, establish this before implementation:

```markdown
User:
Job:
Object:
Context:
Desired outcome:
Primary action:
Consequence:
Success signal:
Non-goals:
Permissions:
Reversibility:
Reachable states:
Open decisions:
```

This may live in agent reasoning or task notes; it does not need to become permanent product documentation unless useful.

## Composition selection

Prefer one of the established Sheetbase archetypes:

- **Workbench** — active manipulation of structured information.
- **Document** — narrative + structured scientific evidence.
- **Registry** — find/compare/select/act on records.
- **Overview** — orientation and triage.

Do not start from a component such as "Card".

## Named failure patterns

Actively check for the failures defined in `design.md`, especially:

- SaaS Card Quilt
- Hero Creep
- Pill Soup
- Inspector Dashboard
- Toolbar Creep
- Colour Confetti
- Fake Spreadsheet
- Document Tiles
- Compliance Chrome
- Tiny Science

If one appears, fix the underlying composition rather than polishing it.

## Where a correction belongs

When a design failure repeats, choose the narrowest durable enforcement point:

1. product behavior;
2. shared component;
3. design token/style;
4. deterministic check;
5. `design.md`;
6. explicit one-off exception.

Do not grow `design.md` into a CSS reference manual.

## Completion standard

Visible work is not complete because JSX compiles.

Before claiming completion, confirm:

- the user's job is obvious;
- the primary action is obvious;
- consequences are explicit where important;
- the work dominates chrome;
- density matches Sheetbase;
- scientific values preserve meaning;
- real reachable states are handled;
- keyboard/focus works;
- the rendered surface was inspected.

If rendered verification is unavailable, say so explicitly.
