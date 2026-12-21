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
