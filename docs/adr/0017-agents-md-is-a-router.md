# ADR-0017 — AGENTS.md is a router

- **Status**: Accepted
- **Date**: 2026-12-23

## Context

ADR-0016 made `AGENTS.md` the one agent-instruction file. The file kept all the
content of the old `CLAUDE.md`: commands, architecture notes, the
statement-owner table and the Decision Log. It had 103 lines, and an agent
loads all of them in every session.

Two problems follow from that:

- The Decision Log and the index in `docs/adr/README.md` list the same
  decisions. ADR-0004 gives each kind of statement one owner. ADR-0001,
  ADR-0002 and ADR-0003 had an index row but no Decision Log row.
- `.claude/skills.md` was a second home for the commands. It pointed at two
  paths that do not exist, and its install command contradicted ADR-0008.

No file told an agent which ADRs and which tests belong to a code area.

The Interpretable Context Methodology (ICM) gives a pattern for this. A small
entry file points to shelves, and the shelves hold the content.

## Decision

**`AGENTS.md` is a router.** It holds the hard rules, a task table and the
statement-owner table. It holds no other content and has a maximum of 60 lines.

| Content | Owner |
|---|---|
| The Decision Log | `docs/adr/README.md`, one table with the date and the reason |
| Commands | `docs/agents/commands.md` |
| ADRs and tests for each code area | `docs/agents/change-map.md` |

This decision supersedes the part of ADR-0016 that keeps the Decision Log in
`AGENTS.md`. The rest of ADR-0016 stays: one instruction file, and `CLAUDE.md`
imports it.

The repository breaks two ICM rules on purpose:

- **`CONTEXT.md` stays the glossary.** ICM puts the routing table there. The
  domain skills and ADR-0004 use that file for terms, so the task table is in
  `AGENTS.md`.
- **There is no system map of the code.** The ICM form for a code repository
  has one card per type, and each card describes the code. ADR-0004 does not
  permit that. The change map gives only paths, ADRs, tests and prohibitions.

## Consequences

- A new ADR needs one row in one table, not two rows in two files.
- The push gate fails if `AGENTS.md` has more than 60 lines, if a relative link
  in a root entry file or in `docs/` does not resolve, or if a path in the
  change map does not exist.
- The gate cannot find a code area that has no row in the change map. The
  author of a new package adds the row.
- An agent reads one more file before it builds or tests. In return, each
  session loads a smaller entry file.
