---
name: Sheetbase
product: Sheetbase ELN
version: "1.1"
status: canonical
updated: "2026-09-01"
description: >
  Agent-readable product-design guidance for Sheetbase. Use this file to make
  product, interaction, hierarchy, composition, and visual decisions for any
  user-facing Sheetbase surface.
sources:
  canonical:
    - docs/knowledge/PRODUCT.md
    - docs/knowledge/DESIGN.md
    - docs/knowledge/mockups/
    - docs/knowledge/design/
  structural_reference:
    - https://vercel.com/design.md
scope:
  includes:
    - product UI
    - notebooks
    - sheets and data grids
    - registries and records
    - experiments
    - datasets
    - analysis
    - schemas
    - search
    - review and audit
  excludes:
    - marketing site
    - backend-only work
    - tests with no shipped UI impact
---

# Sheetbase product design

Sheetbase is a scientific working environment. It should feel precise, calm, dense, flexible, and trustworthy.

Working code is not enough. A Sheetbase interface must make the scientist's job obvious, preserve scientific meaning, use the right interaction for the object being manipulated, cover real states beyond the happy path, and look like part of the same product.

This file teaches **judgment**. Mechanical implementation details belong in reusable components, design tokens, styles, and automated checks where possible.

When this file conflicts with verified product behavior or a newer accepted design decision, follow the newer evidence and update the guidance rather than silently inventing a compromise.

---

# 1. Operating contract

## Start with the job, not the pixels

Before choosing a component or layout, identify:

- **User** — who is acting?
- **Job** — what are they trying to accomplish?
- **Object** — what scientific or product object are they acting on?
- **Context** — what do they already know or have selected?
- **Action** — what will they do?
- **Consequence** — what changes if they do it?
- **Success** — how will they know they are done?

Do not start from "what card should this be?" or "what would look good here?"

## Define the outcome before the output

For material UI work, be able to state:

- current user problem;
- desired behavior;
- success signal;
- non-goals;
- important constraints;
- open decisions.

If these are unclear, do not hide the uncertainty inside visual implementation.

## Use evidence, not taste

Prefer decisions supported by:

1. the user's explicit goal and constraints;
2. verified product behavior and domain truth;
3. canonical Sheetbase docs and accepted decisions;
4. existing production components and adjacent shipped patterns;
5. the current Sheetbase mockups;
6. general interface heuristics.

Existing code is evidence of what shipped, not automatic proof that it is the correct pattern.

## Choose the smallest coherent intervention

Before adding UI, ask whether the problem can be solved with:

- a better default;
- better hierarchy;
- better copy;
- better placement;
- progressive disclosure;
- reuse of an existing pattern;
- removal of unnecessary UI.

Do not solve one job by creating unrelated settings, panels, abstractions, or configuration.

## Decide before decorating

Resolve:

1. information architecture;
2. user flow;
3. object model;
4. component semantics;
5. states and consequences;
6. then visual styling.

Do not use colour, cards, or spacing to disguise an unresolved product decision.

## Design every reachable state

Only design states the product can actually enter, but do not stop at the ideal populated case.

Consider:

- loading;
- empty;
- sparse;
- populated;
- selected;
- editing;
- unsaved;
- validation;
- error;
- permission-limited;
- disabled;
- stale;
- conflict;
- optimistic;
- destructive;
- narrow viewport;
- large/extreme data.

## Verify the real surface

Source code can establish behavior. It cannot establish whether hierarchy, spacing, density, overflow, and interaction actually work.

For material visible changes, inspect the rendered result.

---

# 2. The Sheetbase north star

## The Precision Notebook

Sheetbase combines the ordered clarity of a scientific instrument with the flexibility of a working laboratory notebook.

The interface should be:

- **work-first** — the scientific record dominates;
- **calmly dense** — a lot can be visible without noise;
- **document-aware** — narrative and structured data coexist naturally;
- **relational** — connected records feel connected;
- **scientifically exact** — units, precision, provenance, and state are explicit;
- **quietly modern** — contemporary without decorative novelty.

It should feel closer to a high-quality IDE, data workspace, or scientific instrument than to a generic SaaS dashboard.

---

# 3. Reader and task hierarchy

Every Sheetbase screen should answer, in roughly this order:

1. **Where am I?**
2. **What am I working on?**
3. **What matters right now?**
4. **What can I do next?**
5. **What supporting detail is available if I need it?**

The primary job should be obvious within a few seconds.

Do not make the user reconstruct the page's purpose from six equal cards, a large title, and scattered actions.

---

# 4. Composition principles

## The work-first rule

The active scientific work is the strongest visual object on the page.

Examples of primary work:

- notebook content;
- a sheet/data grid;
- an experiment record;
- a dataset;
- a chart/output;
- a schema;
- a search result set.

Navigation, inspectors, metadata, and toolbar controls must support the work without competing with it.

**Observable test:** blur your eyes. The centre of gravity should be the actual scientific content, not the chrome.

## The calm-density rule

Reduce unnecessary space before reducing legibility.

Use:

- alignment;
- compact type;
- shallow vertical rhythm;
- stable widths;
- grouping;
- progressive disclosure;
- contextual actions.

Do not use:

- tiny text;
- hidden labels;
- crowded touch targets;
- huge empty regions presented as "premium."

## The stable-edges rule

On desktop:

- left = location, hierarchy, navigation;
- centre = work;
- right = properties, provenance, context.

Do not casually move the same concept between these planes across screens.

## The evidence-width rule

Let evidence use the width it needs.

Tables, sheets, plots, plate maps, and comparison views may expand wider than prose.

Do not squeeze evidence into a narrow article column because the surrounding text is narrow.

## The continuous-document rule

Notebook content should read as one scientific document.

Do not turn every block into a floating card.

## The border-before-shadow rule

Use:

1. alignment;
2. background plane;
3. border;
4. shadow only for floating surfaces.

Static cards should rarely need shadows.

---

# 5. Visual language

## Typography

Use:

- **Instrument Sans** for headings;
- **Inter** for interface text, metadata, tables, and scientific data;
- monospace only for code, machine-readable values, or alignment-sensitive identifiers.

Typical product scale:

| Role | Size | Weight |
|---|---:|---:|
| Page title | 24px | 650 |
| Record title | 20px | 650 |
| Section title | 16px | 600 |
| Component title | 14px | 600 |
| Body | 14px | 400 |
| Data | 13px | 400 |
| Label | 12px | 500 |
| Metadata | 12px | 400 |
| Micro label | 10px | 600 |

Rules:

- sentence case;
- left-align product headings;
- routine application screens do not use marketing-scale typography;
- do not use 700–900 weights in normal product UI;
- preserve scientific notation exactly;
- use tabular numerals where numerical columns align.

**Observable failure:** a page title occupies more visual attention than the work below it.

## Colour

The interface is mostly cool neutrals with one decisive blue.

Primary interaction:
- `#006EDC`

Selection wash:
- `#E7EFFB`

Primary text:
- `#0F141C`

Secondary text:
- `#5D646F`

Default border:
- `#DEE1E7`

Surface:
- `#FFFFFF`

Canvas:
- `#FDFDFF`

Semantic colours:
- success `#00A659`
- warning `#E8A200`
- danger `#EA3130`
- review violet `#9B61EA`
- analysis cyan `#00A3BB`

### Colour has a job

Every non-neutral colour must communicate:

- action;
- selection;
- status;
- validation;
- category;
- data.

If removing colour loses no meaning, remove it.

Do not use:
- gradients;
- ambient colour fields;
- decorative blue icons everywhere;
- glow;
- glass effects.

## Spacing

Use a 4px base grid.

Preferred gaps:
- 4px tightly related;
- 8px controls in a group;
- 12px compact content group;
- 16px component padding;
- 24px major section;
- 32px large document break.

In working product UI, 40px+ empty vertical gaps should be rare.

## Radius

Use restrained radii:

- 4–5px small elements;
- 7px controls;
- 8px panels;
- 12px larger dialogs;
- pill radius only for true chips/status tags.

Do not round every surface into a soft SaaS card.

## Density

Compact is the default.

Typical:
- row 28–32px;
- control 32px;
- comfortable control 36px;
- toolbar 36–40px;
- app header ~44px.

Do not enlarge components merely to make a screen feel polished.

---

# 6. Application shell

Default desktop composition:

```text
┌──────────────────────────────────────────────────────────────────────┐
│ app/workspace header                                               │
├───────────────┬───────────────────────────────────────┬──────────────┤
│ navigation    │                                       │ inspector    │
│ 200–288 px    │            active work                │ 264–360 px   │
│               │                                       │ optional     │
└───────────────┴───────────────────────────────────────┴──────────────┘
```

Preferred defaults:
- left sidebar ~232px;
- right inspector ~300px;
- header ~44px.

The centre gets the space.

### Page headers

Keep them compact.

Typical:

```text
Project / Experiment
Virus stability study                         [secondary] [primary]
In progress · owner · updated 09:32
```

Avoid hero-style product headers.

### Breadcrumbs vs tabs

Breadcrumbs answer **where am I?**

Tabs answer **which view of this object?**

Do not duplicate the same navigation in both.

---

# 7. Product surfaces

Choose the surface from the user's job, not from the component library.

## Workbench

Use when the user is actively manipulating structured information.

Examples:
- sheet;
- dataset explorer;
- analysis studio;
- schema editor;
- instrument run.

Structure:
- compact identity/context;
- shallow toolbar;
- dominant work area;
- optional inspector.

## Document

Use when narrative and structured evidence need to coexist.

Examples:
- experiment notebook;
- protocol;
- report;
- scientific record.

Structure:
- compact record identity;
- readable central flow;
- wide breakout evidence;
- contextual properties/comments.

## Registry

Use when the user's job is finding, comparing, selecting, or acting on records.

Examples:
- samples;
- experiments;
- datasets;
- materials.

Structure:
- compact title/actions;
- views/filters;
- dense table;
- inspector/detail on selection.

## Overview

Use when the user's job is orientation or triage.

Show:
- meaningful status;
- recent or active work;
- important metrics;
- next actions;
- compact supporting evidence.

Do not default to six equal KPI cards.

---

# 8. Sheets

A Sheetbase sheet must feel like a real spreadsheet backed by a data model.

It is not "a table with editable cells."

## User job

A scientist opens a sheet to:

- enter data quickly;
- inspect many records at once;
- compare values;
- create records;
- update records;
- combine related datasets;
- add ad-hoc or derived columns;
- validate data;
- copy/paste;
- move efficiently with the keyboard.

The design must support that mental model.

## Composition

The grid is the primary plane.

Keep toolbars shallow.

Recommended control set:

```text
[View ▾] [Filter] [Sort] [Group]     Search…     [Fields] [•••]
```

Avoid spreadsheet-style ribbon bloat.

## Grid behavior

Make obvious:

- current selection;
- active cell;
- edit mode;
- validation errors;
- frozen headers;
- column identity;
- row identity where needed.

Numbers align consistently.

Use compact row heights.

Horizontal scrolling is normal and should not be treated as a failure.

## Multiple datasets

A sheet may combine:

- fields from one dataset;
- fields from related datasets;
- ad-hoc columns;
- calculated fields;
- newly created records.

Origin must remain inspectable without fragmenting the grid.

Prefer:
- subtle grouped headers;
- linked-record indicators;
- provenance in column menus;
- inspector detail;
- a small derived-field mark.

Do not colour every source dataset differently.

## Record creation

Creating records from a sheet should feel like a natural extension of editing.

The user should be able to understand:

- what object will be created;
- which schema applies;
- what is required;
- whether the row is draft/unsaved;
- what happened after commit.

## Sheet anti-pattern: **Form Grid**

A Form Grid looks like a spreadsheet but behaves like a page full of individual form inputs.

Symptoms:
- tab order feels like a web form;
- selection is per-input rather than grid-based;
- copy/paste is poor;
- keyboard movement is inconsistent;
- every cell has full input chrome.

Avoid it.

---

# 9. Notebook

The notebook is a continuous scientific document composed from typed blocks.

## User job

A scientist uses the notebook to:

- explain what they did;
- combine free-form notes with structured records;
- embed data;
- show analysis;
- reference samples/materials;
- preserve context and provenance;
- review the scientific story.

## Composition

Prose should normally stay within a readable measure.

Evidence may break wider:
- sheets;
- tables;
- plots;
- images;
- plate maps.

Block boundaries are quiet at rest.

Manipulation controls become visible on:
- hover;
- focus;
- selection.

## Blocks

Potential block types include:

- text;
- heading;
- sheet;
- table;
- chart;
- dataset;
- record reference;
- image/file;
- protocol;
- analysis output;
- result summary;
- callout;
- code/formula where appropriate.

All blocks should still look like one product.

## Notebook anti-pattern: **Card Stack**

A Card Stack turns every notebook block into an independently raised rounded tile.

Symptoms:
- too many borders;
- too many shadows;
- excessive padding;
- document flow disappears;
- every block looks equally important.

Avoid it.

---

# 10. Experiments

An experiment is a composed scientific record, not one giant form.

Possible views:
- overview;
- notebook;
- samples/materials;
- datasets;
- results;
- analysis;
- files;
- review;
- history/audit.

Use a compact local navigation rather than placing every section on one mega-page.

The experiment header should surface:
- identity;
- status;
- project;
- owner;
- important run/date context;
- primary next action.

Do not waste the top of the page on decorative identity.

---

# 11. Dataset explorer

The dataset is the point.

Priority order:

1. dataset identity;
2. view/query controls;
3. data grid;
4. schema/properties;
5. provenance/detail.

Do not lead with generic summary cards unless they directly support the dataset job.

---

# 12. Analysis studio

Analysis is a working surface.

Recommended structure:

```text
┌───────────────┬────────────────────────────┬─────────────────┐
│ variables /   │                            │ parameters /    │
│ source data   │       plot / output        │ configuration   │
│               │                            │                 │
├───────────────┴────────────────────────────┴─────────────────┤
│ optional table / diagnostics / history                       │
└──────────────────────────────────────────────────────────────┘
```

The output is central.

Controls are compact and grouped.

Transformations and parameters must be inspectable.

Plots need:
- explicit axes;
- units;
- clear legends;
- visible thresholds;
- missing-data treatment where relevant.

Do not use chart-card galleries as a substitute for analysis workflow.

---

# 13. Schema editor

Schema editing should feel like editing a structured model, not filling out a long enterprise form.

A field can have:
- name;
- type;
- description;
- required;
- default;
- unit;
- validation;
- relation;
- controlled vocabulary;
- permissions/behavior where relevant.

Preferred composition:
- ordered field list/table in centre;
- direct inline editing for simple properties;
- advanced configuration in right inspector;
- reorder;
- add-field;
- impact/preview where useful.

## Schema anti-pattern: **Field Card Farm**

One large card per schema field creates enormous vertical waste and makes comparison difficult.

Use rows and inspectors instead.

---

# 14. Registries and records

Registries should feel like serious data tools.

Default:
- compact toolbar;
- filters/views;
- dense table;
- contextual actions;
- detail/inspector on selection.

Focused record pages should be structured around the object, not a dashboard of summary cards.

For property-heavy objects:
- use compact description lists;
- give long/structured content its own section;
- show related records as tables/linked rows.

---

# 15. Search and knowledge

Search results should preserve domain context.

A useful result communicates:

- name;
- object type;
- location;
- match reason;
- status;
- useful date/context.

Use compact grouped results.

Do not create oversized search-result cards.

---

# 16. Review, approval, and audit

Compliance does not require visually ugly enterprise UI.

Review state should make explicit:
- state;
- actor;
- timestamp;
- next action.

Audit entries are structured records, not vague activity prose.

Useful audit anatomy:
- time;
- actor;
- action;
- object or field;
- old/new value or summary;
- reason/context if required.

Scientific trust comes from clarity and traceability, not red borders everywhere.

---

# 17. Tables

Use tables for structured comparison and relational data that does not require spreadsheet interaction.

Default:
- 30–32px header;
- ~32px rows;
- 12px headers;
- 13px cells;
- subtle separators;
- hover only when interactive;
- pale-blue selection;
- numeric values right aligned.

Let tables use the available width when comparison benefits.

Do not squeeze an evidence table to prose width.

Use `—` for genuinely absent values when blank would be ambiguous.

---

# 18. Charts

Scientific plots optimize interpretation.

Prefer:
- quiet axes;
- fine gridlines;
- compact titles;
- explicit units;
- small legends;
- full use of available plotting area.

Avoid:
- 3D;
- decorative gradients;
- thick frames;
- large title bars;
- legends floating over data;
- motion for spectacle.

## Chart anti-pattern: **Dashboard Gallery**

A Dashboard Gallery treats analysis as a collection of equally sized decorative chart cards.

The user's job is analysis, not admiring chart variety.

---

# 19. Status

Use a controlled vocabulary.

Typical pattern:

```text
● In progress
● Review
● Approved
● Failed
```

Colour should sit in the mark, icon, or pale wash.

Text remains highly legible.

## Status anti-pattern: **Rainbow Pills**

Symptoms:
- every status has a different saturated fill;
- too many colours;
- status dominates the surrounding data;
- meaning depends on colour.

Avoid it.

---

# 20. Forms

Labels remain visible.

Placeholder text is not a label.

Read-only and disabled are distinct.

Validation appears next to the affected field and explains the fix where possible.

Units are explicit.

Do not hide units inside placeholders.

Preserve user input through recoverable errors.

---

# 21. Actions and consequences

Important actions should communicate:

- exact object;
- scope;
- consequence;
- reversibility.

Use navigation components for navigation and action components for actions.

Prefer inline disclosure before modals.

Prefer strong defaults over creating a setting.

Destructive actions should be proportional to impact and offer undo when the product can honestly support it.

---

# 22. Responsive behavior

Do not solve narrow width by scaling the desktop page down.

Priority:

1. preserve active work;
2. collapse secondary navigation;
3. turn inspector into sheet/drawer;
4. retain horizontal scrolling for dense data;
5. hide lower-priority metadata only if it remains accessible elsewhere.

Do not convert a serious data grid into a stack of cards unless the task explicitly calls for a different mobile interaction.

---

# 23. Accessibility

Minimum target: WCAG 2.2 AA.

Require:
- keyboard-accessible controls;
- visible focus;
- correct semantic structure;
- labelled icon buttons;
- appropriate dialog focus behavior;
- non-colour status differentiation;
- reduced-motion support;
- logical tab order;
- accessible grid behavior;
- sufficient contrast.

Complex sheets should follow an established ARIA grid interaction model rather than inventing one.

---

# 24. Dark mode

Dark mode preserves hierarchy rather than simply inverting colour.

Use quiet neutral surfaces.

Do not introduce:
- glow;
- glass;
- neon;
- saturated coloured panels.

Data-series identity should stay stable while luminance is adjusted for readability.

---

# 25. Named generated-design failures

Naming recurring failures helps agents recognize them.

## **SaaS Card Quilt**

Many equal rounded cards, each with large padding and similar visual weight.

Why it fails:
- destroys hierarchy;
- wastes space;
- makes scientific data feel secondary.

Use rows, sections, tables, and one dominant work surface instead.

## **Hero Creep**

Routine product pages gradually acquire larger titles, subtitles, badges, and whitespace.

Why it fails:
- pushes the actual work below the fold;
- makes every page feel like marketing.

Keep page identity compact.

## **Pill Soup**

Excessive pill-shaped controls, tags, and statuses.

Why it fails:
- adds noise;
- weakens semantic distinction;
- makes dense screens visually bubbly.

Use plain text, rows, compact controls, and pills only where the shape carries meaning.

## **Inspector Dashboard**

The right inspector becomes a stack of cards, charts, and large controls.

Why it fails:
- competes with the centre;
- increases width pressure;
- makes context look primary.

Keep inspectors dense and subordinate.

## **Toolbar Creep**

Every new feature adds another visible button to the toolbar.

Why it fails:
- scanning gets slower;
- primary actions disappear;
- narrow layouts collapse badly.

Group low-frequency actions and use contextual menus.

## **Colour Confetti**

Different object types, sections, icons, and cards receive arbitrary accent colours.

Why it fails:
- semantic colour loses meaning;
- product looks less scientific.

Reserve colour for action, state, category, validation, or data.

## **Fake Spreadsheet**

An editable table looks superficially grid-like but lacks spreadsheet interaction.

Why it fails:
- user mental model and behavior diverge.

Use a real grid interaction model.

## **Document Tiles**

Notebook content is broken into visually isolated cards.

Why it fails:
- destroys continuity of scientific narrative.

Use subtle block affordances inside one document plane.

## **Compliance Chrome**

Regulated features are made visually heavy just because they are regulated.

Why it fails:
- creates fear/noise without improving traceability.

Make state and provenance explicit, not ornamental.

## **Tiny Science**

Dense scientific UI is implemented by shrinking text below comfortable working sizes.

Why it fails:
- density becomes illegibility.

Achieve density through structure before font reduction.

---

# 26. Observable decisions

Write and review design guidance in observable terms.

Good:
- "Let evidence tables use the full width available to them."
- "Keep routine page titles at 24px or below."
- "Use one toolbar row unless the workflow genuinely requires a second."
- "Keep the inspector subordinate to the central work area."
- "Reveal notebook block manipulation controls on hover/focus/selection."

Weak:
- "Make it cleaner."
- "Make it premium."
- "Improve visual hierarchy."
- "Use whitespace well."
- "Make it more scientific."

Whenever a review produces vague feedback, convert it into something an agent can observe.

---

# 27. Available primitives

Agents should use repository-owned Sheetbase components before inventing new ones.

The component library should own repeatable mechanics such as:

- button variants;
- input variants;
- typography;
- spacing;
- borders;
- radii;
- menus;
- dialogs;
- tabs;
- status;
- inspector sections;
- table styling;
- sheet/grid selection states;
- chart typography;
- notebook block chrome;
- page headers.

This file should not be the only place those mechanics exist.

When a recurring visual correction can be expressed deterministically in shared code, move it there.

---

# 28. Agent workflow

For material user-facing work:

## 1. Set the mode

Choose the narrowest valid mode:

| Mode | Intent |
|---|---|
| Shape | Decide how a new flow/surface should work |
| Implement | Build or change the interface |
| Review | Critique without silently editing |
| Copy | Improve user-facing language |
| Harden | Preserve direction while fixing states, resilience, accessibility, and finish |

## 2. Load context

Read:
- relevant product docs;
- existing implementation;
- accepted design decisions;
- relevant mockups;
- domain behavior that determines validation, permissions, mutation, and side effects.

## 3. Write a compact design brief

Capture:

- user;
- job;
- object;
- current behavior;
- desired outcome;
- success;
- non-goals;
- action;
- consequence;
- reversibility;
- permissions;
- open decisions.

## 4. Map the surface

Identify:
- entry point;
- visible regions;
- overlays;
- transitions;
- exits;
- return paths.

## 5. Map reachable states

Only include states the system can actually reach.

## 6. Choose composition

Select:
- workbench;
- document;
- registry;
- overview;
- or an established adjacent product pattern.

## 7. Implement the smallest coherent change

Reuse existing primitives.

Do not absorb unrelated redesign work.

## 8. Verify

Check:
- primary job;
- hierarchy;
- density;
- compact and wide viewports;
- keyboard/focus;
- loading;
- empty;
- validation;
- errors;
- permissions;
- long labels;
- large values;
- large row counts;
- horizontal overflow;
- dark mode if supported.

Inspect the rendered surface before claiming visual completion.

---

# 29. Product-design standards

- Make the user's primary task unmistakable.
- Preserve the user's mental model unless changing it solves a verified problem.
- Name exact objects and consequences for important actions.
- Prefer inline disclosure to modal interruption.
- Prefer strong defaults to configuration.
- Use hierarchy, spacing, and alignment before containers.
- Keep data and evidence more prominent than chrome.
- Keep scientific units, precision, and provenance visible.
- Preserve input through recoverable errors.
- Keep loading labels stable.
- Use colour semantically.
- Let structured data use the width it needs.
- Use components that match the user's mental model.
- Avoid decorative novelty unless it clarifies structure or state.

---

# 30. Hard constraints

## Do

- Keep routine page headings compact.
- Make central work dominant.
- Use dense rows and controls.
- Use fine neutral borders.
- Use Instrument Sans + Inter.
- Use tabular numerals where appropriate.
- Use a single primary interactive blue.
- Use pale selection states.
- Keep inspectors narrow and subordinate.
- Let tables and charts break wider than prose.
- Treat sheets as real spreadsheet surfaces.
- Treat notebooks as continuous documents.
- Make units explicit.
- Preserve provenance.
- Design real reachable states.
- Verify rendered UI.

## Don't

- Do not use giant product headings.
- Do not make sparse card dashboards by default.
- Do not use gradients for decoration.
- Do not use glassmorphism or glow.
- Do not use serif fonts.
- Do not use heavy static shadows.
- Do not make large rounded cards the default container.
- Do not turn every status into a saturated pill.
- Do not use colour without meaning.
- Do not use decorative icons.
- Do not let the inspector dominate.
- Do not build fake spreadsheets.
- Do not turn notebook blocks into card tiles.
- Do not hide units in placeholders.
- Do not truncate critical values without access to the full value.
- Do not ship stock component-library styling.
- Do not centre product page headings.
- Do not add whitespace merely to look premium.
- Do not invent new patterns when an established Sheetbase pattern fits.

---

# 31. Review rubric

A successful Sheetbase surface should satisfy all of these.

## Job

- The user's primary job is clear.
- The primary action is clear.
- Important consequences are explicit.
- The interface matches the object being manipulated.

## Structure

- The work dominates chrome.
- Supporting detail is available without competing.
- Evidence gets adequate width.
- Navigation and contextual properties live in predictable places.

## Density

- Space is used efficiently.
- Text remains legible.
- Toolbars remain shallow.
- Tables and grids remain dense.
- No unnecessary card containers are present.

## Scientific quality

- Units are explicit.
- Precision is preserved.
- Missing and invalid states are distinct.
- Provenance is available.
- Derived values are identifiable.
- Plot labels are sufficient for interpretation.

## Interaction

- Keyboard access works where expected.
- Focus is visible.
- Selection is obvious.
- Validation is local and actionable.
- Unsaved states are clear.
- Destructive consequences are proportional and explicit.

## Resilience

- Loading is coherent.
- Empty state is useful.
- Error state is actionable.
- Long content does not break layout.
- Large datasets do not collapse the design.
- Narrow viewports preserve the user's task.

## Brand

- It does not look like generic SaaS.
- It does not look like stock shadcn.
- It does not use decorative novelty.
- It feels like the same product as the accepted Sheetbase mockups.

---

# 32. Guidance maintenance

Treat design guidance like code.

A new rule should usually come from a repeated, observable correction.

For each proposed rule ask:

- Did this failure actually occur?
- Does it generalize beyond one screen?
- Is prose the right place for it?
- Should the fix instead live in a component?
- Can it be checked deterministically?
- Does it conflict with another surface?

Prefer the narrowest enforcement point:

- product behavior;
- shared component;
- design token;
- lint/check;
- this file;
- explicit exception.

Do not expand this file with speculative rules that have never solved a real failure.

---

# Final principle

**Sheetbase should look designed for scientists who use it for hours, not designed for screenshots.**

As capability increases, the interface should become more structured and more useful — not louder.

The target is a workspace with excellent scientific semantics, compact controls, serious data interaction, flexible notebook composition, and almost no decoration that cannot explain why it exists.
