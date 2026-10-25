# Sheetbase Design

Agent-readable product-design guidance for [Sheetbase ELN](https://github.com/phlohouse/sheetbase-eln).

This repository separates three concerns:

1. **Judgment** — [`design.md`](./design.md) teaches agents how to make Sheetbase product-design decisions.
2. **Workflow** — [`skills/product-design/SKILL.md`](./skills/product-design/SKILL.md) tells an agent when and how to use that guidance.
3. **Mechanics** — shared components, tokens, CSS, linting, and tests remain in the Sheetbase application repository.

The structure is intentionally inspired by Vercel's approach to teaching product design to agents: prose should encode product judgment, while deterministic implementation details should live in code and checks.

## Use

For an agent working on Sheetbase UI:

1. Read `skills/product-design/SKILL.md`.
2. Read `design.md`.
3. Inspect the relevant Sheetbase product docs, mockups, implementation, and accepted design decisions.
4. Work in the narrowest valid mode: **Shape**, **Implement**, **Review**, **Copy**, or **Harden**.
5. Verify the rendered surface before claiming visible work is complete.

## Repository layout

The [board reference exports](./boards/README.md) include a [browsable HTML index](./boards/html/index.html) and matching light/dark screenshots. They are design snapshots, not evidence of implemented behavior.

```text
.
├── design.md
├── AGENTS.md
├── README.md
├── skills/
│   └── product-design/
│       └── SKILL.md
├── .github/
│   └── copilot-instructions.md
├── scripts/
│   └── check-design.py
├── docs/
│   └── adoption.md
└── examples/
    └── design-brief.md
```

## Relationship to `sheetbase-eln`

This repository is deliberately small. It should **not** become a duplicate of the Sheetbase component library or product documentation.

`sheetbase-eln` remains the source of truth for:
- implementation;
- actual reusable components;
- design tokens;
- product behavior;
- accepted ADRs;
- mockups;
- domain rules.

This repository is the portable design-agent layer.

## Recommended integration

In `sheetbase-eln`, add this repository as a submodule, subtree, or vendored directory, then route agents to:

```text
<design-agent-root>/skills/product-design/SKILL.md
```

For maximum reliability, also keep a short pointer in the consumer repository's `AGENTS.md`.

## Validation

Run:

```bash
python scripts/check-design.py
```

The check is intentionally lightweight. It verifies that the core agent contract remains present and catches accidental removal of critical sections. It does not attempt to lint aesthetics.

## Principles

- Start with the user's job, not pixels.
- Use evidence, not taste.
- Choose the smallest coherent intervention.
- Design every reachable state.
- Prefer components and checks for repeatable mechanics.
- Keep `design.md` focused on judgment.
- Treat the rendered surface as evidence for visible quality.

## License

Internal Phlohouse use unless explicitly relicensed.
