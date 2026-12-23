# Commands

The exact commands for this repository. Read this file before you build, test, lint or start a service.

`README.md` owns the install procedure, the extras and the usage examples. `pyproject.toml` owns the list of
console entry points.

## Environment

The checkout is in a OneDrive folder. OneDrive sets `site-packages` read-only, and then `uv sync` fails.

1. Set the environment path outside OneDrive, one time per shell.

   ```powershell
   $env:UV_PROJECT_ENVIRONMENT = "$HOME\.uv-envs\pyplecs"
   ```

   ```bash
   export UV_PROJECT_ENVIRONMENT=~/.uv-envs/pyplecs
   ```

2. Install the pinned dependencies.

   ```bash
   uv sync --extra dev
   ```

3. Find PLECS and write `config/default.yml`. Git does not track this file.

   ```bash
   uv run pyplecs-setup configure-plecs
   ```

## Lint

```bash
uv run ruff check .                                  # must be clean
uv run vulture pyplecs/ tests/ --min-confidence 90   # the push gate runs this too
```

## Test

```bash
uv run pytest                              # full suite: Windows, PLECS on port 1080
uv run pytest tests/test_cache.py          # one file
uv run pytest --cov=pyplecs tests/         # with coverage
uv run pytest -m live_plecs                # opt-in: needs a live PLECS (ADR-0013)
uv run pytest -m converter_acceptance      # opt-in: needs a SPICE export (ADR-0013)
```

This subset is platform-independent. The push gate runs it:

```bash
uv run pytest -q tests/test_installer.py tests/test_entrypoint.py tests/test_install_full.py tests/test_abc_contract.py tests/test_plecs_expert.py
```

[`change-map.md`](change-map.md) gives the test files for each code area.

## Push gate

`.githooks/pre-push` is the only gate that can block a push. There is no GitHub Actions CI.

1. Connect the hook one time per clone.

   ```bash
   git config core.hooksPath .githooks
   ```

2. Run the structure check alone when you change a document.

   ```bash
   uv run python .githooks/check_structure.py
   ```

The structure check reads the disk, not the git index. An ignored folder in `docs/` also fails the push.

A Claude Code `PostToolUse` hook starts after the command is complete. It cannot block a push. Do not put a gate there.
