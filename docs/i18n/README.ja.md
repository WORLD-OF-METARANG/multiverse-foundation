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
