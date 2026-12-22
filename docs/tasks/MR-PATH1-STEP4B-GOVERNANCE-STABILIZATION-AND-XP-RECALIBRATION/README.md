# Task Handoff — `MR-PATH1-STEP4B-GOVERNANCE-STABILIZATION-AND-XP-RECALIBRATION` (`multiverse-foundation`)

## English Summary

This handoff records the Step 4B CI/governance stabilization deliverables for `WORLD-OF-METARANG/multiverse-foundation` (`REPO-041`), linked to `WORLD-OF-METARANG/task-hub#158`:

1. **Hardened `metarang-core.yml` (`v2.5.0`):** Upgraded via PR `#4` (`cc9579516003`) with PR `concurrency` cancellation, least-privilege per-job permissions, `arbitration-gate`, preserved `post-merge-doc-sync`, and removal of `labeled` from `on.pull_request.types`.
2. **Push-After-Docs CI Stabilization (`ci-actions#41` & `ci-actions#42` -> `@v2`):**
   - Root-caused `main` push run `51039413487` failure: `reusable-post-merge-doc-sync.yml` loop-guard omitted `GEMINI.md` / localized README patterns, `git add` aborted on absent `profile/README.md`, and direct `git push origin HEAD:main` failed with `GH006` under branch protection (`5 of 5 required status checks`).
   - Hardened `reusable-post-merge-doc-sync.yml`, `reusable-security-gate.yml`, and `reusable-auto-ci.yml` so pure-Markdown `push` events match docs-only scoping and protected-branch push rejections degrade gracefully with a non-fatal notice.
3. **Dedicated Bale Workgroup Routed (`github-bale-router#41`):** Wired `repo:multiverse-foundation` -> chat ID `4972413973` (`http://ble.ir/multiverse_foundation`).

---

<div dir="rtl">

## خلاصه فنی فارسی

این سند تحویل تثبیت CI و حاکمیت گام **Path 1 — Step 4B** (`WORLD-OF-METARANG/task-hub#158`) برای مخزن `WORLD-OF-METARANG/multiverse-foundation` (`REPO-041`) است:

1. **مقاوم‌سازی ورک‌فلو (`v2.5.0`):** ارتقای `.github/workflows/metarang-core.yml` در PR `#4` با `concurrency`، حذف تریگر `labeled` و حفظ `post-merge-doc-sync`.
2. **رفع خطای `push` پس از مرج اسناد (`ci-actions#41` و `#42`):** رفع گارد حلقه اسناد (`GEMINI.md` و READMEهای ۷زبانه)، رفع خطای `git add` در نبود `profile/README.md` و مدیریت خطای `GH006` شاخه محافظت‌شده `main`.
3. **اتصال گروه تخصصی بله:** نگاشت `repo:multiverse-foundation` به شناسه چت `4972413973` (`http://ble.ir/multiverse_foundation`).

</div>

## Local Verification Commands

```bash
python3 -m compileall -q src scripts tests
pytest -v
```
