# Domain Docs

How the engineering skills should consume this repo's domain documentation when exploring the codebase.

This is a **single-context** repo: one `CONTEXT.md` and one `docs/adr/` at the root.

## Before exploring, read these

- **`CONTEXT.md`** at the repo root — the ubiquitous-language glossary.
- **`docs/adr/`** — read the ADRs that touch the area you're about to work in.

If either doesn't exist, **proceed silently**. Don't flag their absence; don't suggest creating them upfront. The `/domain-modeling` skill (reached via `/grill-with-docs` and `/improve-codebase-architecture`) creates them lazily when terms or decisions actually get resolved.

## File structure

```
/
├── CONTEXT.md
├── docs/adr/
│   ├── 0001-....md
│   └── 0002-....md
└── pyplecs/
```

## Use the glossary's vocabulary

When your output names a domain concept (in an issue title, a refactor proposal, a hypothesis, a test name), use the term as defined in `CONTEXT.md`. Don't drift to the synonyms the glossary explicitly lists under `_Avoid_`.

For example, `CONTEXT.md` defines **Cache Record**, **Raw PLECS Result**, **Simulation Result**, and **Simulation Task** — so write "Cache Record", not "cache entry" or "cached payload".

If the concept you need isn't in the glossary yet, that's a signal — either you're inventing language the project doesn't use (reconsider) or there's a real gap (note it for `/domain-modeling`).

## Flag ADR conflicts

If your output contradicts an existing ADR, surface it explicitly rather than silently overriding:

> _Contradicts ADR-0001 (Circuit Model is the single interchange seam) — but worth reopening because…_

## The Decision Log

The Decision Log is the table in [`docs/adr/README.md`](../adr/README.md). It is an **index**: one row per ADR, with
the date and the reason. The ADR file is the **authority**: the reasoning, the alternatives and the consequences. A
decision without an ADR is incomplete, and an ADR without a row is invisible.
