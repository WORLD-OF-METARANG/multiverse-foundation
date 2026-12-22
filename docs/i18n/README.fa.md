<!-- METARANG-7LANG-HEADER-START -->
<!-- METARANG-DOC-REV: 2026-12-21T07:35:00Z | MR-IDEA-RFC-001-BIRTH-REPO041-MFL -->
<div dir="rtl" lang="fa-IR" itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / multiverse-foundation" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/multiverse-foundation" />
  <meta itemprop="programmingLanguage" content="Python, C99, TypeScript, C#, MFL" />
  <meta itemprop="license" content="https://www.gnu.org/licenses/agpl-3.0" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="fa-IR" />

![Audit Version](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![41-Repo Readiness](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![8 Operational Flows](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**زبان‌های رسمی (۷/۷):** [English](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/README.md) · [فارسی](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/docs/i18n/README.fa.md) · [العربية](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/docs/i18n/README.ar.md) · [Русский](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/docs/i18n/README.ru.md) · [简体中文](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/docs/i18n/README.zh.md) · [Türkçe](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/docs/i18n/README.tr.md) · [日本語](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/docs/i18n/README.ja.md)

> **Architectural Role (ai-mcp-graph · REPO-041):** هسته کامپایلر زبان یکتای MFL با کمتر از ۱۰۰۰ خط کد، موتور حضور لحظه‌ای بدون وضعیت، سنتزگر چهارلایه ابزارهای IoT و استخراج‌گر اشتراکات ۴۱ مخزنی در اکوسیستم متن‌باز WORLD-OF-METARANG.
</div>
<!-- METARANG-7LANG-HEADER-END -->
<div dir="rtl" lang="fa-IR">

# WORLD-OF-METARANG / `multiverse-foundation` (`REPO-041`)

> **«پایداری فرعی است؛ بنیاد همه چیز است.»**

مخزن رسمی چهل‌ویکم سازمان متن‌باز **WORLD-OF-METARANG (متاورس رنگ)** تحت لایسنس **`GNU AGPL-3.0-only`** شامل کامپایلر میکرو `mflc` (کمتر از ۱۰۰۰ خط کد و بدون وابستگی سنگین خارجی)، موتور حضور لحظه‌ای بدون وضعیت (`!enter`, `!pulse`, `!shift`, `!leave`)، سنتزگر چهارلایه ابزارهای IoT برای تمامی نسخه‌های دیوایس و موتور استخراج اشتراکات میان‌مخزنی شاخه `MFL`.

## ۱. نقش معماری و طبقه‌بندی حاکمیتی چهاربعدی (4D Taxonomy)
- **شناسه مخزن:** `REPO-041` · `WORLD-OF-METARANG/multiverse-foundation` (`PUBLIC`, `AGPL-3.0-only`)
- **شاخه علمی و صفحه اجرا:** `ai-mcp-graph` · `compiler-edge-iot-mesh` (`Tier-1-Mission-Critical`)
- **منشور حاکمیتی:** `IDEA-RFC-001` (`task-hub#126`) و اپیک مرکزی `EP-MFL-CORE-00` (`task-hub#127`)

## ۲. معماری کامپایلر میکرو `mflc` و فلسفه زبان MFL
زبان `MFL` تعریف قوانین جهان (`world`, `law`, `space`, `use`, `contract`, `device`) و سیگنال‌های حضور لحظه‌ای (`!enter`, `!pulse`, `!shift`, `!leave`) را در ساختاری فشرده متحد می‌کند. جهان‌ها هنگام ورود نخستین کاربر در حافظه شکل می‌گیرند و با خروج آخرین کاربر بدون برجا گذاشتن بار دیتابیس محو می‌شوند.

## ۳. سنتزگر چهارلایه ابزارهای IoT و متاورس (`mflc synthesize`)
1. **لایه ۱ (`tier1-mcu-c99`):** میکروکنترلرهای کم‌منبع (AVR 8-bit، STM32، ESP8266/ESP32، nRF52) — هدر تک‌فایلی `C99` بدون `malloc` با فریم باینری `MFL1` + `CRC16` روی `UART`/`CoAP`/`MQTT-SN`/`BLE`.
2. **لایه ۲ (`tier2-gateway-edge`):** دروازه‌های صنعتی و قدیمی (ARMv6/v7، MIPS، OpenWrt) — بافر حلقوی `POSIX C99` ذخیره-و-ارسال (`256` فریم) مقاوم در برابر قطعی شبکه.
3. **لایه ۳ (`tier3-web-wasm-ts`):** موبایل، کیوسک و وب — ماژول `TypeScript`/`Wasm` با تنزل خودکار پروتکل (`HTTP/3` ← `WebSocket` ← `HTTP/1.1`).
4. **لایه ۴ (`tier4-spatial-unity-mcp`):** دنیای فضایی `Unity 6 C#` / `Quest 3` و تعریف ابزارهای JSON-RPC برای `ai-mcp-server`.

## ۴. استخراج‌گر اشتراکات ۴۱ مخزنی و بسته شاخه `.mfl/`
ماژول `src/mflc/commonality_analyzer.py` با خواندن اسنپ‌شات‌های `code-graph`، `shared-contracts` و `audit-engine` چهار فایل استاندارد `.mfl/manifest.mfl`، `.mfl/commonalities/shared-structures.json`، `.mfl/audit-bottlenecks.json` و `.mfl/slices/wave-plan.json` را تولید می‌کند.

## ۵. راه‌اندازی سریع و دستورات راستی‌آزمایی محلی
```bash
python3 -m compileall -q src scripts tests
pytest -v
PYTHONPATH=src python3 -m mflc validate examples/zero_gravity_station.mfl
python3 scripts/sync_mfl_branches.py --dry-run
```

## ۶. امنیت، گیت‌های بدون‌دورزدن CI و قفل‌های ایمنی
ورک‌فلو `.github/workflows/metarang-core.yml` به `ci-actions@v2` متصل بوده و تمام گیت‌های `governance`، `auto-ci`، `security-gate`، `arbitration-gate`، `ai-spec-gate` و `post-merge-doc-sync` را اجرا می‌کند.

## ۷. همگام‌سازی کامل با ۱۰ مخزن حاکمیتی (`GPI = 100%`)
مخزن `REPO-041` در هر ۱۰ مخزن کنترل‌پلین (`task-hub`, `ci-actions`, `audit-engine`, `executive-specs`, `repo-topology`, `github-bale-router`, `code-graph`, `ai-mcp-server`, `metarang-media`, `.github`) ثبت و راستی‌آزمایی شده است.

## ۸. لایسنس و خزانه‌های ۵گانه شواهد
تحت لایسنس رسمی **`GNU AGPL-3.0-only`** ([LICENSE](../../LICENSE)) منتشر شده و تمام شواهد آن در خزانه‌های ۵گانه `audit-engine`، `code-graph`، `repo-topology`، `executive-specs` و `metarang-media` همگام است.

---

<!-- METARANG-GOV-GRAPH:START -->
## گراف زندهٔ حاکمیت، توپولوژی میان‌مخزنی و گوگل‌شیت مرکزی

![GOV-STAGE-11](https://img.shields.io/badge/Governance-PR_%E2%86%92_main_(ci--actions%40v2)-10b981)

- **نقش رسمی و لایهٔ معماری:** `multiverse-foundation` · `core` / `ai-agents-mcp` (`ci_profile: python`) — Declarative MFL compiler (<1000 LOC) & 4-tier IoT/MCU/Unity/MCP synthesizer | کامپایلر اعلانی MFL و سنتزگر ۴سطحی دستگاه‌های اینترنت اشیا و متاورس
- **مسیر تحویل GOV-STAGE-11:** مسیر استاندارد `PR -> main` با گیت‌های حاکمیتی (`dokploy_stage_enabled: false`)
- **مخزن‌های صفحهٔ کنترل حاکمیت:** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [قانون اساسی زنده `v2.3.0`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)
- **تأمین‌کنندگان بالادستی:** [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`shared-contracts`](https://github.com/WORLD-OF-METARANG/shared-contracts) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub)
- **مصرف‌کنندگان پایین‌دستی (همتایان `LOCKSTEP`):** [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`web-nextjs`](https://github.com/WORLD-OF-METARANG/web-nextjs)
- **الگوریتم‌های ثبت‌شدهٔ هسته (`GOV-ALGO-10`):** [`ALG-MFL-01`](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/src/mflc/engine.py#L27-L48) (encode_binary_frame) · [`ALG-MFL-02`](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/src/mflc/synthesizer.py#L119-L129) (_emit_tier2_gateway) · [`ALG-MFL-03`](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/src/mflc/parser.py#L89-L164) (parse_mfl) · [`ALG-MFL-04`](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/src/mflc/commonality_analyzer.py#L64-L119) (extract_repo_commonality) · [رجیستری مرکزی](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json)
- **گوگل‌شیت مرکزی ۱۰ تبه (لینک‌های مستقیم عمومی با سطح Commenter):** [1. `Discussions_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [2. `Repo_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [3. `Issues_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [4. `Dashboard_Summary`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [5. `Repo_Readmes_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [6. `Org_Audit_Snapshots`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [7. `Contributors_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [8. `Forensic_Bugs_Tracker`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [9. `Historical_Tasks_Catalog`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [10. `Core_Algorithms_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->

</div>
