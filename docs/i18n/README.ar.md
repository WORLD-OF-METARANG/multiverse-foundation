<!-- METARANG-7LANG-HEADER-START -->
<!-- METARANG-DOC-REV: 2026-12-21T07:35:00Z | MR-IDEA-RFC-001-BIRTH-REPO041-MFL -->
<div dir="rtl" lang="ar-SA" itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / multiverse-foundation" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/multiverse-foundation" />
  <meta itemprop="programmingLanguage" content="Python, C99, TypeScript, C#, MFL" />
  <meta itemprop="license" content="https://www.gnu.org/licenses/agpl-3.0" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="ar-SA" />

![Audit Version](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![41-Repo Readiness](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![8 Operational Flows](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**اللغات الرسمية (7/7):** [English](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/README.md) · [فارسی](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/docs/i18n/README.fa.md) · [العربية](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/docs/i18n/README.ar.md) · [Русский](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/docs/i18n/README.ru.md) · [简体中文](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/docs/i18n/README.zh.md) · [Türkçe](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/docs/i18n/README.tr.md) · [日本語](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/docs/i18n/README.ja.md)

> **Architectural Role (ai-mcp-graph · REPO-041):** مترجم MFL المصغّر (<1000 سطر)، محرك الحضور اللحظي عديم الحالة، ومولّد أدوات إنترنت الأشياء رباعي الطبقات ومستخرج القواسم المشتركة لـ 41 مستودعاً في WORLD-OF-METARANG.
</div>
<!-- METARANG-7LANG-HEADER-END -->
<div dir="rtl" lang="ar-SA">

# WORLD-OF-METARANG / `multiverse-foundation` (`REPO-041`)

> **«الاستمرارية ثانوية؛ الأساس هو كل شيء.»**

## 1. الدور المعماري والتصنيف الحوكمي رباعي الأبعاد
المستودع رقم 41 (`REPO-041` · `PUBLIC` · `GNU AGPL-3.0-only`) ضمن فرع `ai-mcp-graph` يوفّر مترجم لغة **MFL** المصغّر بأقل من 1,000 سطر برمجي دون تبعيات خارجية ثقيلة، ميثاق `IDEA-RFC-001` (`task-hub#126`) والملحمة المركزية `EP-MFL-CORE-00` (`task-hub#127`).

## 2. البنية المعمارية وفلسفة لغة MFL
توحد لغة `MFL` تعريف قوانين العوالم (`world`, `law`, `space`, `use`, `contract`, `device`) وإشارات الحضور المباشر (`!enter`, `!pulse`, `!shift`, `!leave`) مع محرك ذاكرة عديم الحالة وإطارات ثنائية `MFL1` محمية بـ `CRC16`.

## 3. مولّد أدوات الأجهزة رباعي الطبقات (`mflc synthesize`)
- **الطبقة 1 (`tier1-mcu-c99`):** متحكمات AVR/STM32/ESP32/nRF52 — ملف رأس `C99` بدون `malloc` عبر `UART`/`CoAP`/`MQTT-SN`/`BLE`.
- **الطبقة 2 (`tier2-gateway-edge`):** بوابات ARM/MIPS/OpenWrt — جسر تخزين وإعادة توجيه حلقي `POSIX C99` بسعة 256 إطاراً.
- **الطبقة 3 (`tier3-web-wasm-ts`):** عملاء الويب والموبايل — `TypeScript`/`Wasm` مع التدرج التلقائي `HTTP/3` ← `WebSocket` ← `HTTP/1.1`.
- **الطبقة 4 (`tier4-spatial-unity-mcp`):** عملاء `Unity 6 C#` / `Quest 3` وتعريفات أدوات `ai-mcp-server`.

## 4. مستخرج القواسم المشتركة لـ 41 مستودعاً وحزم `.mfl/`
يحلل `src/mflc/commonality_analyzer.py` لقطات `code-graph` و`shared-contracts` و`audit-engine` لإصدار حزم `.mfl/` القياسية مع تشغيل آمن افتراضي `--dry-run`.

## 5. التحقق المحلي السريع
```bash
python3 -m compileall -q src scripts tests && pytest -v
PYTHONPATH=src python3 -m mflc validate examples/zero_gravity_station.mfl
```

## 6. بوابات الأمان والتحكيم (`ci-actions@v2`)
يدعم `governance` و`auto-ci` و`security-gate` و`arbitration-gate` و`ai-spec-gate` و`post-merge-doc-sync` مع نهايات أسطر `LF` وبصمات `SHA-256`.

## 7. التكامل مع مستودعات التحكم العشرة (`GPI = 100%`)
مُسجّل بالكامل عبر `task-hub`, `ci-actions`, `audit-engine`, `executive-specs`, `repo-topology`, `github-bale-router`, `code-graph`, `ai-mcp-server`, `metarang-media`, `.github`.

## 8. الترخيص وخزائن الأدلة الخمس
مرخّص بموجب **`GNU AGPL-3.0-only`** ([LICENSE](../../LICENSE)) ومتزامن مع جميع خزائن الحوكمة الخمس.

</div>
