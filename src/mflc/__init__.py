"""MFL (Multiverse Foundation Language) Micro-Compiler & 4-Tier IoT Synthesizer.

License: GNU AGPL-3.0-only (WORLD-OF-METARANG/multiverse-foundation · REPO-041).
Zero heavy external dependencies; pure Python 3.11+ standard library (<1,000 LOC).
"""

from __future__ import annotations

__version__ = "0.2.0"

from .commonality_analyzer import extract_repo_commonality, write_mfl_bundle
from .engine import PresenceEngine, decode_binary_frame, encode_binary_frame
from .parser import MflSyntaxError, parse_mfl, validate_ir
from .synthesizer import DEVICE_PROFILES, synthesize_device_tool

__all__ = [
    "__version__",
    "DEVICE_PROFILES",
    "MflSyntaxError",
    "PresenceEngine",
    "decode_binary_frame",
    "encode_binary_frame",
    "extract_repo_commonality",
    "parse_mfl",
    "synthesize_device_tool",
    "validate_ir",
    "write_mfl_bundle",
]
