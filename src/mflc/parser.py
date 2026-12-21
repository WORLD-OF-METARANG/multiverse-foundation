"""Declarative MFL (.mfl) Micro-Parser & Deterministic IR Validator."""

from __future__ import annotations

import hashlib
import json
import re
from typing import Any

MFL_VERSION = "0.2.0"
WORLD_NAME_RE = re.compile(r"^[a-zA-Z_][a-zA-Z0-9_-]{0,63}$")
ACTOR_RE = re.compile(r"^@[a-zA-Z0-9_.-]{1,64}$")
CALL_RE = re.compile(r"([a-zA-Z_][a-zA-Z0-9_.-]*)\(([^)]*)\)")
QUOTED_RE = re.compile(r'"([^"]*)"')
VALID_TIERS = frozenset({
    "tier1-mcu-c99",
    "tier2-gateway-edge",
    "tier3-web-wasm-ts",
    "tier4-spatial-unity-mcp",
})


class MflSyntaxError(ValueError):
    """Raised when MFL source violates grammar or IR schema invariants."""


def _parse_scalar(raw: str) -> Any:
    tok = raw.strip()
    if len(tok) >= 2 and tok[0] == '"' and tok[-1] == '"':
        return tok[1:-1]
    low = tok.lower()
    if low == "true":
        return True
    if low == "false":
        return False
    try:
        return int(tok) if re.fullmatch(r"-?\d+", tok) else float(tok)
    except ValueError:
        return tok


def _parse_arg_list(arg_str: str) -> Any:
    parts = [p.strip() for p in arg_str.split(",") if p.strip()]
    if not parts:
        return []
    if all(":" in p for p in parts):
        out: dict[str, Any] = {}
        for p in parts:
            k, v = p.split(":", 1)
            out[k.strip()] = _parse_scalar(v)
        return out
    vals = [_parse_scalar(p) for p in parts]
    return vals[0] if len(vals) == 1 else vals


def _parse_vec3(raw: Any, label: str, line_no: int) -> list[float]:
    if not isinstance(raw, list) or len(raw) != 3 or not all(isinstance(v, (int, float)) for v in raw):
        raise MflSyntaxError(f"Line {line_no}: `{label}` expects 3 numeric coordinates.")
    return [float(v) for v in raw]


def _parse_signal(line: str, line_no: int) -> dict[str, Any]:
    tokens = line.split()
    if len(tokens) < 2:
        raise MflSyntaxError(f"Line {line_no}: incomplete signal `{line}`.")
    op = tokens[0][1:].lower()
    actor = tokens[1]
    if op not in {"enter", "pulse", "shift", "leave"}:
        raise MflSyntaxError(f"Line {line_no}: unknown signal `!{op}`.")
    if not ACTOR_RE.match(actor):
        raise MflSyntaxError(f"Line {line_no}: invalid actor `{actor}`.")
    sig: dict[str, Any] = {"op": op, "actor": actor}
    if op in {"enter", "shift"}:
        m = re.search(r"->\s*([a-zA-Z_][a-zA-Z0-9_-]*)", line)
        if not m:
            raise MflSyntaxError(f"Line {line_no}: `!{op}` requires `-> <world>`.")
        sig["world"] = m.group(1)
    for cname, cargs in CALL_RE.findall(line):
        parsed = _parse_arg_list(cargs)
        if cname in {"at", "pos"}:
            sig["pos"] = _parse_vec3(parsed, cname, line_no)
        elif cname == "look":
            sig["look"] = _parse_vec3(parsed, "look", line_no)
        elif cname == "state":
            sig["state"] = str(parsed)
    return sig


def parse_mfl(source: str) -> dict[str, Any]:
    """Parse MFL source text into deterministic validated IR dictionary."""
    worlds: list[dict[str, Any]] = []
    signals: list[dict[str, Any]] = []
    current: dict[str, Any] | None = None

    for idx, raw_line in enumerate(source.splitlines(), start=1):
        line = raw_line.split("#", 1)[0].strip()
        if not line:
            continue
        if current is None:
            if line.startswith("world "):
                m = re.match(r"^world\s+([a-zA-Z_][a-zA-Z0-9_-]*)\s*\{$", line)
                if not m:
                    raise MflSyntaxError(f"Line {idx}: malformed world header `{line}`.")
                current = {
                    "name": m.group(1),
                    "laws": {},
                    "space": {"asset_uri": "", "spawn": [0.0, 0.0, 0.0]},
                    "plugins": [],
                    "contracts": [],
                    "devices": [],
                }
            elif line.startswith("!"):
                signals.append(_parse_signal(line, idx))
            else:
                raise MflSyntaxError(f"Line {idx}: unexpected top-level statement `{line}`.")
        else:
            if line == "}":
                worlds.append(current)
                current = None
                continue
            head, _, rest = line.partition(" ")
            rest = rest.strip()
            if head == "law":
                calls = CALL_RE.findall(rest)
                if not calls:
                    raise MflSyntaxError(f"Line {idx}: empty law directive.")
                for k, v in calls:
                    current["laws"][k] = _parse_arg_list(v)
            elif head == "space":
                qm = QUOTED_RE.search(rest)
                if qm:
                    current["space"]["asset_uri"] = qm.group(1)
                for k, v in CALL_RE.findall(rest):
                    if k == "spawn":
                        current["space"]["spawn"] = _parse_vec3(_parse_arg_list(v), "spawn", idx)
            elif head == "use":
                calls = CALL_RE.findall(rest)
                if calls:
                    mod, raw_args = calls[0]
                    parsed = _parse_arg_list(raw_args)
                    params = parsed if isinstance(parsed, dict) else {"value": parsed}
                    current["plugins"].append({"module": mod, "params": params})
                else:
                    current["plugins"].append({"module": rest, "params": {}})
            elif head == "contract":
                qm = QUOTED_RE.search(rest)
                current["contracts"].append(qm.group(1) if qm else rest)
            elif head == "device":
                qm = QUOTED_RE.search(rest)
                raw_dev = qm.group(1) if qm else rest
                for d in [p.strip() for p in raw_dev.split(",") if p.strip()]:
                    if d not in current["devices"]:
                        current["devices"].append(d)
            else:
                raise MflSyntaxError(f"Line {idx}: unknown world directive `{head}`.")

    if current is not None:
        raise MflSyntaxError(f"Unterminated world block `{current['name']}`.")

    payload = {"mfl_version": MFL_VERSION, "worlds": worlds, "signals": signals}
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    payload["ir_sha256"] = hashlib.sha256(canonical).hexdigest()
    validate_ir(payload)
    return payload


def validate_ir(ir: dict[str, Any]) -> list[str]:
    """Validate an MFL IR dictionary; raises MflSyntaxError on schema violations."""
    errors: list[str] = []
    if not isinstance(ir, dict):
        raise MflSyntaxError("IR root must be an object.")
    for req in ("mfl_version", "worlds", "signals", "ir_sha256"):
        if req not in ir:
            errors.append(f"Missing required IR field `{req}`.")
    seen_worlds: set[str] = set()
    for w in ir.get("worlds", []):
        name = str(w.get("name", ""))
        if not WORLD_NAME_RE.match(name):
            errors.append(f"Invalid world identifier `{name}`.")
        if name in seen_worlds:
            errors.append(f"Duplicate world definition `{name}`.")
        seen_worlds.add(name)
        for dev in w.get("devices", []):
            if dev not in VALID_TIERS:
                errors.append(f"World `{name}` references unknown device profile `{dev}`.")
        spawn = (w.get("space") or {}).get("spawn", [0.0, 0.0, 0.0])
        if not isinstance(spawn, list) or len(spawn) != 3:
            errors.append(f"World `{name}` spawn must be a 3-element vector.")
    for sig in ir.get("signals", []):
        if sig.get("op") not in {"enter", "pulse", "shift", "leave"}:
            errors.append(f"Unsupported signal op `{sig.get('op')}`.")
        if not ACTOR_RE.match(str(sig.get("actor", ""))):
            errors.append(f"Invalid actor `{sig.get('actor')}`.")
    if errors:
        raise MflSyntaxError("; ".join(errors))
    return []
