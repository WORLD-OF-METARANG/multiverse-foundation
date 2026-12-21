"""Unit tests for MFL parser, IR validator, PresenceEngine, binary framing & <1,000 LOC guardrail."""

from __future__ import annotations

from pathlib import Path
import pytest

from mflc import (
    MflSyntaxError,
    PresenceEngine,
    decode_binary_frame,
    encode_binary_frame,
    parse_mfl,
)

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_core_compiler_under_1000_loc() -> None:
    """Enforce the constitutional <1,000 LOC budget for src/mflc/."""
    py_files = sorted((REPO_ROOT / "src" / "mflc").glob("*.py"))
    assert py_files, "Expected src/mflc/*.py files"
    total_loc = sum(len(p.read_text(encoding="utf-8").splitlines()) for p in py_files)
    assert total_loc < 1000, f"mflc core exceeded 1,000 LOC budget: {total_loc}"


def test_parse_canonical_seed_world_and_signals() -> None:
    src = (REPO_ROOT / "examples" / "zero_gravity_station.mfl").read_text(encoding="utf-8")
    ir = parse_mfl(src)
    assert len(ir["worlds"]) == 2
    assert ir["worlds"][0]["name"] == "zero_gravity_station"
    assert ir["worlds"][0]["laws"]["gravity"] == [0, 0, 0]
    assert ir["worlds"][0]["laws"]["max_speed"] == 50
    assert ir["worlds"][0]["space"]["spawn"] == [0.0, 2.0, 0.0]
    assert len(ir["signals"]) == 4
    assert len(ir["ir_sha256"]) == 64


def test_parser_rejects_malformed_world_or_unknown_device() -> None:
    with pytest.raises(MflSyntaxError):
        parse_mfl("world 123bad {\n}\n")
    with pytest.raises(MflSyntaxError):
        parse_mfl('world ok {\n  device "tier99-invalid"\n}\n')
    with pytest.raises(MflSyntaxError):
        parse_mfl("!explode @user_1\n")


def test_stateless_presence_engine_evaporates_empty_world() -> None:
    src = (REPO_ROOT / "examples" / "zero_gravity_station.mfl").read_text(encoding="utf-8")
    ir = parse_mfl(src)
    engine = PresenceEngine()
    events = engine.load_ir(ir)
    assert [e["event"] for e in events] == ["enter", "pulse", "shift", "leave"]
    assert events[-1]["evaporated"] is True
    assert engine.active_worlds == {}
    assert engine.actor_world == {}


def test_binary_frame_roundtrip_and_crc_tamper_detection() -> None:
    sig = {
        "op": "pulse",
        "actor": "@citizen_2000001",
        "world": "zero_gravity_station",
        "pos": [4.2, 5.0, -1.8],
        "look": [0.0, 90.0, 0.0],
    }
    frame = encode_binary_frame(sig)
    assert frame.startswith(b"MFL1")
    decoded = decode_binary_frame(frame)
    assert decoded["op"] == "pulse"
    assert decoded["actor"] == "@citizen_2000001"
    assert decoded["world"] == "zero_gravity_station"
    assert pytest.approx(decoded["pos"], abs=1e-3) == [4.2, 5.0, -1.8]

    tampered = bytearray(frame)
    tampered[-3] ^= 0xFF
    with pytest.raises(ValueError, match="CRC16"):
        decode_binary_frame(bytes(tampered))
