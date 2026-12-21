"""Command-line interface for the `mflc` Micro-Compiler & IoT Synthesizer."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .commonality_analyzer import extract_repo_commonality, write_mfl_bundle
from .parser import parse_mfl
from .synthesizer import DEVICE_PROFILES, synthesize_device_tool


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="mflc", description="MFL Micro-Compiler & 4-Tier IoT Synthesizer")
    sub = p.add_subparsers(dest="cmd", required=True)

    p_parse = sub.add_parser("parse", help="Parse an .mfl file to canonical IR JSON")
    p_parse.add_argument("file", type=Path)

    p_val = sub.add_parser("validate", help="Validate an .mfl file against MFL IR schema rules")
    p_val.add_argument("file", type=Path)

    p_syn = sub.add_parser("synthesize", help="Synthesize 4-tier IoT/Multiverse device bindings")
    p_syn.add_argument("file", type=Path)
    p_syn.add_argument("--device-profile", required=True, choices=sorted(DEVICE_PROFILES.keys()))
    p_syn.add_argument("--target-mcu", default="esp32")
    p_syn.add_argument("--out-dir", type=Path, default=None)

    p_ext = sub.add_parser("extract", help="Generate standardized .mfl/ bundle for a repository")
    p_ext.add_argument("--org-root", type=Path, required=True)
    p_ext.add_argument("--repo", required=True)
    p_ext.add_argument("--out-dir", type=Path, required=True)
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.cmd in {"parse", "validate"}:
        ir = parse_mfl(args.file.read_text(encoding="utf-8"))
        if args.cmd == "parse":
            print(json.dumps(ir, indent=2))
        else:
            print(f"OK: {args.file} ({len(ir['worlds'])} worlds, {len(ir['signals'])} signals, sha256={ir['ir_sha256'][:12]})")
        return 0
    if args.cmd == "synthesize":
        ir = parse_mfl(args.file.read_text(encoding="utf-8"))
        res = synthesize_device_tool(ir, args.device_profile, target_mcu=args.target_mcu)
        if args.out_dir:
            args.out_dir.mkdir(parents=True, exist_ok=True)
            for fname, content in res["files"].items():
                (args.out_dir / fname).write_text(content, encoding="utf-8", newline="\n")
        print(json.dumps({"profile": res["profile"]["profile_id"], "files": sorted(res["files"].keys())}, indent=2))
        return 0
    if args.cmd == "extract":
        bundle = extract_repo_commonality(args.org_root, args.repo)
        written = write_mfl_bundle(args.out_dir, bundle)
        print(json.dumps({"repo": args.repo, "written": [str(p) for p in written]}, indent=2))
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
