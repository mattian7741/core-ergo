# Core Ergo

Ergo execution subsystem: async-first worker runtime, envelope and logging contracts, and (in later iterations) gateway, SOR integration, and projection writers.

- **Specification:** [core-platform-spec](https://github.com/mattian7741/core-platform-spec) — Section 5 (Subsystems / Ergo), Section 10 (Coding Standards).
- **Shared contracts:** Envelope and logging schema are defined in [core-platform](https://github.com/mattian7741/core-platform) `contracts/`. This repo implements the Python side and provides the worker runtime used by all Ergo workers.

## Structure

- **`src/ergo/`** — Python package: envelope helpers, structured logging, correlation, async entrypoint template. Workers use this runtime and conform to the same contracts as the BFF (core-platform).

## Development

- Conforms to [core-platform-spec](https://github.com/mattian7741/core-platform-spec). mypy strict.
- Install: `pip install -e .` or `uv pip install -e .`
- Type-check: `mypy src/ergo`
- Run template: `python -m ergo.template_async_main`
