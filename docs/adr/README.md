# Architecture Decision Records: the Decision Log

Why we chose X over Y. One decision per file, numbered in the order they were
accepted, never edited after acceptance — a decision that changes is
**superseded** by a new ADR that says so.

An ADR does not describe what the code does (ADR-0004: the code does that) and
does not carry status (the issue tracker does that).

| # | Date | Decision | Rationale | Status |
|---|---|---|---|---|
| [0001](0001-circuit-model-is-the-single-interchange-seam.md) | 2026-08-19 | Circuit Model is the single interchange seam | Each interchange format is one adapter on the Circuit Model, not a separate pipeline. No format-to-format path bypasses it. | Accepted |
| [0002](0002-cache-record-identity-is-owned-by-the-topology-key-map.md) | 2026-08-19 | Cache Record identity is owned by the topology key map | Two efforts wrote the same statement. The map owns what the key is; the architecture epic owns what happens to the record. | Accepted |
| [0003](0003-only-contracts-are-promotable-to-pycircuitsim-core.md) | 2026-08-19 | Only contracts are promotable to `pycircuitsim-core` | A contract duplicated verbatim cannot drift in behaviour; a duplicated implementation is duplicated code. Keeps PyPLECS standalone. | Accepted |
| [0004](0004-code-is-the-only-architecture-truth.md) | 2026-08-20 | Code is the only architecture truth | `docs/architecture.md`, both PRDs and the user-doc set all drifted from the code. `docs/` now holds only ADRs, the story map, research, and agent conventions; README is the one user-facing doc. Supersedes the 2026-02-24 "Architecture details in docs/" and 2026-04-25 "Move `articles/`" rows. | Accepted |
| [0005](0005-pyplecs-is-a-thin-execution-engine.md) | 2026-08-20 | PyPLECS is a thin execution engine | PyPLECS runs the parameter vectors it is given; choosing them adaptively belongs to the caller. Stated without naming any orchestrator, so it holds for all of them. | Accepted |
| [0006](0006-two-model-flavors-no-merge.md) | 2026-08-20 | Two model flavors, no merge | Vendored contract models are field-level incompatible with `pyplecs/core/models.py`; merging would break every `result.timeseries_data` call site. Name-level ABC conformance only; interop adapter deferred. | Accepted |
| [0007](0007-verbatim-tables-rewritten-prose.md) | 2026-08-20 | Verbatim tables, rewritten prose | `plecs-expert` mirrors proprietary PLECS docs into a public repo. Factual tables verbatim, all prose original in caveman style, `LICENSE-NOTES.md` as the auditable boundary. | Accepted |
| [0008](0008-pyproject-and-uv-own-dependencies.md) | 2026-08-20 | pyproject and uv own environment and dependencies | Four disagreeing manifests: pyproject, 7 `requirements*.txt`, a `setup.py` that declared extras as mandatory, and 12 documented install variants. Deleted all but pyproject; `uv.lock` committed; machine-local `config/default.yml` untracked with a tracked example. | Accepted |
| [0009](0009-tas-is-broader-than-pyplecs-electrical-projection.md) | 2026-08-27 | TAS remains broader than the PyPLECS electrical projection | TAS is the simulator-agnostic complete design structure; PyPLECS stays portable by consuming only an explicit electrical projection through Circuit Model while preserving and diagnosing unsupported domains. | Accepted |
| [0010](0010-cache-record-identity-is-a-composite-topology-key.md) | 2026-08-28 | Cache Record identity is a composite topology key that never claims equality it cannot prove | The byte hash busted on every cosmetic edit and ignored the PLECS version. Four ids — topology, params, solver, environment — each conservative: unrecognised constructs degrade to bytes per construct, unknown environment disables caching. Supersedes the charting premise that the Circuit Model is the canonicalizer's input. | Accepted |
| [0011](0011-two-mcp-servers-two-trust-levels.md) | 2026-08-28 | The Simulation MCP Server is a second server, not a mode of the Documentation MCP Server | A docs server is safe to hand anyone; a server that starts PLECS is not. `pyplecs-mcp-sim` carries the Simulation Task lifecycle over stdio submit/poll with disjoint tool names; the eight docs tools stay frozen. | Accepted |
| [0012](0012-design-quantities-are-computed-on-demand.md) | 2026-08-28 | Design Quantities are computed on demand under a caller-declared Signal Map, never cached | Stress, efficiency and losses are a pure function of a Simulation Result plus a caller-declared Signal Map; storing them would need an analysis version in the Cache Key. Roles are declared, never inferred from names. | Accepted |
| [0013](0013-live-verification-is-opt-in-and-compares-design-quantities.md) | 2026-08-28 | Live verification is opt-in by marker and compares Design Quantities, never samples; it never gates a push | PLECS is licensed and host-bound, so live checks are selected by marker (`live_plecs`, `converter_acceptance`), probe availability, run under isolated config and never gate a push. Waveform samples are not stable identities: pass/fail rests on steady-state Design Quantities against a recorded reference plus analytic invariants; every run leaves an Evidence Bundle. | Accepted |
| [0014](0014-result-receipts-outlive-cache-records.md) | 2026-09-13 | Result Receipts outlive Cache Records | Cache lifecycle governs whether a waveform may be reused; receipt lifecycle preserves delivery history for durable traceability and Repeat-work Rate without retaining waveform payloads. | Accepted |
| [0015](0015-pyplecs-does-not-import-ltspice-schematics.md) | 2026-10-30 | PyPLECS does not import LTspice schematics; the merged LTspice export and reference check stay, frozen | The reverted `.asc` import needs auto-placement and wire routing, which is drawing work that competes with PLECS work for one maintainer. The merged `.asc` export and the LTspice reference check in the acceptance pack stay, frozen: fixes only, no new features. | Accepted |
| [0016](0016-agents-md-is-the-one-agent-instruction-file.md) | 2026-11-02 | `AGENTS.md` is the one agent-instruction file; `CLAUDE.md` imports it | A Codex copy of `CLAUDE.md` drifted within days: it lost a Decision Log row and pointed at paths that do not exist. One tool-neutral file, imported by `CLAUDE.md`, cannot drift. Supersedes the 2026-02-24 "Keep CLAUDE.md <50 lines" premise. | Accepted; Decision Log location superseded by [0017](0017-agents-md-is-a-router.md) |
| [0017](0017-agents-md-is-a-router.md) | 2026-12-23 | `AGENTS.md` is a router; the Decision Log is this table | The Decision Log and this index listed the same decisions, and every session loaded both the commands and the log. One table, and an entry file that only routes. Supersedes the Decision Log location in ADR-0016. | Accepted |

## Decisions without an ADR

These decisions are older than the ADR practice.

| Date | Decision | Rationale |
|---|---|---|
| 2026-02-24 | Align with agents_pool standard | Consistent hooks, CLAUDE.md, settings across all projects |
| 2026-02-24 | Local Python hooks (not bash) | Native Windows project; Python hooks are cross-platform |
| 2026-02-24 | Architecture details in docs/ | Keep CLAUDE.md <50 lines; link to detailed docs |
| 2026-02-24 | All doc filenames lowercase | URL-friendly mkdocs output; consistent across projects |
| 2026-02-24 | mkdocs gh-deploy to GitHub Pages | Public docs at tinix84.github.io/pyplecs |
| 2026-04-25 | Remove GitHub Actions CI | Single-maintainer project; pre-push hook covers lint + platform-independent tests; PLECS-dependent tests run manually on Windows. |
| 2026-04-25 | Vendor `pycircuitsim_core` ABCs at `pyplecs/_contracts/`, expose via `pyplecs.contracts` façade with PyPI passthrough | PyPLECS must work standalone (no transitive dep on `pycircuitsim-core`); umbrella PyCircuitSim ecosystem is auto-detected when present. Vendored copy stays forever; no exit clause. |
| 2026-04-25 | Move `articles/` under `docs/articles/` | Ship long-form posts via mkdocs to GitHub Pages instead of bloating repo root. |
| 2026-04-25 | Unify lint on ruff (drop black/flake8/mypy/isort) | Single tool covers format + lint + isort; one config in `pyproject.toml`. |
| 2026-04-27 | Add `plecs-expert` skill + `pyplecs-mcp` MCP server | Ground PLECS authoring help, netlist converter, and PlecsServer wrapper in docs.plexim.com via offline caveman-style reference. Closes #23. |

## Writing one

```markdown
# ADR-NNNN — <decision, as a statement>

- **Status**: Accepted
- **Date**: YYYY-MM-DD

## Context
What forced a choice. The constraints, and what breaks under the alternatives.

## Decision
What we chose, stated so a reader can apply it without reading Context.

## Consequences
What follows — including the costs accepted and what would have to change to
supersede this.
```

Add one row to the table above. The table is the Decision Log. It is an index;
the ADR file is the authority. Add the page to `nav` in `mkdocs.yml`.
