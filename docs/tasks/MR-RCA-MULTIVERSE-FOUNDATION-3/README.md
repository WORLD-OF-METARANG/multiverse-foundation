# Task Handoff — `MR-RCA-MULTIVERSE-FOUNDATION-3` (`GOV-RCA-12` / `AUD-04`)

- **Task-UID:** `MR-RCA-MULTIVERSE-FOUNDATION-3` (`LOCKSTEP-RCA-MULTIVERSE-FOUNDATION-3`)
- **Linked Issues:** `WORLD-OF-METARANG/multiverse-foundation#3` · `WORLD-OF-METARANG/task-hub#193`
- **Repository:** `WORLD-OF-METARANG/multiverse-foundation` (`REPO-041` · `AGPL-3.0-only`)
- **Operator:** `@hosseinqadiri` (`Citizen-ID: HM-2000001`)

## 1. Two-Stage Forensic Root-Cause Analysis & Remediation (English)

### Stage 1 — Removal of Legacy Direct-`main` Push Job (`df2bae3dd5880decc55a73abae44f1536c107094`, PR `#7`)
- **Observed Failures:**
  1. **Run `#16` (`51039413487`):** `post-merge-doc-sync` failed during `Synthesize Bounded Auto-Sections & Monotonic METARANG-DOC-REV` because localized `docs/i18n/README.*.md` mutations remained unstaged during `git commit`.
  2. **Run `#19` (`51056724183`):** `post-merge-doc-sync` attempted a direct `git push` to branch-protected `main`, failing with `GH006: Protected branch update failed`.
- **Stage 1 Action:** Commit `df2bae3dd5880decc55a73abae44f1536c107094` removed `post-merge-doc-sync` from `.github/workflows/metarang-core.yml` and wired `GEMINI_API_KEY_POOL` on `ai-spec-gate`.

### Stage 2 — Default-Deny Token Hardening & Deterministic Non-Regression Lock (This PR)
- **Workflow Root Least-Privilege:** Added explicit workflow-root `permissions: {}` to `.github/workflows/metarang-core.yml`, achieving exact byte-for-byte parity with canonical `.github/templates/metarang-core.yml` (`ci-actions@v2.5.0`) while retaining explicit job-scoped permissions (`governance`, `auto-ci`, `domain-pr-gates`, `security-gate`, `arbitration-gate`, `ai-spec-gate`, `semantic-release`, `issue-guard`).
- **Deterministic `AUD-04` Regression Suite:** Added pure-stdlib `pytest` suite `tests/test_multiverse_foundation_ci_workflow.py` asserting root `permissions: {}`, per-job `permissions:`, absence of `post-merge-doc-sync` (`GH006` recurrence lock), `ai-spec-gate` `GEMINI_API_KEY_POOL` + `needs: [governance, security-gate]`, constitutional metadata (`metarang.dna.json`, `AGENTS.md`, `GEMINI.md`, `LICENSE`, `.gitattributes`), and `0` CRLF bytes.

## 2. تحلیل ریشه‌ای و رفع دو‌مرحله‌ای خطای پایدار CI (فارسی)

<div dir="rtl">

- **مرحله اول (کامیت `df2bae3` / PR شماره `#7`):** در اجرای شماره `#16` (`51039413487`) جاب قدیمی `post-merge-doc-sync` به دلیل فایل‌های stage‌نشده `docs/i18n/README.*.md` هنگام `git commit` متوقف شد و در اجرای شماره `#19` (`51056724183`) به علت تلاش برای `git push` مستقیم روی شاخه محافظت‌شده `main` با خطای `GH006` مواجه گردید. کامیت `df2bae3` جاب `post-merge-doc-sync` را حذف و `GEMINI_API_KEY_POOL` را به `ai-spec-gate` متصل کرد.
- **مرحله دوم (این PR — تکمیل `MR-RCA-MULTIVERSE-FOUNDATION-3`):** افزودن سیاست پیش‌فرض عدم دسترسی `permissions: {}` در ریشه `.github/workflows/metarang-core.yml` منطبق با قالب استاندارد `ci-actions@v2.5.0` و ایجاد تست رگرسیون قطعی `tests/test_multiverse_foundation_ci_workflow.py` طبق قانون `AUD-04` / `GOV-RCA-12` جهت جلوگیری دائمی از بازگشت `post-merge-doc-sync`، خطای `GH006` و نشت دسترسی توکن.

</div>

## 3. Local Verification Commands

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m compileall -q src scripts tests
PYTHONDONTWRITEBYTECODE=1 pytest -v
PYTHONDONTWRITEBYTECODE=1 python3 ../task-hub/scripts/metarang_preflight.py --repos multiverse-foundation
```
