# Task Handoff — `MR-IDEA-RFC-001-BIRTH-REPO041-MFL` (`WORLD-OF-METARANG/multiverse-foundation` · `REPO-041`)

- **Task-UID:** `MR-IDEA-RFC-001-BIRTH-REPO041-MFL`
- **Linked Hub RFC:** `WORLD-OF-METARANG/task-hub#126` (`IDEA-RFC-001`) · **Central Cascade Epic:** `WORLD-OF-METARANG/task-hub#127` (`EP-MFL-CORE-00`)
- **Specialist / Chief Architect:** `@hosseinqadiri` (`HM-2000001`)
- **License:** `GNU AGPL-3.0-only` · **Visibility:** `PUBLIC`

## English Technical Architecture & Verification Summary
1. **`mflc` Micro-Compiler (`src/mflc/`, `<1,000 LOC`, zero heavy runtime dependencies):**
   - `parser.py`: Declarative `.mfl` parser & deterministic IR validator (`world`, `law`, `space`, `use`, `contract`, `device`, and live presence signals `!enter`, `!pulse`, `!shift`, `!leave`) with canonical SHA-256 IR digest.
   - `engine.py`: Stateless in-memory `PresenceEngine` (automatic ephemeral world teardown on final `!leave`) and compact `MFL1` CRC-16/CCITT binary wire framing.
   - `synthesizer.py`: 4-Tier Universal IoT & Multiverse Device Tool Synthesizer:
     - **Tier 1 (`tier1-mcu-c99`):** Single-header zero-`malloc` C99 agent for AVR 8-bit, STM32, ESP8266/ESP32, and nRF52 (`UART`/`CoAP`/`MQTT-SN`/`BLE`).
     - **Tier 2 (`tier2-gateway-edge`):** Dependency-free POSIX C99 store-and-forward ring-buffer bridge for ARMv6/v7, MIPS, and OpenWrt gateways.
     - **Tier 3 (`tier3-web-wasm-ts`):** Portable TypeScript/Wasm client with automatic protocol downgrade (`HTTP/3` -> `WebSocket` -> `HTTP/1.1`).
     - **Tier 4 (`tier4-spatial-unity-mcp`):** Strongly typed Unity 6 C# presence bindings and `ai-mcp-server` JSON-RPC MCP tool definitions.
   - `commonality_analyzer.py` + `scripts/sync_mfl_branches.py`: 41-repository cross-repo commonality extractor producing `.mfl/manifest.mfl`, `.mfl/commonalities/shared-structures.json`, `.mfl/audit-bottlenecks.json`, and `.mfl/slices/wave-plan.json` (dry-run staged by default).
2. **Local Verification Commands:**
   ```bash
   python3 -m compileall -q src scripts tests
   pytest -v
   PYTHONPATH=src python3 -m mflc validate examples/zero_gravity_station.mfl
   python3 scripts/sync_mfl_branches.py --dry-run
   ```

---

<div dir="rtl" lang="fa-IR">

## خلاصه فنی و تحویل دوزبانه (فارسی)
مخزن چهل‌ویکم سازمان (`WORLD-OF-METARANG/multiverse-foundation` · `REPO-041`) به‌عنوان نخستین اجرای زنده پایپ‌لاین ۷ مرحله‌ای ایده تا مخزن حاکمیتی تحت لایسنس **`GNU AGPL-3.0-only`** و با رویکرد **بنیاد بر پایداری مقدم است (`Foundation > Persistence`)** پیاده‌سازی و راستی‌آزمایی شد:
- کامپایلر میکرو `mflc` با کمتر از ۱۰۰۰ خط کد و بدون وابستگی سنگین خارجی، تحلیلگر IR، موتور حضور لحظه‌ای بدون وضعیت (`!enter`, `!pulse`, `!shift`, `!leave`) و فریم باینری `MFL1` با کنترل خطای `CRC16`.
- سنتزگر چهارلایه ابزارهای IoT و متاورس برای میکروکنترلرهای کم‌منبع (C99 بدون `malloc`)، دروازه‌های صنعتی/OpenWrt (بافر حلقوی ذخیره و ارسال)، وب/موبایل/Wasm (کاهش خودکار پروتکل) و Unity 6 / `ai-mcp-server`.
- استخراج‌گر اشتراکات ۴۱ مخزنی برای شاخه `MFL` با حالت امن `--dry-run` جهت جلوگیری از سیل وب‌هوک و همگام‌سازی کامل با ۱۰ مخزن حاکمیتی (`GPI = 100%`).

</div>
