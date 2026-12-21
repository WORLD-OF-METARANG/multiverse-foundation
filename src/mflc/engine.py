"""Stateless In-Memory Real-Time Presence Micro-Engine & Compact Binary Wire Framing.

Implements the Multiverse Foundation philosophy ("Foundation > Persistence"):
worlds materialize on entry and cleanly evaporate when the last actor leaves.
"""

from __future__ import annotations

import struct
from typing import Any

FRAME_MAGIC = b"MFL1"
OP_TO_CODE = {"enter": 1, "pulse": 2, "shift": 3, "leave": 4}
CODE_TO_OP = {v: k for k, v in OP_TO_CODE.items()}


def crc16_ccitt(data: bytes) -> int:
    """Deterministic CRC-16/CCITT-FALSE checksum for MCU/IoT binary frames."""
    crc = 0xFFFF
    for byte in data:
        crc ^= byte << 8
        for _ in range(8):
            crc = ((crc << 1) ^ 0x1021) & 0xFFFF if (crc & 0x8000) else (crc << 1) & 0xFFFF
    return crc


def encode_binary_frame(signal: dict[str, Any]) -> bytes:
    """Encode a presence signal into a compact zero-overhead MFL1 binary frame."""
    op_code = OP_TO_CODE[signal["op"]]
    actor_b = str(signal["actor"]).encode("utf-8")[:64]
    world_b = str(signal.get("world") or "").encode("utf-8")[:64]
    pos = signal.get("pos") or [0.0, 0.0, 0.0]
    look = signal.get("look") or [0.0, 0.0, 0.0]
    header = struct.pack(
        "!4sBBB6f",
        FRAME_MAGIC,
        op_code,
        len(actor_b),
        len(world_b),
        float(pos[0]),
        float(pos[1]),
        float(pos[2]),
        float(look[0]),
        float(look[1]),
        float(look[2]),
    )
    body = header + actor_b + world_b
    return body + struct.pack("!H", crc16_ccitt(body))


def decode_binary_frame(frame: bytes) -> dict[str, Any]:
    """Decode and CRC-verify an MFL1 binary presence frame."""
    fixed_sz = struct.calcsize("!4sBBB6f")
    if len(frame) < fixed_sz + 2:
        raise ValueError("MFL1 frame truncated.")
    body, (rx_crc,) = frame[:-2], struct.unpack("!H", frame[-2:])
    if crc16_ccitt(body) != rx_crc:
        raise ValueError("MFL1 frame CRC16 mismatch.")
    magic, op_code, alen, wlen, px, py, pz, lx, ly, lz = struct.unpack("!4sBBB6f", body[:fixed_sz])
    if magic != FRAME_MAGIC or op_code not in CODE_TO_OP:
        raise ValueError("Invalid MFL1 magic or opcode.")
    actor = body[fixed_sz : fixed_sz + alen].decode("utf-8")
    world = body[fixed_sz + alen : fixed_sz + alen + wlen].decode("utf-8")
    out: dict[str, Any] = {
        "op": CODE_TO_OP[op_code],
        "actor": actor,
        "pos": [round(px, 4), round(py, 4), round(pz, 4)],
        "look": [round(lx, 4), round(ly, 4), round(lz, 4)],
    }
    if world:
        out["world"] = world
    return out


class PresenceEngine:
    """Ephemeral in-memory presence router with zero database dependencies."""

    def __init__(self) -> None:
        self.world_blueprints: dict[str, dict[str, Any]] = {}
        self.active_worlds: dict[str, dict[str, dict[str, Any]]] = {}
        self.actor_world: dict[str, str] = {}

    def load_ir(self, ir: dict[str, Any]) -> list[dict[str, Any]]:
        for w in ir.get("worlds", []):
            self.world_blueprints[w["name"]] = w
        return [self.apply_signal(sig) for sig in ir.get("signals", [])]

    def apply_signal(self, signal: dict[str, Any]) -> dict[str, Any]:
        op = signal["op"]
        actor = signal["actor"]
        if op in {"enter", "shift"}:
            target = signal.get("world", "")
            if target not in self.world_blueprints:
                raise KeyError(f"Unknown world `{target}`.")
            if op == "shift" and actor in self.actor_world:
                self._remove_actor(actor)
            spawn = signal.get("pos") or self.world_blueprints[target]["space"].get("spawn", [0.0, 0.0, 0.0])
            self.active_worlds.setdefault(target, {})[actor] = {
                "pos": list(spawn),
                "look": list(signal.get("look") or [0.0, 0.0, 0.0]),
                "state": signal.get("state") or "present",
            }
            self.actor_world[actor] = target
            return {"event": op, "actor": actor, "world": target, "peers": len(self.active_worlds[target])}
        if op == "pulse":
            world = self.actor_world.get(actor)
            if not world:
                raise KeyError(f"Actor `{actor}` is not present in any world.")
            rec = self.active_worlds[world][actor]
            if "pos" in signal:
                rec["pos"] = list(signal["pos"])
            if "look" in signal:
                rec["look"] = list(signal["look"])
            if "state" in signal:
                rec["state"] = signal["state"]
            return {"event": "pulse", "actor": actor, "world": world, "state": rec["state"]}
        if op == "leave":
            prev = self._remove_actor(actor)
            return {"event": "leave", "actor": actor, "world": prev, "evaporated": prev not in self.active_worlds}
        raise ValueError(f"Unsupported signal op `{op}`.")

    def _remove_actor(self, actor: str) -> str:
        world = self.actor_world.pop(actor, "")
        if world and world in self.active_worlds:
            self.active_worlds[world].pop(actor, None)
            if not self.active_worlds[world]:
                del self.active_worlds[world]
        return world
