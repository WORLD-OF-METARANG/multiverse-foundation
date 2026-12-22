# GEMINI.md — Canonical AI Agent & Gemini CLI Context (`WORLD-OF-METARANG/multiverse-foundation` · `REPO-041`)

> **Audit Release:** `AUDIT-v2026.12.19-R3` · **Governance Charter:** `IDEA-RFC-001` (`MR-IDEA-RFC-001-BIRTH-REPO041-MFL`)
> **4D Taxonomy:** `REPO-041` · `ai-mcp-graph` · `Edge-Worker` / `Compiler-IoT-Mesh` · `Tier-1-Mission-Critical` · License `AGPL-3.0-only`

## 1. Repository Role, Stack & Cross-Repo Topology
- **Repository:** `WORLD-OF-METARANG/multiverse-foundation` (`REPO-041`)
- **Primary Stack:** Pure Python 3.12 stdlib (`src/mflc/`, `<1,000 LOC` core), JSON Schema 2020-12, synthesized C99 / POSIX C99 / TypeScript / Unity 6 C# / MCP JSON targets
- **Core Capabilities:**
  1. Declarative `.mfl` Parser & IR Validator (`src/mflc/parser.py`)
  2. Stateless In-Memory Presence Micro-Engine & `MFL1` CRC16 Binary Wire Framing (`src/mflc/engine.py`)
  3. 4-Tier Universal IoT & Multiverse Device Tool Synthesizer (`src/mflc/synthesizer.py`)
  4. 41-Repo Cross-Repository Commonality Extractor (`src/mflc/commonality_analyzer.py`) & Dry-Run Branch Sync (`scripts/sync_mfl_branches.py`)
- **Atomic-Lock Peers:** `task-hub`, `ci-actions`, `audit-engine`, `executive-specs`, `repo-topology`, `github-bale-router`, `code-graph`, `ai-mcp-server`, `metarang-media`, `.github`, `shared-contracts`, `shared-sdk`

## 2. Mandatory Verification & Governance Workflow
- **No Direct Main Commits:** Every change requires an approved `WORLD-OF-METARANG/task-hub` `Task-UID`, DCO sign-off (`git commit -s`), valid `Citizen-ID`, and `Refs`/`Closes WORLD-OF-METARANG/task-hub#<issue>`.
- **Mandatory Local Verification Commands:**
  ```bash
  python3 -m compileall -q src scripts tests
  pytest -v
  PYTHONPATH=src python3 -m mflc validate examples/zero_gravity_station.mfl
  ```
- **Zero-Override Invariants:** Enforce strict `LF` line endings, 40-char Commit SHA pinning for all third-party GitHub Actions, sequential AI queueing (`ai-spec-gate.needs: [governance, security-gate]`), SHA-256 digests (`hashlib.sha256`), zero committed `.pyc` artifacts, and zero inline SAST or secret-scanner bypass annotations.
- **7-Language Parity & Task Handoff:** Keep root `README.md` synchronized with `docs/i18n/README.{fa,ar,ru,zh,tr,ja}.md` (`dir="rtl"` for `fa`/`ar`) and document deliverables in bilingual `docs/tasks/<TASK-UID>/README.md`.

## 3. Autonomous Gemini CLI & MCP Tooling
- Inspect `code-graph/snapshots/repos/multiverse-foundation.symbols.json` and call `get_repo_evidence_pack("multiverse-foundation")` on `audit-engine/mcp/polyrepo-stdio-server.mjs` or `mfl_synthesize_iot_device_tool` on `ai-mcp-server` (`/mcp/dev`) before changing MFL grammar, IR schemas, or 4-tier codegen targets.

---

<!-- METARANG-GOV-GRAPH:START -->
## Live Governance Graph & Agent Preflight (`v2.3.0`)
- **Preflight CLI:** `python3 ../task-hub/scripts/metarang_preflight.py --repos multiverse-foundation --format markdown --live-leases`
- **Edge MCP Tool:** `metarang_get_live_governance_context({ "repos": ["multiverse-foundation"] })`
- **Living Constitution:** [`governance-constitution.json`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json) (`v2.3.0` · `AE-MOD-01`, `AE-HC-02`, `GOV-STAGE-11`, `GOV-RCA-12`)
- **GOV-STAGE-11 Branch Rule:** Non-Dokploy repository (`dokploy_stage_enabled: false`): open DCO-signed PRs directly against `main` with `ci-actions@v2` gates.
- **Upstream Providers:** `audit-engine`, `ci-actions`, `code-graph`, `shared-contracts`, `task-hub` · **Downstream `LOCKSTEP` Consumers:** `ai-mcp-server`, `web-nextjs`
- **Cataloged `ALG-*` Guards (`CG-ALGO-01`):** `ALG-MFL-01`, `ALG-MFL-02`, `ALG-MFL-03`, `ALG-MFL-04` ([registry](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json))
- **Local Verification Commands:** `pytest -v tests/`
- **Master Google Sheet (10 Live Commenter Tabs):** [Discussions_Queue](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [Repo_Registry](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [Issues_Queue](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [Dashboard_Summary](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [Repo_Readmes_Master](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [Org_Audit_Snapshots](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [Contributors_Master](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [Forensic_Bugs_Tracker](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [Historical_Tasks_Catalog](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [Core_Algorithms_Registry](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->
