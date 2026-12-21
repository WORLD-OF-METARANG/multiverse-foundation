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
