# PyPLECS: router

PyPLECS is a Python framework that runs PLECS power electronics simulations. This file holds the hard rules and points
to the files that hold the rest ([ADR-0017](docs/adr/0017-agents-md-is-a-router.md)). It has a maximum of 60 lines.

## Hard rules

- **PyPLECS executes, the caller decides.** Optimization, surrogate models, adaptive search and component databases are out of scope ([ADR-0005](docs/adr/0005-pyplecs-is-a-thin-execution-engine.md)).
- **PyPLECS is standalone.** Never add `pycircuitsim-core` to the dependencies ([ADR-0003](docs/adr/0003-only-contracts-are-promotable-to-pycircuitsim-core.md)).
- **Do not merge the two model flavors**, `pyplecs.contracts.*` and `pyplecs.*` ([ADR-0006](docs/adr/0006-two-model-flavors-no-merge.md)).
- **The Cache Key never claims equality that it cannot prove** ([ADR-0010](docs/adr/0010-cache-record-identity-is-a-composite-topology-key.md)).
- **Optional dependencies degrade to `None`** in `pyplecs/__init__.py`. Callers must handle `None`.
- **`pyproject.toml` is the only place for a dependency** ([ADR-0008](docs/adr/0008-pyproject-and-uv-own-dependencies.md)).
- **The code is the only description of the code.** No tracked document describes structure or behavior ([ADR-0004](docs/adr/0004-code-is-the-only-architecture-truth.md)).
- **No environment in the checkout or in a worktree under OneDrive.** Set `UV_PROJECT_ENVIRONMENT` first ([commands](docs/agents/commands.md)).
- **Never push to `master`.** Use a branch and a PR. The `pre-push` hook is the only gate, because there is no CI.

## Where to go

| Task | Read first |
|---|---|
| Change code | [`docs/agents/change-map.md`](docs/agents/change-map.md): the ADRs, the tests and the prohibitions for each area |
| Build, test, lint or start a service | [`docs/agents/commands.md`](docs/agents/commands.md) |
| Name a concept in code, an issue or a test | [`CONTEXT.md`](CONTEXT.md), then [`docs/agents/domain.md`](docs/agents/domain.md) |
| Make or check a decision | [`docs/adr/README.md`](docs/adr/README.md): the Decision Log and the ADR template |
| Write, read or triage an issue | [`docs/agents/issue-tracker.md`](docs/agents/issue-tracker.md), [`docs/agents/triage-labels.md`](docs/agents/triage-labels.md) |
| Answer a question about PLECS | [`plecs-expert` skill](.claude/skills/plecs-expert/SKILL.md) |
| Update the vendored contracts | [`tools/SYNC_PYCIRCUITSIM_CORE.md`](tools/SYNC_PYCIRCUITSIM_CORE.md) |

## Where statements live

| Kind of statement | Owner |
|---|---|
| What a word means | [`CONTEXT.md`](CONTEXT.md) |
| Why we chose X over Y, and when | [`docs/adr/`](docs/adr/README.md) |
| The long-term outcome, with no status | [`docs/story-map.md`](docs/story-map.md) |
| What we found out | [`docs/research/`](docs/research/README.md) |
| What to build, and its status | GitHub issues, through `gh` |
| How to install and use it | [`README.md`](README.md), maximum 150 lines |
| What the code does | the code |
| How agents use this repository | `docs/agents/` |

`docs/` holds nothing else. The `pre-push` hook enforces that.

## How to work

1. Ask questions until the task is at least 90 % clear.
2. For a multi-step task, write the spec as a GitHub issue, then a plan, then execute with sonnet.
3. Keep a plan out of git, and never cite it. Remove `docs/superpowers/` before you push, because the hook rejects it.
4. After a change, run the tests from the change map and the lint.
5. For a new decision, write an ADR and add its row to [`docs/adr/README.md`](docs/adr/README.md).
