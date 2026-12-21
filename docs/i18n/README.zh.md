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
