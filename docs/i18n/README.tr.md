<!-- METARANG-7LANG-HEADER-START -->
<!-- METARANG-DOC-REV: 2026-12-21T07:35:00Z | MR-IDEA-RFC-001-BIRTH-REPO041-MFL -->
<div lang="tr-TR" itemscope itemtype="https://schema.org/SoftwareSourceCode">
  <meta itemprop="name" content="WORLD-OF-METARANG / multiverse-foundation" />
  <meta itemprop="codeRepository" content="https://github.com/WORLD-OF-METARANG/multiverse-foundation" />
  <meta itemprop="programmingLanguage" content="Python, C99, TypeScript, C#, MFL" />
  <meta itemprop="license" content="https://www.gnu.org/licenses/agpl-3.0" />
  <meta itemprop="version" content="AUDIT-v2026.12.19-R3" />
  <meta itemprop="inLanguage" content="tr-TR" />

![Audit Version](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-audit-version.svg) ![41-Repo Readiness](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-stability.svg) ![8 Operational Flows](https://raw.githubusercontent.com/WORLD-OF-METARANG/audit-engine/main/badges/org-operational-flows.svg)

**Resmî Diller (7/7):** [English](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/README.md) · [فارسی](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/docs/i18n/README.fa.md) · [العربية](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/docs/i18n/README.ar.md) · [Русский](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/docs/i18n/README.ru.md) · [简体中文](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/docs/i18n/README.zh.md) · [Türkçe](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/docs/i18n/README.tr.md) · [日本語](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/docs/i18n/README.ja.md)

> **Architectural Role (ai-mcp-graph · REPO-041):** WORLD-OF-METARANG 41 depoluk ekosistemi için <1.000 satırlık MFL mikro derleyicisi, durumsuz gerçek zamanlı varlık motoru, 4 katmanlı evrensel IoT cihaz sentezleyicisi ve ortaklık çıkarıcı.
</div>
<!-- METARANG-7LANG-HEADER-END -->

# WORLD-OF-METARANG / `multiverse-foundation` (`REPO-041`)

> **“Kalıcılık ikincildir; Temel her şeydir.”**

## 1. Mimari Rol ve 4D Yönetişim Taksonomisi
41 numaralı depo (`REPO-041` · `PUBLIC` · `GNU AGPL-3.0-only`), `IDEA-RFC-001` (`task-hub#126`) ve `EP-MFL-CORE-00` (`task-hub#127`) kapsamında `ai-mcp-graph` dalında ağır bağımlılık içermeyen `<1.000 LOC` MFL mikro derleyicisini sunar.

## 2. Sistem Mimarisi ve MFL Dil Felsefesi
MFL, bildirimsel dünya yasalarını (`world`, `law`, `space`, `use`, `contract`, `device`) ve canlı varlık sinyallerini (`!enter`, `!pulse`, `!shift`, `!leave`) `MFL1` + `CRC16` ikili çerçeveleme ile birleştirir.

## 3. 4 Katmanlı Evrensel IoT ve Multiverse Sentezleyici (`mflc synthesize`)
- **Katman 1 (`tier1-mcu-c99`):** AVR/STM32/ESP32/nRF52 — `malloc` içermeyen tek başlıklı `C99` ajanı (`UART`/`CoAP`/`MQTT-SN`/`BLE`).
- **Katman 2 (`tier2-gateway-edge`):** ARM/MIPS/OpenWrt — 256 çerçevelik `POSIX C99` çevrimdışı halka tampon köprüsü.
- **Katman 3 (`tier3-web-wasm-ts`):** Mobil/Kiosk/Web — `HTTP/3` → `WebSocket` → `HTTP/1.1` otomatik düşüş destekli `TypeScript`/`Wasm` istemcisi.
- **Katman 4 (`tier4-spatial-unity-mcp`):** `Unity 6 C#` / `Quest 3` ve `ai-mcp-server` MCP araç şemaları.

## 4. 41 Depoluk Ortaklık Çıkarıcı ve `.mfl/` Dal Paketleri
`src/mflc/commonality_analyzer.py`, `code-graph`, `shared-contracts` ve `audit-engine` verilerini kullanarak standart `.mfl/` paketleri ve darboğaz dalga planlarını (`--dry-run`) üretir.

## 5. Yerel Doğrulama Komutları
```bash
python3 -m compileall -q src scripts tests && pytest -v
PYTHONPATH=src python3 -m mflc validate examples/zero_gravity_station.mfl
```

## 6. Güvenlik ve Sıfır-Atlama CI Kapıları (`ci-actions@v2`)
`governance`, `auto-ci`, `security-gate`, `arbitration-gate`, `ai-spec-gate` ve `post-merge-doc-sync` kapıları tam etkindir.

## 7. 10 Kontrol Düzlemi Deposu ile Katılım (`GPI = 100%`)
Tüm 10 yönetişim deposuna tam kayıtlı ve doğrulanmıştır.

## 8. Lisans ve 5 Yönetişim Kasası
**`GNU AGPL-3.0-only`** ([LICENSE](../../LICENSE)) ile lisanslanmıştır ve 5 yönetişim kasasıyla senkronizedir.

---

<!-- METARANG-GOV-GRAPH:START -->
## Canlı Yönetişim, Çapraz Depo Topolojisi ve Master Sheet Grafiği

![GOV-STAGE-11](https://img.shields.io/badge/Governance-PR_%E2%86%92_main_(ci--actions%40v2)-10b981)

- **Resmî Rol ve Mimari Katman:** `multiverse-foundation` · `core` / `ai-agents-mcp` (`ci_profile: python`) — Declarative MFL compiler (<1000 LOC) & 4-tier IoT/MCU/Unity/MCP synthesizer | کامپایلر اعلانی MFL و سنتزگر ۴سطحی دستگاه‌های اینترنت اشیا و متاورس
- **GOV-STAGE-11 Teslimat Hattı:** Standart yönetişim kapılı `PR -> main` (`dokploy_stage_enabled: false`)
- **Yönetişim Kontrol Düzlemi Depoları:** [`.github`](https://github.com/WORLD-OF-METARANG/.github) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`executive-specs`](https://github.com/WORLD-OF-METARANG/executive-specs) · [`repo-topology`](https://github.com/WORLD-OF-METARANG/repo-topology) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`github-bale-router`](https://github.com/WORLD-OF-METARANG/github-bale-router) · [`core-algorithms`](https://github.com/WORLD-OF-METARANG/core-algorithms) · [Yaşayan Anayasa `v2.3.0`](https://github.com/WORLD-OF-METARANG/executive-specs/blob/main/constitution/governance-constitution.json)
- **Üst Akış Sağlayıcılar:** [`audit-engine`](https://github.com/WORLD-OF-METARANG/audit-engine) · [`ci-actions`](https://github.com/WORLD-OF-METARANG/ci-actions) · [`code-graph`](https://github.com/WORLD-OF-METARANG/code-graph) · [`shared-contracts`](https://github.com/WORLD-OF-METARANG/shared-contracts) · [`task-hub`](https://github.com/WORLD-OF-METARANG/task-hub)
- **Alt Akış Tüketiciler (`LOCKSTEP` Eşleri):** [`ai-mcp-server`](https://github.com/WORLD-OF-METARANG/ai-mcp-server) · [`web-nextjs`](https://github.com/WORLD-OF-METARANG/web-nextjs)
- **Kataloglanmış Çekirdek Algoritmalar (`GOV-ALGO-10`):** [`ALG-MFL-01`](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/src/mflc/engine.py#L27-L48) (encode_binary_frame) · [`ALG-MFL-02`](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/src/mflc/synthesizer.py#L119-L129) (_emit_tier2_gateway) · [`ALG-MFL-03`](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/src/mflc/parser.py#L89-L164) (parse_mfl) · [`ALG-MFL-04`](https://github.com/WORLD-OF-METARANG/multiverse-foundation/blob/main/src/mflc/commonality_analyzer.py#L64-L119) (extract_repo_commonality) · [Merkezî Kayıt Defteri](https://github.com/WORLD-OF-METARANG/core-algorithms/blob/main/catalog/algorithms-registry.json)
- **Canlı 10 Sekmeli Master Google Sheet (Herkese Açık Yorumcu Bağlantıları):** [1. `Discussions_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1003#gid=1003) · [2. `Repo_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=0#gid=0) · [3. `Issues_Queue`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1002#gid=1002) · [4. `Dashboard_Summary`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1001#gid=1001) · [5. `Repo_Readmes_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=656180027#gid=656180027) · [6. `Org_Audit_Snapshots`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1005#gid=1005) · [7. `Contributors_Master`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=483767247#gid=483767247) · [8. `Forensic_Bugs_Tracker`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=491700838#gid=491700838) · [9. `Historical_Tasks_Catalog`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=25717900#gid=25717900) · [10. `Core_Algorithms_Registry`](https://docs.google.com/spreadsheets/d/1kl5UEoJtUgxh6dbB0bJGO4TcqtfdxfSO4j-r-L9JrFk/edit?usp=sharing&gid=1804485187#gid=1804485187)
<!-- METARANG-GOV-GRAPH:END -->
