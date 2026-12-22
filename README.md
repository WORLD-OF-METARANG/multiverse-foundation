<!-- METARANG-7LANG-HEADER-START -->
<!-- METARANG-DOC-REV: 2026-12-21T07:35:00Z | MR-IDEA-RFC-001-BIRTH-REPO041-MFL -->
<div lang="en-US" itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / multiverse-foundation" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/multiverse-foundation" />
  <meta itemprop="programmingLanguage" content="Python, C99, TypeScript, C#, MFL" />
  <meta itemprop="license" content="https://www.gnu.org/licenses/agpl-3.0" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="en-US" />

![Audit Version](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![41-Repo Readiness](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![8 Operational Flows](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**Official Languages (7/7):** [English](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/README.md) · [فارسی](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/docs/i18n/README.fa.md) · [العربية](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/docs/i18n/README.ar.md) · [Русский](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/docs/i18n/README.ru.md) · [简体中文](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/docs/i18n/README.zh.md) · [Türkçe](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/docs/i18n/README.tr.md) · [日本語](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/docs/i18n/README.ja.md)

> **Architectural Role (ai-mcp-graph · REPO-041):** Core <1,000 LOC MFL micro-compiler, stateless real-time presence engine, 4-tier universal IoT device synthesizer, and 41-repo commonality extractor for the WORLD-OF-METARANG open-source ecosystem.
</div>
<!-- METARANG-7LANG-HEADER-END -->

# WORLD-OF-METARANG / `multiverse-foundation` (`REPO-041`)

> **"Persistence is secondary; the Foundation is everything."**

Official `<1,000 LOC` **MFL (Multiverse Foundation Language) Micro-Compiler**, stateless real-time presence engine (`!enter`, `!pulse`, `!shift`, `!leave`), **4-Tier Universal IoT Device Tool Synthesizer**, and **41-Repository Cross-Repo Commonality Extractor** for the open-source **WORLD-OF-METARANG** ecosystem (`GNU AGPL-3.0-only`).

---

## 1. Architectural Role & 4D Governance Taxonomy

| Governance Dimension | Verified Value | Evidence Source |
| :--- | :--- | :--- |
| **Repository ID & Slug** | `REPO-041` · `WORLD-OF-METARANG/multiverse-foundation` | `task-hub/schema/repo-registry.json` |
| **Science Branch** | `ai-mcp-graph` (`AI & MCP`, `stage-01-idea-rfc`) | `executive-specs/architecture/org-40-taxonomy.json` |
| **Execution Plane** | `compiler-edge-iot-mesh` (Pure Python 3.12 stdlib, zero heavy deps) | `metarang.dna.json` |
| **Criticality & License** | `Tier-1-Mission-Critical` · `GNU AGPL-3.0-only` · `PUBLIC` | `LICENSE` |
| **Core Compiler Footprint** | `<1,000 LOC` (`src/mflc/`) · 4 Device Synthesis Tiers | `tests/test_mflc_core.py` |
| **Governance Charter** | `IDEA-RFC-001` (`MR-IDEA-RFC-001-BIRTH-REPO041-MFL`) · `EP-MFL-CORE-00` | `task-hub#126`, `task-hub#127` |

---

## 2. System Architecture & MFL Language Philosophy

```mermaid
flowchart LR
  MFL[".mfl World & !Signals"] --> PARSER["mflc.parser
(IR + SHA-256)"]
  PARSER --> ENGINE["mflc.engine
(Stateless Presence + MFL1 CRC16)"]
  PARSER --> SYNTH["mflc.synthesizer
(4-Tier Universal Device Codegen)"]
  SYNTH --> T1["Tier 1: Zero-malloc C99
(AVR/STM32/ESP32/nRF52)"]
  SYNTH --> T2["Tier 2: POSIX Ring-Buffer
(ARM/MIPS/OpenWrt)"]
  SYNTH --> T3["Tier 3: Wasm/TS Client
(HTTP/3 -> WS -> HTTP/1.1)"]
  SYNTH --> T4["Tier 4: Unity 6 C# & MCP
(Quest 3 + ai-mcp-server)"]
  MESH["41-Repo Mesh
(code-graph + audit-engine)"] --> EXT["mflc.commonality_analyzer
(.mfl/ Branch Bundles)"]
```

MFL (`Multiverse Foundation Language`) unifies declarative world laws (`world`, `law`, `space`, `use`, `contract`, `device`) and live stateless presence commands (`!enter`, `!pulse`, `!shift`, `!leave`). Worlds materialize in memory upon entry and cleanly evaporate when the final participant departs.

---

## 3. 4-Tier Universal IoT & Multiverse Device Tool Synthesizer

| Tier | Profile ID | Target Hardware / Runtime | Synthesized Output & Guarantee |
| :---: | :--- | :--- | :--- |
| **Tier 1** | `tier1-mcu-c99` | AVR 8-bit, STM32, ESP8266/ESP32, nRF52 | Single-header zero-`malloc` C99 agent (`mfl_agent_<world>.h`), `MFL1` + CRC16 over `UART`/`CoAP`/`MQTT-SN`/`BLE`. |
| **Tier 2** | `tier2-gateway-edge` | ARMv6/v7, MIPS, legacy Linux, OpenWrt | Dependency-free POSIX C99 store-and-forward offline ring-buffer bridge (`256` frames) + JSON spec. |
| **Tier 3** | `tier3-web-wasm-ts` | Legacy/modern mobile, kiosk, browser Wasm | Portable TypeScript/Wasm client with automatic `HTTP/3` -> `WebSocket` -> `HTTP/1.1` downgrade. |
| **Tier 4** | `tier4-spatial-unity-mcp` | Unity 6 C# / Quest 3 XR & `ai-mcp-server` | Strongly typed C# presence structs (`WorldOfMetaRang.Mfl`) + MCP JSON-RPC tool definitions. |

---

## 4. Cross-Repository Commonality Extractor & `.mfl/` Branch Specification

`src/mflc/commonality_analyzer.py` inspects `code-graph/snapshots/repos/*.symbols.json`, `shared-contracts`, and `audit-engine/catalog/**/technical-analysis.json` to emit standardized `.mfl/` branch bundles:
- `.mfl/manifest.mfl` — Declarative MFL world descriptor for each repository.
- `.mfl/commonalities/shared-structures.json` — Exported symbols, atomic-lock peers, and SHA-256 manifest digest.
- `.mfl/audit-bottlenecks.json` — Deterministic audit-bottleneck priority score (`0–100`) feeding `EP-MFL-CORE-00`.
- `.mfl/slices/wave-plan.json` — Staged Quadratic (`2 -> 4 -> 16 -> Convergence`) cascade plan (`auto_spawn_enabled: false` by default).

---

## 5. Quickstart & Local Verification Commands

```bash
python3 -m compileall -q src scripts tests
pytest -v
PYTHONPATH=src python3 -m mflc validate examples/zero_gravity_station.mfl
PYTHONPATH=src python3 -m mflc synthesize examples/zero_gravity_station.mfl --device-profile tier1-mcu-c99 --target-mcu esp32
python3 scripts/sync_mfl_branches.py --dry-run
```

---

## 6. Security, Zero-Override CI Gates & Controlled Rollout Guardrails

- **Unified CI Caller (`.github/workflows/metarang-core.yml`):** Enforces `governance`, `auto-ci`, `domain-pr-gates`, `security-gate`, `arbitration-gate`, `ai-spec-gate` (`needs: [governance, security-gate]`), `post-merge-doc-sync`, and `semantic-release` via `WORLD-OF-METARANG/ci-actions@v2`.
- **Zero-Override Policy:** Strict LF line endings, SHA-256 digests (`hashlib.sha256`), zero `malloc` in Tier-1 generated C99, zero inline scanner bypasses, and dry-run default on `scripts/sync_mfl_branches.py`.

---

## 7. Governance Workflow & 10-Control-Plane Mesh Participation

Every PR must reference an active `WORLD-OF-METARANG/task-hub` `Task-UID`, declare a valid `Citizen-ID`, check DCO/AGPL-3.0 boxes, and sign commits with `git commit -s`. `REPO-041` is synchronized across all 10 Control-Plane governance repositories (`task-hub`, `ci-actions`, `audit-engine`, `executive-specs`, `repo-topology`, `github-bale-router`, `code-graph`, `ai-mcp-server`, `metarang-media`, `.github`).

---

## 8. License & Synchronized Governance Vaults

Licensed under **`GNU AFFERO GENERAL PUBLIC LICENSE Version 3, 19 November 2007` (`AGPL-3.0-only`)** — see [LICENSE](./LICENSE).

| Vault | Repository | Canonical Artifact Path |
| :---: | :--- | :--- |
| **1** | `WORLD-OF-METARANG/audit-engine` | `catalog/ai-mcp-graph/multiverse-foundation/FORENSIC_DOSSIER.md` & `technical-analysis.json` |
| **2** | `WORLD-OF-METARANG/code-graph` | `snapshots/repos/multiverse-foundation.symbols.json` |
| **3** | `WORLD-OF-METARANG/repo-topology` | `topology/agents-guides/multiverse-foundation.GEMINI.md` |
| **4** | `WORLD-OF-METARANG/executive-specs` | `architecture/dossiers/ai-mcp-graph/multiverse-foundation-charter.md` |
| **5** | `WORLD-OF-METARANG/metarang-media` | `geo-dossiers/multiverse-foundation.md` & `llms.txt` |

---

<!-- METARANG-GOV-GRAPH:START -->
## Live Governance, Cross-Repo Topology & Master Sheet Graph

![GOV-STAGE-11](https://img.shields.io/badge/Governance-PR_%E2%86%92_main_(ci--actions%40v2)-10b981)

- **Canonical Role & Layer:** `multiverse-foundation` · `core` / `ai-agents-mcp` (`ci_profile: python`) — Declarative MFL compiler (<1000 LOC) & 4-tier IoT/MCU/Unity/MCP synthesizer | کامپایلر اعلانی MFL و سنتزگر ۴سطحی دستگاه‌های اینترنت اشیا و متاورس
- **GOV-STAGE-11 Delivery Route:** Direct governance-gated `PR -> main` (`dokploy_stage_enabled: false`)
- **Governance Control Plane:** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [Living Constitution `v2.3.0`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)
- **Upstream Providers:** [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`shared-contracts`](https://github.com/WORLD-OF-METARANG/shared-contracts) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub)
- **Downstream Consumers (`LOCKSTEP` Peers):** [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`web-nextjs`](https://github.com/WORLD-OF-METARANG/web-nextjs)
- **Cataloged Core Algorithms (`GOV-ALGO-10`):** [`ALG-MFL-01`](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/src/mflc/engine.py#L27-L48) (encode_binary_frame) · [`ALG-MFL-02`](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/src/mflc/synthesizer.py#L119-L129) (_emit_tier2_gateway) · [`ALG-MFL-03`](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/src/mflc/parser.py#L89-L164) (parse_mfl) · [`ALG-MFL-04`](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/src/mflc/commonality_analyzer.py#L64-L119) (extract_repo_commonality) · [Central Registry](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json)
- **Live 10-Tab Master Google Sheet (Public Commenter Deep-Links):** [1. `Discussions_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [2. `Repo_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [3. `Issues_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [4. `Dashboard_Summary`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [5. `Repo_Readmes_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [6. `Org_Audit_Snapshots`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [7. `Contributors_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [8. `Forensic_Bugs_Tracker`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [9. `Historical_Tasks_Catalog`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [10. `Core_Algorithms_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->
