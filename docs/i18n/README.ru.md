<!-- METARANG-7LANG-HEADER-START -->
<!-- METARANG-DOC-REV: 2026-12-21T07:35:00Z | MR-IDEA-RFC-001-BIRTH-REPO041-MFL -->
<div lang="ru-RU" itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / multiverse-foundation" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/multiverse-foundation" />
  <meta itemprop="programmingLanguage" content="Python, C99, TypeScript, C#, MFL" />
  <meta itemprop="license" content="https://www.gnu.org/licenses/agpl-3.0" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="ru-RU" />

![Audit Version](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![41-Repo Readiness](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![8 Operational Flows](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**Официальные языки (7/7):** [English](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/README.md) · [فارسی](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/docs/i18n/README.fa.md) · [العربية](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/docs/i18n/README.ar.md) · [Русский](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/docs/i18n/README.ru.md) · [简体中文](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/docs/i18n/README.zh.md) · [Türkçe](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/docs/i18n/README.tr.md) · [日本語](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/docs/i18n/README.ja.md)

> **Architectural Role (ai-mcp-graph · REPO-041):** Микрокомпилятор MFL (<1000 строк), движок мгновенного присутствия без состояния, 4-уровневый синтезатор IoT-инструментов и экстрактор общностей для 41 репозитория WORLD-OF-METARANG.
</div>
<!-- METARANG-7LANG-HEADER-END -->

# WORLD-OF-METARANG / `multiverse-foundation` (`REPO-041`)

> **«Персистентность вторична; фундамент — это всё.»**

## 1. Архитектурная роль и 4D-таксономия
Репозиторий №41 (`REPO-041` · `PUBLIC` · `GNU AGPL-3.0-only`) в ветви `ai-mcp-graph` реализует микрокомпилятор **MFL** (`<1,000 LOC`, без тяжёлых зависимостей) в рамках `IDEA-RFC-001` (`task-hub#126`) и `EP-MFL-CORE-00` (`task-hub#127`).

## 2. Архитектура и философия языка MFL
MFL объединяет декларативное описание миров (`world`, `law`, `space`, `use`, `contract`, `device`) и живые сигналы присутствия (`!enter`, `!pulse`, `!shift`, `!leave`) с бинарным форматом `MFL1` + `CRC16`.

## 3. 4-уровневый синтезатор IoT-инструментов (`mflc synthesize`)
- **Уровень 1 (`tier1-mcu-c99`):** AVR/STM32/ESP32/nRF52 — однофайловый `C99` без `malloc` (`UART`/`CoAP`/`MQTT-SN`/`BLE`).
- **Уровень 2 (`tier2-gateway-edge`):** ARM/MIPS/OpenWrt — кольцевой буфер `POSIX C99` (256 кадров) для автономной доставки.
- **Уровень 3 (`tier3-web-wasm-ts`):** Web/Mobile/Wasm — клиент `TypeScript` с деградацией `HTTP/3` → `WebSocket` → `HTTP/1.1`.
- **Уровень 4 (`tier4-spatial-unity-mcp`):** `Unity 6 C#` / `Quest 3` и схемы инструментов `ai-mcp-server`.

## 4. Экстрактор общностей для 41 репозитория (`.mfl/`)
`src/mflc/commonality_analyzer.py` формирует стандартизированные пакеты `.mfl/` на базе `code-graph`, `shared-contracts` и `audit-engine` с безопасным режимом `--dry-run`.

## 5. Локальная проверка
```bash
python3 -m compileall -q src scripts tests && pytest -v
PYTHONPATH=src python3 -m mflc validate examples/zero_gravity_station.mfl
```

## 6. Безопасность и CI-ворота (`ci-actions@v2`)
Активированы `governance`, `auto-ci`, `security-gate`, `arbitration-gate`, `ai-spec-gate` и `post-merge-doc-sync`.

## 7. Интеграция с 10 репозиториями плоскости управления (`GPI = 100%`)
Полная регистрация во всех 10 управляющих репозиториях `WORLD-OF-METARANG`.

## 8. Лицензия и 5 хранилищ доказательств
Лицензия **`GNU AGPL-3.0-only`** ([LICENSE](../../LICENSE)); артефакты синхронизированы с `audit-engine`, `code-graph`, `repo-topology`, `executive-specs` и `metarang-media`.
