"""Deterministic CI workflow & governance non-regression tests (MR-RCA-MULTIVERSE-FOUNDATION-3 / AUD-04)."""

from __future__ import annotations

import json
from pathlib import Path
import re

REPO_ROOT = Path(__file__).resolve().parents[1]
WORKFLOW_PATH = REPO_ROOT / ".github" / "workflows" / "metarang-core.yml"
EXPECTED_JOBS = (
    "governance",
    "auto-ci",
    "domain-pr-gates",
    "security-gate",
    "arbitration-gate",
    "ai-spec-gate",
    "semantic-release",
    "issue-guard",
)


def _extract_job_blocks(workflow_text: str) -> dict[str, str]:
    lines = workflow_text.splitlines()
    jobs_idx = next((i for i, ln in enumerate(lines) if ln.strip() == "jobs:"), -1)
    assert jobs_idx >= 0, "metarang-core.yml must declare top-level jobs:"

    job_starts: list[tuple[str, int]] = []
    for idx in range(jobs_idx + 1, len(lines)):
        m = re.match(r"^  ([a-z0-9-]+):\s*$", lines[idx])
        if m:
            job_starts.append((m.group(1), idx))

    blocks: dict[str, str] = {}
    for pos, (name, start) in enumerate(job_starts):
        end = job_starts[pos + 1][1] if pos + 1 < len(job_starts) else len(lines)
        blocks[name] = "\n".join(lines[start:end])
    return blocks


def test_metarang_core_enforces_root_default_deny_and_job_least_privilege() -> None:
    text = WORKFLOW_PATH.read_text(encoding="utf-8")
    before_jobs = text.split("\njobs:\n", 1)[0]
    assert re.search(r"^permissions:\s*\{\}\s*$", before_jobs, re.MULTILINE), (
        "Workflow root must declare default-deny 'permissions: {}'"
    )
    assert re.search(r"^\s+issues:\s*\n\s+types:\s*\[opened,\s*reopened\]", before_jobs, re.MULTILINE)

    blocks = _extract_job_blocks(text)
    assert tuple(blocks.keys()) == EXPECTED_JOBS
    for job_name, block in blocks.items():
        assert re.search(r"^    permissions:\s*$", block, re.MULTILINE), (
            f"Job '{job_name}' must declare explicit job-level permissions"
        )


def test_direct_push_post_merge_doc_sync_absent_to_prevent_gh006() -> None:
    text = WORKFLOW_PATH.read_text(encoding="utf-8")
    blocks = _extract_job_blocks(text)
    assert "post-merge-doc-sync" not in blocks
    assert "reusable-post-merge-doc-sync" not in text
    assert not re.search(r"secrets\s*:\s*inherit\b", text, re.IGNORECASE)


def test_ai_spec_gate_wires_key_pool_and_sequential_needs() -> None:
    text = WORKFLOW_PATH.read_text(encoding="utf-8")
    ai_block = _extract_job_blocks(text)["ai-spec-gate"]
    needs_match = re.search(r"^    needs:\s*\[([^\]]+)\]", ai_block, re.MULTILINE)
    assert needs_match is not None, "ai-spec-gate must declare sequential needs list"
    needs_items = {item.strip() for item in needs_match.group(1).split(",") if item.strip()}
    assert {"governance", "security-gate"}.issubset(needs_items)
    assert "GEMINI_API_KEY: ${{ secrets.GEMINI_API_KEY }}" in ai_block
    assert "GEMINI_API_KEY_POOL: ${{ secrets.GEMINI_API_KEY_POOL }}" in ai_block


def test_constitutional_metadata_and_zero_crlf_bytes() -> None:
    dna_path = REPO_ROOT / "metarang.dna.json"
    dna = json.loads(dna_path.read_text(encoding="utf-8"))
    version_tuple = tuple(int(part) for part in str(dna["schema_version"]).split("."))
    assert version_tuple >= (2, 1, 0)
    assert dna["repo_slug"] == "multiverse-foundation"
    assert dna["license"] == "AGPL-3.0-only"

    checked_paths = (
        WORKFLOW_PATH,
        dna_path,
        REPO_ROOT / ".gitattributes",
        REPO_ROOT / "AGENTS.md",
        REPO_ROOT / "GEMINI.md",
        REPO_ROOT / "LICENSE",
        REPO_ROOT / "docs" / "tasks" / "MR-RCA-MULTIVERSE-FOUNDATION-3" / "README.md",
        Path(__file__).resolve(),
    )
    for path in checked_paths:
        assert path.is_file(), f"Missing mandatory file: {path.relative_to(REPO_ROOT)}"
        raw = path.read_bytes()
        assert b"\r" not in raw, f"CRLF/CR byte detected in {path.relative_to(REPO_ROOT)}"

    gitattributes = (REPO_ROOT / ".gitattributes").read_text(encoding="utf-8")
    assert "* text=auto eol=lf" in gitattributes
