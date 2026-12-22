<!-- METARANG-7LANG-HEADER-START -->
<!-- METARANG-DOC-REV: 2026-12-21T07:35:00Z | MR-IDEA-RFC-001-BIRTH-REPO041-MFL -->
<div lang="zh-CN" itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / multiverse-foundation" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/multiverse-foundation" />
  <meta itemprop="programmingLanguage" content="Python, C99, TypeScript, C#, MFL" />
  <meta itemprop="license" content="https://www.gnu.org/licenses/agpl-3.0" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="zh-CN" />

![Audit Version](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![41-Repo Readiness](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![8 Operational Flows](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**官方语言 (7/7):** [English](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/README.md) · [فارسی](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/docs/i18n/README.fa.md) · [العربية](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/docs/i18n/README.ar.md) · [Русский](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/docs/i18n/README.ru.md) · [简体中文](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/docs/i18n/README.zh.md) · [Türkçe](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/docs/i18n/README.tr.md) · [日本語](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/docs/i18n/README.ja.md)

> **Architectural Role (ai-mcp-graph · REPO-041):** WORLD-OF-METARANG 41 仓库生态系统的 <1,000 行 MFL 微编译器、无状态实时存在引擎、四层通用 IoT 设备工具合成器与跨仓共性提取器。
</div>
<!-- METARANG-7LANG-HEADER-END -->

# WORLD-OF-METARANG / `multiverse-foundation` (`REPO-041`)

> **“持久化是次要的；基础架构决定一切。”**

## 1. 架构角色与 4D 治理分类
第 41 号仓库 (`REPO-041` · `PUBLIC` · `GNU AGPL-3.0-only`) 隶属 `ai-mcp-graph` 分支，依据 `IDEA-RFC-001` (`task-hub#126`) 与 `EP-MFL-CORE-00` (`task-hub#127`) 交付零重型依赖的 `<1,000 LOC` MFL 微编译器。

## 2. 系统架构与 MFL 语言理念
MFL 统一声明世界法则（`world`, `law`, `space`, `use`, `contract`, `device`）与实时存在信号（`!enter`, `!pulse`, `!shift`, `!leave`），内置无状态内存引擎与 `MFL1` + `CRC16` 二进制帧协议。

## 3. 四层通用 IoT 与元宇宙设备合成器 (`mflc synthesize`)
- **Tier 1 (`tier1-mcu-c99`)：** AVR/STM32/ESP32/nRF52 — 零 `malloc` 单头文件 `C99` 代理（`UART`/`CoAP`/`MQTT-SN`/`BLE`）。
- **Tier 2 (`tier2-gateway-edge`)：** ARM/MIPS/OpenWrt — 256 帧离线存储转发 `POSIX C99` 环形缓冲桥。
- **Tier 3 (`tier3-web-wasm-ts`)：** Web/Mobile/Wasm — 支持 `HTTP/3` → `WebSocket` → `HTTP/1.1` 自动降级的 `TypeScript` 客户端。
- **Tier 4 (`tier4-spatial-unity-mcp`)：** `Unity 6 C#` / `Quest 3` 绑定及 `ai-mcp-server` MCP JSON-RPC 工具定义。

## 4. 41 仓库跨仓共性提取与 `.mfl/` 分支包
`src/mflc/commonality_analyzer.py` 融合 `code-graph`、`shared-contracts` 与 `audit-engine` 输出标准 `.mfl/` 清单与瓶颈波次计划（默认 `--dry-run`）。

## 5. 本地验证命令
```bash
python3 -m compileall -q src scripts tests && pytest -v
PYTHONPATH=src python3 -m mflc validate examples/zero_gravity_station.mfl
```

## 6. 安全与零绕过 CI 门禁 (`ci-actions@v2`)
全面启用 `governance`、`auto-ci`、`security-gate`、`arbitration-gate`、`ai-spec-gate` 与 `post-merge-doc-sync`。

## 7. 10 大控制平面仓库协同 (`GPI = 100%`)
已完整接入全部 10 个核心治理仓库，支持动态 N 仓指标追踪。

## 8. 许可证与五大治理金库
采用 **`GNU AGPL-3.0-only`** 协议（见 [LICENSE](../../LICENSE)），并同步至 `audit-engine`、`code-graph`、`repo-topology`、`executive-specs` 与 `metarang-media`。

---

<!-- METARANG-GOV-GRAPH:START -->
## 实时治理、跨仓库拓扑与主表（Master Sheet）图谱

![GOV-STAGE-11](https://img.shields.io/badge/Governance-PR_%E2%86%92_main_(ci--actions%40v2)-10b981)

- **规范角色与架构层:** `multiverse-foundation` · `core` / `ai-agents-mcp` (`ci_profile: python`) — Declarative MFL compiler (<1000 LOC) & 4-tier IoT/MCU/Unity/MCP synthesizer | کامپایلر اعلانی MFL و سنتزگر ۴سطحی دستگاه‌های اینترنت اشیا و متاورس
- **GOV-STAGE-11 交付路径:** 标准受控 `PR -> main` 流程 (`dokploy_stage_enabled: false`)
- **治理控制平面仓库:** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [动态治理宪章 `v2.3.0`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)
- **上游提供方:** [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`shared-contracts`](https://github.com/WORLD-OF-METARANG/shared-contracts) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub)
- **下游消费方（`LOCKSTEP` 协同节点）:** [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`web-nextjs`](https://github.com/WORLD-OF-METARANG/web-nextjs)
- **已编目核心算法（`GOV-ALGO-10`）:** [`ALG-MFL-01`](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/src/mflc/engine.py#L27-L48) (encode_binary_frame) · [`ALG-MFL-02`](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/src/mflc/synthesizer.py#L119-L129) (_emit_tier2_gateway) · [`ALG-MFL-03`](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/src/mflc/parser.py#L89-L164) (parse_mfl) · [`ALG-MFL-04`](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/src/mflc/commonality_analyzer.py#L64-L119) (extract_repo_commonality) · [中央注册表](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json)
- **10 标签页主 Google Sheet 实时公开链接（Commenter 权限）:** [1. `Discussions_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [2. `Repo_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [3. `Issues_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [4. `Dashboard_Summary`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [5. `Repo_Readmes_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [6. `Org_Audit_Snapshots`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [7. `Contributors_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [8. `Forensic_Bugs_Tracker`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [9. `Historical_Tasks_Catalog`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [10. `Core_Algorithms_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->
