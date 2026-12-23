# Change map

What to read and what to test before you change a code area. Find the row, open only the ADRs in that row, and run
the tests in that row.

This file is an index. It does not describe what the code does ([ADR-0004](../adr/0004-code-is-the-only-architecture-truth.md)).
If a row and an ADR disagree, the ADR is correct.

| You change | Read first | Run | Do not |
|---|---|---|---|
| `pyplecs/pyplecs.py` | [0006](../adr/0006-two-model-flavors-no-merge.md) | `tests/test_plecs_server_passthrough.py` `tests/test_plecs_server_refactored.py` `tests/test_plecs_server_robustness.py` `tests/test_abc_contract.py` | |
| `pyplecs/contracts.py` `pyplecs/_contracts/` | [0003](../adr/0003-only-contracts-are-promotable-to-pycircuitsim-core.md) [0006](../adr/0006-two-model-flavors-no-merge.md) and `tools/SYNC_PYCIRCUITSIM_CORE.md` | `tests/test_abc_contract.py` | Edit the vendored copy by hand. Add `pycircuitsim-core` as a dependency. |
| `pyplecs/core/models.py` | [0006](../adr/0006-two-model-flavors-no-merge.md) | `tests/test_refactored.py` `tests/test_transport_payload.py` `tests/test_abc_contract.py` | Merge the two model flavors. |
| `pyplecs/orchestration/` | [0005](../adr/0005-pyplecs-is-a-thin-execution-engine.md) [0014](../adr/0014-result-receipts-outlive-cache-records.md) | `tests/test_orchestrator_batch.py` `tests/test_live_plecs_adapter.py` `tests/test_refactored.py` `tests/test_parametric_study.py` | Select the next parameter vector from earlier results. |
| `pyplecs/studies/` | [0005](../adr/0005-pyplecs-is-a-thin-execution-engine.md) | `tests/test_parametric_study.py` `tests/test_tas_service.py` | Add an adaptive search. |
| `pyplecs/cache/` | [0010](../adr/0010-cache-record-identity-is-a-composite-topology-key.md) [0002](../adr/0002-cache-record-identity-is-owned-by-the-topology-key-map.md) [0014](../adr/0014-result-receipts-outlive-cache-records.md) | `tests/test_cache.py` `tests/test_cache_identity.py` `tests/test_orchestrator_batch.py` | Loosen the degrade path. Extend the keep and drop tables instead. |
| `pyplecs/converter/` | [0001](../adr/0001-circuit-model-is-the-single-interchange-seam.md) [0015](../adr/0015-pyplecs-does-not-import-ltspice-schematics.md) | `tests/test_converter.py` `tests/test_cache_identity.py` `tests/test_tas_compiler.py` | Bypass the Circuit Model. Add an LTspice feature. |
| `pyplecs/tas/` | [0009](../adr/0009-tas-is-broader-than-pyplecs-electrical-projection.md) [0001](../adr/0001-circuit-model-is-the-single-interchange-seam.md) | `tests/test_tas_compiler.py` `tests/test_tas_service.py` `tests/test_tas_api.py` `tests/test_tas_public.py` | Drop unsupported TAS content without a diagnostic. |
| `pyplecs/quantities.py` | [0012](../adr/0012-design-quantities-are-computed-on-demand.md) | `tests/test_quantities.py` `tests/test_quantities_api.py` | Store a Design Quantity. Infer a role from a signal name. |
| `pyplecs/normalization.py` | [0011](../adr/0011-two-mcp-servers-two-trust-levels.md) | `tests/test_normalization.py` `tests/test_transport_payload.py` | Add a result shape for one transport only. |
| `pyplecs/api/` | [0011](../adr/0011-two-mcp-servers-two-trust-levels.md) [0012](../adr/0012-design-quantities-are-computed-on-demand.md) | `tests/test_transport_payload.py` `tests/test_quantities_api.py` `tests/test_tas_api.py` `tests/test_converter.py` | |
| `pyplecs/mcp/` | [0011](../adr/0011-two-mcp-servers-two-trust-levels.md) [0007](../adr/0007-verbatim-tables-rewritten-prose.md) | `tests/test_mcp_catalogue.py` `tests/test_mcp_simulation.py` `tests/test_plecs_expert.py` | Change the eight documentation tools. Let the documentation server start PLECS. |
| `pyplecs/webgui/` | | `tests/test_webgui.py` | |
| `pyplecs/config.py` `pyplecs/cli/` | [0008](../adr/0008-pyproject-and-uv-own-dependencies.md) | `tests/test_config.py` `tests/test_installer.py` `tests/test_install_full.py` `tests/test_entrypoint.py` | Track the machine-local configuration file. |
| `pyplecs/__init__.py` | [0004](../adr/0004-code-is-the-only-architecture-truth.md) [0006](../adr/0006-two-model-flavors-no-merge.md) | `tests/test_tas_public.py` `tests/test_entrypoint.py` `tests/test_abc_contract.py` | Import an optional dependency without a guard. |
| `pyplecs/logging/` | [0006](../adr/0006-two-model-flavors-no-merge.md) | `tests/test_config.py` `tests/test_abc_contract.py` | |
| `pyplecs/plecs_components.py` | | `tests/test_plecs_expert.py` | |
| `pyplecs/optimizer/` | [0005](../adr/0005-pyplecs-is-a-thin-execution-engine.md) | | Build it. It is a placeholder on purpose. |
| `.claude/skills/plecs-expert/` | [0007](../adr/0007-verbatim-tables-rewritten-prose.md) and `.claude/skills/plecs-expert/tools/REFRESH.md` | `tests/test_plecs_expert.py` | Copy PLECS prose into the repository. |
| `tests/verification/` `tests/evidence/` | [0013](../adr/0013-live-verification-is-opt-in-and-compares-design-quantities.md) | `tests/test_verification_harness.py` | Compare waveform samples. Put a live check in the push gate. |
| `pyproject.toml` | [0008](../adr/0008-pyproject-and-uv-own-dependencies.md) | `tests/test_installer.py` `tests/test_install_full.py` `tests/test_entrypoint.py` | Declare a dependency in a different file. |
| `docs/` `AGENTS.md` | [0004](../adr/0004-code-is-the-only-architecture-truth.md) [0017](../adr/0017-agents-md-is-a-router.md) | `.githooks/check_structure.py` | Describe what the code does. |

A change to the wrapper, the orchestration or a transport also needs the opt-in live checks
([commands.md](commands.md)).

## Consumers outside the repository

No file in this tree names these consumers. A rename breaks them without a failed test.

- The `plecs-study` agent skill imports `PlecsServer` from `pyplecs/pyplecs.py`. It also imports the public functions
  in `pyplecs/quantities.py` and `pyplecs/normalization.py`.
