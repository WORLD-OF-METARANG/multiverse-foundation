# AI Agent Engineering Guide — `WORLD-OF-METARANG/multiverse-foundation`

This repository (`REPO-041`) is part of the 41-repository **WORLD-OF-METARANG** hyperscale open-source mesh (`100M+` concurrent user architecture). Machine-readable metadata resides in `metarang.dna.json`.

## 1. Architectural Identity & Criticality
- **Layer / Group:** `core` / `AI & MCP` (`ai-mcp-graph`)
- **Criticality Tier:** `tier-1-core-runtime` (`AGPL-3.0-only`)
- **Deployment Plane:** `compiler-edge-iot-mesh` (`<1,000 LOC` `mflc` core, zero heavy external dependencies)

## 2. Pre-Merge Atomic Refactor Guards
- **Atomic Lock Peers:** `task-hub`, `ci-actions`, `audit-engine`, `executive-specs`, `repo-topology`, `github-bale-router`, `code-graph`, `ai-mcp-server`, `metarang-media`, `.github`, `shared-contracts`, `shared-sdk`
- **Hard Invariants:**
  1. Keep `src/mflc/` strictly `<1,000 LOC` with zero heavy external runtime dependencies.
  2. Preserve stateless presence semantics (`!enter`, `!pulse`, `!shift`, `!leave` with ephemeral world evaporation).
  3. Maintain all 4 IoT/Multiverse device synthesizer tiers (zero-`malloc` C99 MCU, POSIX OpenWrt ring-buffer, Wasm/TS downgrade, Unity 6 C# + MCP JSON).
  4. Never trigger mass branch pushes across 39+ repos without explicit Architect wave approval (`scripts/sync_mfl_branches.py --dry-run` default).

## 3. Mandatory Verification Commands
- `python3 -m compileall -q src scripts tests`
- `pytest -v`
