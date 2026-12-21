"""Unit tests for 4-Tier IoT Device Tool Synthesizer, CLI, and 41-Repo Commonality Extractor."""

from __future__ import annotations

import json
from pathlib import Path
import pytest

from mflc import DEVICE_PROFILES, extract_repo_commonality, parse_mfl, synthesize_device_tool, write_mfl_bundle
from mflc.cli import main as cli_main

REPO_ROOT = Path(__file__).resolve().parents[1]


def _seed_ir() -> dict:
    return parse_mfl((REPO_ROOT / "examples" / "zero_gravity_station.mfl").read_text(encoding="utf-8"))


def test_tier1_mcu_c99_zero_malloc_synthesis() -> None:
    res = synthesize_device_tool(_seed_ir(), "tier1-mcu-c99", target_mcu="esp32")
    assert res["profile"]["tier"] == 1
    assert res["profile"]["heap_allocation_allowed"] is False
    header = res["files"]["mfl_agent_zero_gravity_station.h"]
    assert "#ifndef MFL_AGENT_ZERO_GRAVITY_STATION_H" in header
    assert "mfl_crc16_ccitt" in header
    assert "malloc(" not in header
    assert "free(" not in header


def test_tier2_gateway_ring_buffer_synthesis() -> None:
    res = synthesize_device_tool(_seed_ir(), "tier2-gateway-edge")
    assert res["profile"]["tier"] == 2
    c_src = res["files"]["mfl_gateway_bridge_zero_gravity_station.c"]
    spec = json.loads(res["files"]["mfl_gateway_bridge_zero_gravity_station.json"])
    assert "mfl_ring_enqueue" in c_src
    assert "mfl_ring_dequeue" in c_src
    assert spec["ring_capacity_frames"] == 256
    assert "openwrt" in spec["targets"]


def test_tier3_web_wasm_ts_downgrade_synthesis() -> None:
    res = synthesize_device_tool(_seed_ir(), "tier3-web-wasm-ts")
    assert res["profile"]["tier"] == 3
    ts = res["files"]["mflClient_zero_gravity_station.ts"]
    assert '"HTTP/3", "WebSocket", "HTTP/1.1"' in ts
    assert "negotiateMflTransport" in ts


def test_tier4_unity_csharp_and_mcp_tool_synthesis() -> None:
    res = synthesize_device_tool(_seed_ir(), "tier4-spatial-unity-mcp")
    assert res["profile"]["tier"] == 4
    cs = res["files"]["MflZeroGravityStationClient.cs"]
    mcp = json.loads(res["files"]["mfl_mcp_tools_zero_gravity_station.json"])
    assert "namespace WorldOfMetaRang.Mfl" in cs
    assert mcp["mcp_tools"][0]["name"] == "mfl_presence_pulse_zero_gravity_station"


def test_cli_validate_and_synthesize(tmp_path: Path) -> None:
    example = REPO_ROOT / "examples" / "zero_gravity_station.mfl"
    assert cli_main(["validate", str(example)]) == 0
    for prof in DEVICE_PROFILES:
        out_dir = tmp_path / prof
        assert cli_main(["synthesize", str(example), "--device-profile", prof, "--out-dir", str(out_dir)]) == 0
        assert any(out_dir.iterdir())


def test_commonality_extractor_and_bundle_writer(tmp_path: Path) -> None:
    fake_org = tmp_path / "org"
    (fake_org / "code-graph" / "snapshots" / "repos").mkdir(parents=True)
    (fake_org / "code-graph" / "snapshots" / "repos" / "demo-repo.symbols.json").write_text(
        json.dumps({"symbols": [{"name": "initAgent"}, {"name": "syncWorld"}]}),
        encoding="utf-8",
    )
    (fake_org / "audit-engine" / "catalog" / "ai-mcp-graph" / "demo-repo").mkdir(parents=True)
    (fake_org / "audit-engine" / "catalog" / "ai-mcp-graph" / "demo-repo" / "technical-analysis.json").write_text(
        json.dumps({
            "metadata": {"science_branch": "ai-mcp-graph", "audit_readiness_pct": 82.0},
            "ast_metrics": {"test_case_count": 0, "source_and_workflow_loc": 420},
            "security_findings": [{"severity": "CRITICAL"}, {"severity": "HIGH"}],
        }),
        encoding="utf-8",
    )
    bundle = extract_repo_commonality(fake_org, "demo-repo")
    assert bundle["audit_bottlenecks"]["bottleneck_score"] > 50.0
    assert bundle["wave_plan"]["auto_spawn_enabled"] is False
    assert bundle["wave_plan"]["max_wave_fanout"] == 16
    written = write_mfl_bundle(tmp_path / "out", bundle)
    assert len(written) == 4
    ir = parse_mfl((tmp_path / "out" / ".mfl" / "manifest.mfl").read_text(encoding="utf-8"))
    assert ir["worlds"][0]["name"] == "demo_repo"


def test_unsupported_profile_raises() -> None:
    with pytest.raises(ValueError, match="Unsupported device profile"):
        synthesize_device_tool(_seed_ir(), "tier9-unknown")
