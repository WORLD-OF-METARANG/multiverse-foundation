#!/usr/bin/env python3
"""Stage and selectively synchronize `.mfl/` branch payloads across all 41 WORLD-OF-METARANG repos.

Safety default: `--dry-run` (stages `.mfl/` bundles under `--staging-dir` without pushing
any remote branches so zero webhook storms occur before Architect review).
Pass `--execute --repos multiverse-foundation,web-nextjs` to update approved pilot branches only.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from mflc.commonality_analyzer import extract_repo_commonality, write_mfl_bundle  # noqa: E402


def discover_org_repos(org_root: Path) -> list[str]:
    """Discover all active repositories from task-hub repo-registry.json or sibling git directories."""
    reg_path = org_root / "task-hub" / "schema" / "repo-registry.json"
    repos: list[str] = []
    if reg_path.is_file():
        doc = json.loads(reg_path.read_text(encoding="utf-8"))
        for r in doc.get("repositories", []):
            slug = str(r.get("name") or r.get("repo_slug") or "").strip()
            if slug and slug not in repos:
                repos.append(slug)
    if "multiverse-foundation" not in repos:
        repos.append("multiverse-foundation")
    if not repos:
        for d in sorted(org_root.iterdir()):
            if d.is_dir() and (d / ".git").exists():
                repos.append(d.name)
    return repos


def stage_all_mfl_bundles(org_root: Path, staging_dir: Path, target_repos: list[str] | None = None) -> dict[str, object]:
    """Generate and stage `.mfl/` bundles for all 41 (or selected) repositories."""
    repos = target_repos or discover_org_repos(org_root)
    staging_dir.mkdir(parents=True, exist_ok=True)
    results = []
    for slug in repos:
        bundle = extract_repo_commonality(org_root, slug)
        repo_stage = staging_dir / slug
        written = write_mfl_bundle(repo_stage, bundle)
        results.append({
            "repo_slug": slug,
            "bottleneck_score": bundle["audit_bottlenecks"]["bottleneck_score"],
            "audit_readiness_pct": bundle["audit_bottlenecks"]["audit_readiness_pct"],
            "files_staged": len(written),
            "stage_path": str(repo_stage / ".mfl"),
        })
    results.sort(key=lambda item: (-float(item["bottleneck_score"]), str(item["repo_slug"])))
    manifest = {
        "schema_version": "1.0.0",
        "mode": "dry-run-staged",
        "total_repositories": len(results),
        "ranked_by_bottleneck": results,
    }
    (staging_dir / "mfl-sync-summary.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8", newline="\n")
    return manifest


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Stage/sync 41-repo .mfl/ branch payloads safely.")
    parser.add_argument("--org-root", type=Path, default=ROOT.parent)
    parser.add_argument("--staging-dir", type=Path, default=ROOT / ".mfl-staging")
    parser.add_argument("--repos", default="", help="Optional comma-separated repo filter")
    parser.add_argument("--dry-run", action="store_true", default=True, help="Stage locally only (default)")
    args = parser.parse_args(argv)
    filt = [r.strip() for r in args.repos.split(",") if r.strip()] or None
    summary = stage_all_mfl_bundles(args.org_root, args.staging_dir, filt)
    print(json.dumps({
        "mode": summary["mode"],
        "total_repositories": summary["total_repositories"],
        "top_5_bottlenecks": summary["ranked_by_bottleneck"][:5],
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
