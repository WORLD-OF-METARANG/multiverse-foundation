<!-- METARANG-7LANG-HEADER-START -->
<!-- METARANG-DOC-REV: 2026-12-21T07:35:00Z | MR-IDEA-RFC-001-BIRTH-REPO041-MFL -->
<div lang="ja-JP" itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / multiverse-foundation" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/multiverse-foundation" />
  <meta itemprop="programmingLanguage" content="Python, C99, TypeScript, C#, MFL" />
  <meta itemprop="license" content="https://www.gnu.org/licenses/agpl-3.0" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="ja-JP" />

![Audit Version](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![41-Repo Readiness](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![8 Operational Flows](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**公式言語 (7/7):** [English](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/README.md) · [فارسی](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/docs/i18n/README.fa.md) · [العربية](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/docs/i18n/README.ar.md) · [Русский](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/docs/i18n/README.ru.md) · [简体中文](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/docs/i18n/README.zh.md) · [Türkçe](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/docs/i18n/README.tr.md) · [日本語](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/docs/i18n/README.ja.md)

> **Architectural Role (ai-mcp-graph · REPO-041):** WORLD-OF-METARANG 41リポジトリエコシステム向けの1,000行未満MFLマイクロコンパイラ、ステートレスリアルタイムプレゼンスエンジン、4層汎用IoTデバイス合成器、および共通性抽出器。
</div>
<!-- METARANG-7LANG-HEADER-END -->

# WORLD-OF-METARANG / `multiverse-foundation` (`REPO-041`)

> **「永続性は副次的であり、基盤（Foundation）こそがすべてである。」**

## 1. アーキテクチャ役割と 4D ガバナンス分類
第41リポジトリ（`REPO-041`・`PUBLIC`・`GNU AGPL-3.0-only`）は `IDEA-RFC-001`（`task-hub#126`）および `EP-MFL-CORE-00`（`task-hub#127`）に基づき、重い外部依存のない `<1,000 LOC` MFL マイクロコンパイラを提供します。

## 2. システム構造と MFL 言語哲学
MFL は宣言的ワールド法則（`world`, `law`, `space`, `use`, `contract`, `device`）とライブプレゼンス信号（`!enter`, `!pulse`, `!shift`, `!leave`）、`MFL1` + `CRC16` バイナリフレームを統合します。

## 3. 4層汎用 IoT・マルチバース合成器 (`mflc synthesize`)
- **Tier 1 (`tier1-mcu-c99`):** AVR/STM32/ESP32/nRF52 — `malloc` 不使用の単一ヘッダ `C99` エージェント（`UART`/`CoAP`/`MQTT-SN`/`BLE`）。
- **Tier 2 (`tier2-gateway-edge`):** ARM/MIPS/OpenWrt — 256フレーム蓄積転送 `POSIX C99` リングバッファブリッジ。
- **Tier 3 (`tier3-web-wasm-ts`):** Web/Mobile/Wasm — `HTTP/3` → `WebSocket` → `HTTP/1.1` 自動フォールバック対応 `TypeScript` クライアント。
- **Tier 4 (`tier4-spatial-unity-mcp`):** `Unity 6 C#` / `Quest 3` および `ai-mcp-server` 用 MCP ツール定義。

## 4. 41リポジトリ共通性抽出と `.mfl/` ブランチバンドル
`src/mflc/commonality_analyzer.py` が `code-graph`・`shared-contracts`・`audit-engine` を解析し、安全な `--dry-run` で `.mfl/` バンドルを生成します。

## 5. ローカル検証コマンド
```bash
python3 -m compileall -q src scripts tests && pytest -v
PYTHONPATH=src python3 -m mflc validate examples/zero_gravity_station.mfl
```

## 6. セキュリティとゼロバイパス CI ゲート (`ci-actions@v2`)
`governance`、`auto-ci`、`security-gate`、`arbitration-gate`、`ai-spec-gate`、`post-merge-doc-sync` をすべて有効化しています。

## 7. 10コントロールプレーン統合 (`GPI = 100%`)
全10ガバナンスリポジトリへの登録・検証を完了しています。

## 8. ライセンスと5大ガバナンス金庫
**`GNU AGPL-3.0-only`**（[LICENSE](../../LICENSE)）の下で公開され、5大ガバナンス金庫と完全同期しています。

---

<!-- METARANG-GOV-GRAPH:START -->
## ライブ・ガバナンス、リポジトリ間トポロジー＆マスターシート・グラフ

![GOV-STAGE-11](https://img.shields.io/badge/Governance-PR_%E2%86%92_main_(ci--actions%40v2)-10b981)

- **標準ロールとアーキテクチャ層:** `multiverse-foundation` · `core` / `ai-agents-mcp` (`ci_profile: python`) — Declarative MFL compiler (<1000 LOC) & 4-tier IoT/MCU/Unity/MCP synthesizer | کامپایلر اعلانی MFL و سنتزگر ۴سطحی دستگاه‌های اینترنت اشیا و متاورس
- **GOV-STAGE-11 デリバリー経路:** 標準ガバナンス保護 `PR -> main` (`dokploy_stage_enabled: false`)
- **ガバナンス制御プレーン:** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [リビング憲法 `v2.3.0`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)
- **上流プロバイダー:** [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`shared-contracts`](https://github.com/WORLD-OF-METARANG/shared-contracts) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub)
- **下流コンシューマー（`LOCKSTEP` ピア）:** [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`web-nextjs`](https://github.com/WORLD-OF-METARANG/web-nextjs)
- **登録済みコアアルゴリズム（`GOV-ALGO-10`）:** [`ALG-MFL-01`](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/src/mflc/engine.py#L27-L48) (encode_binary_frame) · [`ALG-MFL-02`](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/src/mflc/synthesizer.py#L119-L129) (_emit_tier2_gateway) · [`ALG-MFL-03`](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/src/mflc/parser.py#L89-L164) (parse_mfl) · [`ALG-MFL-04`](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/src/mflc/commonality_analyzer.py#L64-L119) (extract_repo_commonality) · [中央レジストリ](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json)
- **ライブ 10 タブ Master Google Sheet（公開コメント権限ディープリンク）:** [1. `Discussions_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [2. `Repo_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [3. `Issues_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [4. `Dashboard_Summary`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [5. `Repo_Readmes_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [6. `Org_Audit_Snapshots`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [7. `Contributors_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [8. `Forensic_Bugs_Tracker`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [9. `Historical_Tasks_Catalog`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [10. `Core_Algorithms_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->
