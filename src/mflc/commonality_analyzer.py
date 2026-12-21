"""Cross-Repository Commonality Extractor for the 41-Repo WORLD-OF-METARANG Mesh.

Generates standardized `.mfl/` branch bundles from code-graph symbol snapshots,
shared-contracts catalogs, and audit-engine forensic `technical-analysis.json` files.
"""

from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def _load_json(path: Path) -> dict[str, Any]:
    if not path.is_file():
        return {}
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return {}


def _find_audit_analysis(org_root: Path, slug: str) -> dict[str, Any]:
    catalog = org_root / "audit-engine" / "catalog"
    if not catalog.is_dir():
        return {}
    for p in catalog.glob(f"*/{slug}/technical-analysis.json"):
        return _load_json(p)
    return {}


def compute_bottleneck_score(analysis: dict[str, Any], symbol_count: int) -> dict[str, Any]:
    """Compute deterministic audit-bottleneck priority score (0-100, higher = weaker infra)."""
    meta = analysis.get("metadata") or {}
    ast_m = analysis.get("ast_metrics") or {}
    readiness = float(meta.get("audit_readiness_pct", 88.0))
    test_cases = int(ast_m.get("test_case_count", 0))
    source_loc = int(ast_m.get("source_and_workflow_loc", 0))
    alerts = (
        analysis.get("security_and_ci_findings")
        or analysis.get("security_findings")
        or analysis.get("active_alerts")
        or analysis.get("findings")
        or []
    )
    crit = sum(1 for a in alerts if str(a.get("severity", "")).upper() == "CRITICAL")
    high = sum(1 for a in alerts if str(a.get("severity", "")).upper() == "HIGH")
    readiness_gap = max(0.0, 100.0 - readiness)
    test_penalty = 18.0 if (source_loc > 100 and test_cases == 0) else (8.0 if test_cases < 3 and source_loc > 250 else 0.0)
    score = round(min(100.0, readiness_gap * 1.6 + crit * 14.0 + high * 7.5 + test_penalty), 2)
    return {
        "bottleneck_score": score,
        "audit_readiness_pct": readiness,
        "critical_alerts": crit,
        "high_alerts": high,
        "test_case_count": test_cases,
        "source_loc": source_loc,
        "symbol_count": symbol_count,
    }


def extract_repo_commonality(org_root: Path, repo_slug: str) -> dict[str, Any]:
    """Build standardized `.mfl/` commonality bundle payload for a repository."""
    snap = _load_json(org_root / "code-graph" / "snapshots" / "repos" / f"{repo_slug}.symbols.json")
    analysis = _find_audit_analysis(org_root, repo_slug)
    contracts_idx = _load_json(org_root / "shared-contracts" / "abis" / "index.json")
    meta = analysis.get("metadata") or {}
    symbols = snap.get("symbols") if isinstance(snap.get("symbols"), list) else []
    sym_names = sorted({str(s.get("name") or s.get("symbol") or "") for s in symbols if isinstance(s, dict) and (s.get("name") or s.get("symbol"))})
    bneck = compute_bottleneck_score(analysis, len(sym_names))

    world_id = repo_slug.replace(".", "org_").replace("-", "_")
    branch = str(meta.get("science_branch") or "ai-mcp-graph")
    peers = list(meta.get("atomic_lock_peers") or ["task-hub", "ci-actions", "audit-engine"])
    contract_refs = sorted(contracts_idx.keys())[:4] if isinstance(contracts_idx, dict) else []
    manifest_mfl = (
        f"# Auto-extracted MFL commonality manifest for WORLD-OF-METARANG/{repo_slug}\n"
        f"world {world_id} {{\n"
        f"  law readiness({bneck['audit_readiness_pct']}) bottleneck({bneck['bottleneck_score']})\n"
        f'  space "https://github.com/WORLD-OF-METARANG/{repo_slug}" spawn(0, 0, 0)\n'
        f"  use governance.ci_actions(version: \"v2\", branch: \"{branch}\")\n"
        f"  contract \"shared-contracts/core/v1\"\n"
        f"  device \"tier1-mcu-c99,tier2-gateway-edge,tier3-web-wasm-ts,tier4-spatial-unity-mcp\"\n"
        f"}}\n"
    )
    shared_structures = {
        "schema_version": "1.0.0",
        "repo_slug": repo_slug,
        "science_branch": branch,
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "shared_ci_profile": "WORLD-OF-METARANG/ci-actions@v2",
        "atomic_lock_peers": peers,
        "shared_contract_refs": contract_refs,
        "indexed_symbol_count": len(sym_names),
        "sample_exported_symbols": sym_names[:20],
        "manifest_sha256": hashlib.sha256(manifest_mfl.encode("utf-8")).hexdigest(),
    }
    wave_plan = {
        "schema_version": "1.0.0",
        "repo_slug": repo_slug,
        "epic_uid": "EP-MFL-CORE-00",
        "auto_spawn_enabled": False,
        "max_wave_fanout": 16,
        "cascade_topology": "2 -> 4 -> 16 -> Convergence",
        "bottleneck_score": bneck["bottleneck_score"],
        "waves": [
            {"wave": 1, "target_fanout": 2, "focus": "Critical security & CI gate remediation"},
            {"wave": 2, "target_fanout": 4, "focus": "Contract drift & automated test hardening"},
            {"wave": 3, "target_fanout": 16, "focus": "Atomic-leaf module convergence & 7-lang parity"},
        ],
    }
    return {
        "manifest_mfl": manifest_mfl,
        "shared_structures": shared_structures,
        "audit_bottlenecks": {"repo_slug": repo_slug, **bneck},
        "wave_plan": wave_plan,
    }


def write_mfl_bundle(out_dir: Path, bundle: dict[str, Any]) -> list[Path]:
    """Write standardized `.mfl/` directory tree to `out_dir` with LF endings."""
    mfl_root = out_dir / ".mfl"
    (mfl_root / "commonalities").mkdir(parents=True, exist_ok=True)
    (mfl_root / "slices").mkdir(parents=True, exist_ok=True)
    targets = [
        (mfl_root / "manifest.mfl", bundle["manifest_mfl"]),
        (mfl_root / "commonalities" / "shared-structures.json", json.dumps(bundle["shared_structures"], indent=2) + "\n"),
        (mfl_root / "audit-bottlenecks.json", json.dumps(bundle["audit_bottlenecks"], indent=2) + "\n"),
        (mfl_root / "slices" / "wave-plan.json", json.dumps(bundle["wave_plan"], indent=2) + "\n"),
    ]
    written: list[Path] = []
    for path, content in targets:
        path.write_text(content, encoding="utf-8", newline="\n")
        written.append(path)
    return written
