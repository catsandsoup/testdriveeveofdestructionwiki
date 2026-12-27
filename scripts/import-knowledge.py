#!/usr/bin/env python3
"""Dual-repo technical knowledge importer and structured corpus generator.

Imports verified Markdown specifications and generates structured technical
references from:
  - eod-recomp (main): native PC/Mac remaster, C++20 core/cooker, decomp,
    symbols/HLE, formats, online multiplayer, Paint Shop, Workshop, World Editor,
    MCP QA tools, and release history.
  - eod-recomp-shadows (pbr-layer2a): PBR/HDR/shadows graphics remaster,
    pre-VU1/GS delivery boundary audit, and the 3,961-entry asset remaster manifest.
  - eod-mods (optional): live published Workshop mod catalog.

Outputs clean MDX-1-safe Markdown under docs/<domain>/, provenance in
knowledge-manifest.json, Docusaurus sidebars.js, static/raw/ Markdown mirrors,
static/knowledge-index.json, static/asset-remaster-manifest.json, static/llms.txt,
and static/llms-full.txt.

Never copies game executables, disc images, extracted game assets, generated
recompiled C sources, or private local paths.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import re
import shutil
import subprocess
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
from typing import Any

SITE_BASE = "https://catsandsoup.github.io/testdriveeveofdestructionwiki"

DOMAINS = [
    ("retail", "Retail Game Data & Formats", 2),
    ("decomp", "Decompiled Subsystems", 3),
    ("engine", "Native Engine, UI & Online", 4),
    ("remaster", "PBR Graphics Remaster", 5),
    ("modding", "Modding, Workshop & Editor", 6),
]

# Explicit routing of Markdown docs from eod-recomp/docs/ into clean domains.
MAIN_DOC_ROUTES: dict[str, tuple[str, str, str]] = {
    # filename -> (domain, subcategory, evidence_label)
    "RETAIL_EVENTS.md": ("retail", "tracks-and-events", "verified-retail-data"),
    "CPP20_ARCHITECTURE_SPEC.md": ("engine", "architecture-and-core", "active-architecture-spec"),
    "128_CAR_ACCEPTANCE.md": ("engine", "scaling-and-performance", "acceptance-spec"),
    "MP_LOBBY_SPEC.md": ("engine", "online-multiplayer", "implementation-spec"),
    "UNIFIED_UI_HANDOFF.md": ("engine", "unified-ui", "implementation-spec"),
    "UNIFIED_UI_ACCEPTANCE.md": ("engine", "unified-ui", "acceptance-spec"),
    "UNIFIED_UI_QUALITY.md": ("engine", "unified-ui", "quality-spec"),
    "PAINT_SHOP_IMPLEMENTATION_SPEC.md": ("engine", "paint-shop", "implementation-spec"),
    "PAINT_SHOP_INTERACTION_SPEC.md": ("engine", "paint-shop", "interaction-spec"),
    "PAINT_SHOP_ACCEPTANCE.md": ("engine", "paint-shop", "acceptance-spec"),
    "PAINT_SHOP_PIXEL_CONFORMANCE.md": ("engine", "paint-shop", "conformance-spec"),
    "PAINT_SHOP_COMPETITIVE_RESEARCH.md": ("engine", "paint-shop", "design-research"),
    "WORKSHOP_SPEC.md": ("modding", "workshop-and-distribution", "implementation-spec"),
    "PUBLISH_MODS.md": ("modding", "workshop-and-distribution", "publishing-workflow"),
    "EOD_WORLD_EDITOR_ORCHESTRATOR_SPEC.md": ("modding", "world-editor", "architecture-spec"),
    "NASCAR_TRACK_MODS_SPEC.md": ("modding", "nascar-pipelines", "implementation-spec"),
    "NASCAR_CAR_MODS_SPEC.md": ("modding", "nascar-pipelines", "implementation-spec"),
}

SHADOWS_DOC_ROUTES: dict[str, tuple[str, str, str, str]] = {
    # source_filename -> (dest_filename, domain, subcategory, evidence_label)
    "wreckfest2_deep_audit_and_plan.md": (
        "WRECKFEST2_DEEP_AUDIT_AND_PLAN.md",
        "remaster",
        "audit-and-architecture",
        "code-audit-and-roadmap",
    ),
}

DOMAIN_ORDER = {d: i for i, (d, _, _) in enumerate(DOMAINS)}


def git(repo: Path, *argv: str) -> str:
    p = subprocess.run(["git", "-C", str(repo), *argv], capture_output=True, text=True)
    return p.stdout.strip() if p.returncode == 0 else "unavailable"


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_files(paths: list[Path]) -> str:
    h = hashlib.sha256()
    for p in paths:
        h.update(p.name.encode("utf-8"))
        h.update(b"\0")
        h.update(p.read_bytes())
        h.update(b"\0")
    return h.hexdigest()


def sanitize_prose(text: str) -> str:
    """Remove private local paths, UUIDs, and internal agent-only annotations."""
    text = text.replace("\r\n", "\n")
    # Remove personal/local filesystem paths.
    text = re.sub(r"(?i)(?:/Users/[^/\s`)\"']+/[A-Za-z0-9._/@~+-]+)", "[local path omitted]", text)
    text = re.sub(r"(?i)(?:/private/tmp|/tmp)/[^\s`)\"']+", "[temp path omitted]", text)
    text = re.sub(r"(?i)[A-Z]:\\Users\\[^\s`)\"']+", "[local path omitted]", text)
    # Strip internal "(agent-only)" / "(agent doc)" title tags for public technical reference.
    text = re.sub(r"\s*\(agent-only\)", "", text, flags=re.I)
    text = re.sub(r"\s*\(agent doc\)", "", text, flags=re.I)
    text = re.sub(r"(?im)^Audience:\s*LLM agents only\.[^\n]*\n?", "", text)
    # Normalize UUID session IDs if any appear outside mod catalog IDs.
    text = re.sub(
        r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b",
        "[id omitted]",
        text,
        flags=re.I,
    )
    # Remove HTML comments that break MDX 1 outside code fences.
    out_lines: list[str] = []
    in_fence = False
    for line in text.splitlines():
        if re.match(r"^\s*(```|~~~)", line):
            in_fence = not in_fence
            out_lines.append(line)
            continue
        if not in_fence:
            line = re.sub(r"<!--.*?-->", "", line)
        out_lines.append(line)
    return "\n".join(out_lines) + "\n"


def escape_mdx1(text: str, source: Path | None, dest: Path, mapping: dict[Path, Path]) -> str:
    """Make arbitrary Markdown 100% safe for Docusaurus 2.4.3 / MDX 1."""
    out: list[str] = []
    fence_char: str | None = None
    fence_len = 0

    for line in text.splitlines():
        m_fence = re.match(r"^\s*(`{3,}|~{3,})", line)
        if m_fence:
            marker = m_fence.group(1)
            if fence_char is None:
                fence_char = marker[0]
                fence_len = len(marker)
            elif marker[0] == fence_char and len(marker) >= fence_len and line.strip() == marker:
                fence_char = None
                fence_len = 0
            out.append(line.rstrip())
            continue

        if fence_char is None:
            # Split by inline code spans so backtick contents stay verbatim.
            parts = re.split(r"(`+[^`]*`+)", line)
            fixed_parts: list[str] = []
            for p in parts:
                if p.startswith("`"):
                    fixed_parts.append(p)
                else:
                    # Escape <, {, } in prose so MDX 1 never parses them as JSX.
                    p = p.replace("<", "&lt;")
                    p = p.replace("{", "&#123;").replace("}", "&#125;")
                    fixed_parts.append(p)
            line = "".join(fixed_parts)

        out.append(line.rstrip())

    text = "\n".join(out).rstrip() + "\n"

    # Rewrite relative links cleanly so Docusaurus link checker never fails.
    def rewrite_link(m: re.Match[str]) -> str:
        prefix = m.group(1)
        target = m.group(2).strip()
        if target.startswith(("http://", "https://", "#", "mailto:", "pathname:///")):
            return m.group(0)
        if source is not None:
            raw_target, _, anchor = target.partition("#")
            resolved = (source.parent / raw_target).resolve()
            if resolved in mapping:
                rel = os.path.relpath(mapping[resolved], dest.parent).replace("\\", "/")
                return f"{prefix}({rel}{'#' + anchor if anchor else ''})"
        # Convert image links to non-existent local assets into plain references.
        if prefix.startswith("!"):
            alt = prefix[2:-1] or "image"
            return f"*[{alt}]* (`{target}`, source checkout)"
        return f"{prefix} (`{target}`, source checkout)"

    # Only rewrite links outside fenced code blocks (and not inside inline code spans).
    # Note: link labels can contain backticks like [`foo.csv`](foo.csv), so match links
    # BEFORE standalone inline code spans in one left-to-right regex pass.
    link_or_code = re.compile(r"(!?\[(?:`[^`]*`|[^\]`])*\])\(([^)\s]+)\)|(`+[^`]*`+)")

    def replace_token(m: re.Match[str]) -> str:
        if m.group(3) is not None:
            return m.group(3)
        return rewrite_link(m)

    final_lines: list[str] = []
    fence_char = None
    fence_len = 0
    for line in text.splitlines():
        m_fence = re.match(r"^\s*(`{3,}|~{3,})", line)
        if m_fence:
            marker = m_fence.group(1)
            if fence_char is None:
                fence_char = marker[0]
                fence_len = len(marker)
            elif marker[0] == fence_char and len(marker) >= fence_len and line.strip() == marker:
                fence_char = None
                fence_len = 0
            final_lines.append(line)
            continue
        if fence_char is None:
            line = link_or_code.sub(replace_token, line)
        final_lines.append(line)

    return "\n".join(final_lines).rstrip() + "\n"


def ensure_h1(content: str, fallback_title: str) -> tuple[str, str]:
    lines = content.splitlines()
    for i, line in enumerate(lines):
        if line.startswith("# "):
            title = line[2:].strip()
            # Move H1 to top if preceded only by blank lines
            if all(not l.strip() for l in lines[:i]):
                rest = "\n".join(lines[i + 1 :]).lstrip("\n")
                return title, f"# {title}\n\n{rest}\n"
            return title, content
    return fallback_title, f"# {fallback_title}\n\n{content.lstrip()}"


def md_escape_cell(val: str) -> str:
    return val.replace("|", "\\|").replace("\n", " ").strip()


# ---------------------------------------------------------------------------
# Auto-generated reference builders (structured code/config/CSV/JSON -> MD)
# ---------------------------------------------------------------------------


def build_symbols_and_hle_md(main_repo: Path, shadows_repo: Path) -> str:
    sym_file = main_repo / "config" / "symbols.txt"
    hle_main_file = main_repo / "config" / "hle.txt"
    hle_shad_file = shadows_repo / "config" / "hle.txt"

    symbols: list[tuple[str, str, str, str]] = []
    for raw in sym_file.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        m = re.match(r"^([0-9A-Fa-f]{8})\s+(\S+)\s+\[([^\]]+)\]\s*(?:#\s*(.*))?$", line)
        if m:
            symbols.append((m.group(1).upper(), m.group(2), m.group(3), (m.group(4) or "").strip()))
        else:
            m2 = re.match(r"^([0-9A-Fa-f]{8})\s+(\S+)\s*(?:#\s*(.*))?$", line)
            if m2:
                symbols.append((m2.group(1).upper(), m2.group(2), "?", (m2.group(3) or "").strip()))

    def parse_hle(path: Path) -> list[tuple[str, str, str]]:
        out: list[tuple[str, str, str]] = []
        for raw in path.read_text(encoding="utf-8").splitlines():
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            m = re.match(r"^([0-9A-Fa-f]{8})\s+(wrap|replace)\s*(?:#\s*(.*))?$", line)
            if m:
                out.append((m.group(1).upper(), m.group(2), (m.group(3) or "").strip()))
        return out

    hle_main = parse_hle(hle_main_file)
    hle_shad = parse_hle(hle_shad_file)

    main_map = {addr: (mode, note) for addr, mode, note in hle_main}
    shad_map = {addr: (mode, note) for addr, mode, note in hle_shad}
    all_addrs = sorted(set(main_map) | set(shad_map))
    deltas: list[tuple[str, str, str]] = []
    for addr in all_addrs:
        if main_map.get(addr) != shad_map.get(addr):
            m_desc = f"`{main_map[addr][0]}` — {main_map[addr][1]}" if addr in main_map else "*(not hooked)*"
            s_desc = f"`{shad_map[addr][0]}` — {shad_map[addr][1]}" if addr in shad_map else "*(removed)*"
            deltas.append((addr, m_desc, s_desc))

    v_count = sum(1 for _, _, st, _ in symbols if st == "V")
    i_count = sum(1 for _, _, st, _ in symbols if st == "I")
    wrap_count = sum(1 for _, mode, _ in hle_main if mode == "wrap")
    rep_count = sum(1 for _, mode, _ in hle_main if mode == "replace")

    lines = [
        "# SLUS_209.10 Symbol Map & HLE Hook Registry",
        "",
        "Authoritative symbol table and runtime High-Level Emulation (HLE) hook registry extracted directly from `config/symbols.txt` and `config/hle.txt` in `eod-recomp` (`main`) and `eod-recomp-shadows` (`pbr-layer2a`).",
        "",
        "## Summary",
        "",
        "| Metric | Count | Source |",
        "| :--- | ---: | :--- |",
        f"| Named `SLUS_209.10` symbols | {len(symbols)} (`[V]` verified: {v_count}, `[I]` inferred: {i_count}) | `config/symbols.txt` |",
        f"| Runtime HLE hooks (`main`) | {len(hle_main)} (`wrap`: {wrap_count}, `replace`: {rep_count}) | `config/hle.txt` |",
        f"| Runtime HLE hooks (`pbr-layer2a`) | {len(hle_shad)} ({len(deltas)} delta entries vs `main`) | `eod-recomp-shadows/config/hle.txt` |",
        "",
    ]

    if deltas:
        lines += [
            "## Branch Delta: `pbr-layer2a` vs `main` HLE Hooks",
            "",
            "| Address | `main` (`eod-recomp`) | `pbr-layer2a` (`eod-recomp-shadows`) |",
            "| :--- | :--- | :--- |",
        ]
        for addr, m_desc, s_desc in deltas:
            lines.append(f"| `0x{addr}` | {md_escape_cell(m_desc)} | {md_escape_cell(s_desc)} |")
        lines.append("")

    lines += [
        "## Named Symbols (`config/symbols.txt`)",
        "",
        "Status tags: `[V]` = verified against disassembly/runtime behavior; `[I]` = inferred from call graph or strings.",
        "",
        "| Address | Symbol | Status | Notes |",
        "| :--- | :--- | :---: | :--- |",
    ]
    for addr, name, status, note in sorted(symbols, key=lambda x: x[0]):
        lines.append(f"| `0x{addr}` | `{md_escape_cell(name)}` | `{status}` | {md_escape_cell(note)} |")

    lines += [
        "",
        "## Runtime HLE Hooks (`config/hle.txt`)",
        "",
        "`wrap` intercepts a function while keeping the recompiled original (`f_XXXXXXXX_orig`) callable (used for `EOD_DIFF=1` parity checks and additive hooks). `replace` substitutes the native C++ implementation directly.",
        "",
        "| Address | Mode | Description / Backing Implementation |",
        "| :--- | :---: | :--- |",
    ]
    for addr, mode, note in sorted(hle_main, key=lambda x: x[0]):
        lines.append(f"| `0x{addr}` | `{mode}` | {md_escape_cell(note)} |")

    return "\n".join(lines) + "\n"


def build_binary_formats_md(main_repo: Path, shadows_repo: Path) -> str:
    retail_h = (main_repo / "src" / "cooker" / "retail_formats.h").read_text(encoding="utf-8")
    cooked_h = (main_repo / "src" / "assets" / "cooked_format.h").read_text(encoding="utf-8")
    pbr_pack = (shadows_repo / "tools" / "pbr_pack_fast.cpp").read_text(encoding="utf-8")

    # Extract schema version and Section enum entries from cooked_format.h
    m_ver = re.search(r"kAssetSchemaVersion\s*=\s*(\d+);(?:\s*//\s*(.*))?", cooked_h)
    schema_ver = m_ver.group(1) if m_ver else "unknown"
    schema_note = (m_ver.group(2) or "").strip() if m_ver else ""

    sections: list[tuple[str, str]] = []
    m_sec = re.search(r"enum class Section\s*:\s*uint32_t\s*\{(.*?)\};", cooked_h, re.S)
    if m_sec:
        for line in m_sec.group(1).splitlines():
            line = line.strip()
            if not line or line.startswith("//"):
                continue
            ms = re.match(r"^([A-Za-z0-9_]+)(?:\s*=\s*\d+)?\s*,?\s*(?://\s*(.*))?$", line)
            if ms:
                sections.append((ms.group(1), (ms.group(2) or "").strip()))

    # Extract tools/formats/*.py module docstrings
    fmt_docs: list[tuple[str, str]] = []
    fmt_dir = main_repo / "tools" / "formats"
    if fmt_dir.is_dir():
        for py in sorted(fmt_dir.glob("*.py")):
            if py.name == "__init__.py":
                continue
            src = py.read_text(encoding="utf-8")
            md = re.match(r'^\s*(?:"""(.*?)"""|\'\'\'(.*?)\'\'\')', src, re.S)
            doc = (md.group(1) or md.group(2) or "").strip() if md else ""
            if doc:
                fmt_docs.append((py.name, doc))

    # Extract top-level retail format structs from retail_formats.h
    retail_structs = re.findall(r"struct\s+([A-Za-z0-9_]+)\s*\{", retail_h)

    # Extract EODHTX2 header comments/constants from pbr_pack_fast.cpp
    has_bc7 = "EODHTX2" in pbr_pack

    lines = [
        "# Retail, Cooked & Remaster Binary Formats",
        "",
        "Authoritative binary format reference extracted from `src/cooker/retail_formats.h`, `src/assets/cooked_format.h`, `tools/formats/*.py` (`eod-recomp`), and `tools/pbr_pack_fast.cpp` (`eod-recomp-shadows`).",
        "",
        "## 1. Retail Disc Containers & Assets (`SLUS_209.10`)",
        "",
        "Parsed natively by `eod_cooker` (`src/cooker/`) with zero runtime PS2 archive overhead after cooking:",
        "",
        "| Format / Tag | Source Module | Purpose & Key Structure |",
        "| :--- | :--- | :--- |",
        "| **`0TSR` Archive (v6)** (`.RES`, `.CAR`, `.TRK`) | `src/cooker/archive.cpp` | Track, car, and shared resource containers. Directory stores per-member FourCC, version, relative offset (from `dir_offset`), size, and MSB-first CRC32 (poly `0x04C11DB7`). |",
        "| **`GRAF` / `4SPS` / `MODL`** | `src/cooker/geometry.cpp`, `tools/modl.py`, `tools/vif_mesh.py` | Scene graph (`GRAF`), mesh parts (`4SPS`), model containers (`MODL`), and PS2 VIF `0x2E0` vertex/strip streams including parallel 2-bone `DentBinding` deformation weights. |",
        "| **`.tex` / `.tm0` Textures** | `src/cooker/textures.cpp`, `tools/tex.py` | Indexed 4-bit/8-bit CLUT palettes and direct-color textures with PS2 swizzle layouts. |",
        "| **`SCOL` / `SOBL` / `BPPT`** | `src/cooker/formats.cpp`, `tools/world_collision.py` | Static collision mesh triangles (`SCOL`), barrier line segments (`SOBL`), and bounding/partition planes (`BPPT`). |",
        "| **`ILIN` (`.ild`)** | `src/cooker/formats.cpp`, `tools/formats/ilin.py` | Track racing lines, side lines, and Battle navigation routes (60-byte waypoint nodes). |",
        "| **`VALT` (`.val`)** | `src/cooker/formats.cpp`, `tools/formats/valt_schema.py` | Nested key/value text tables with section inheritance; case-insensitive lookup via `0x00135C80`. |",
        "| **`IMAG` / `LAYT` / `LANG` / `SETU`** | `tools/formats/` | Retail menu images (`IMAG`), UI layouts (`LAYT`), localization tables (`LANG`), and garage setup presets (`SETU`, unused by retail `SLUS_209.10`). |",
        "",
        f"Decoded C++ reader structs in `src/cooker/retail_formats.h`: {', '.join(f'`{s}`' for s in retail_structs)}.",
        "",
        "## 2. Native Cooked Asset Format (`EODCOOK` / `EODMANI`)",
        "",
        f"- **Current Schema Version:** `kAssetSchemaVersion = {schema_ver}`" + (f" ({schema_note})" if schema_note else ""),
        "- **Alignment:** `kSectionAlign = 128` bytes (arm64 cache-line pair; divisible by x86-64 64-byte cache line).",
        "- **File Magic:** `EODCOOK\\0` (`FileHeader` = 128 bytes) and `EODMANI\\0` (manifest).",
        "- **File Kinds:** `TRCK` (`cooked/tracks/<NAME>.eodtrack`), `CAR ` (`cooked/cars/<NAME>.eodcar`), `PAK ` (`cooked/shared.eodpak`).",
        "- **Design Contract:** Every section payload is a flat, 128-byte-aligned SoA array readable directly via `mmap` with zero decode. Little-endian only; all strings live in `Section::Strings` as NUL-terminated byte offsets (`0` = empty string). Texture format tags: `RGBA8 = 1`, `BC7 = 2`, `ASTC4x4 = 3`.",
        "",
        "### Cooked Sections (`eod::assets::Section`)",
        "",
        "| Section | Payload & Layout |",
        "| :--- | :--- |",
    ]
    for name, desc in sections:
        lines.append(f"| `{name}` | {md_escape_cell(desc)} |")

    if has_bc7:
        lines += [
            "",
            "## 3. Hardware BC7 PBR Texture Container (`EODHTX2`)",
            "",
            "Defined in `eod-recomp-shadows/tools/pbr_pack_fast.cpp` (branch `pbr-layer2a`, Phase 4A+):",
            "",
            "- **Magic & Header (16 bytes):** `{'E','O','D','H','T','X','2', 1}` followed by little-endian `uint16 width` (bytes 8..9), `uint16 height` (bytes 10..11), `uint8 mip_count` (byte 12), reserved zero padding (bytes 13..15).",
            "- **Payload:** Contiguous BC7 4×4 blocks (16 bytes per block, `ceil(lw/4) * ceil(lh/4) * 16` bytes per mip level) from mip 0 down to `mip_count - 1`.",
            "- **Compression:** Multi-threaded `bc7enc` (`m_max_partitions = 16`, perceptual weights for albedo/emissive, linear weights for normal/ORM maps), delivering ~4× smaller disk and VRAM footprint with native GPU decompression on Apple Silicon Metal, Windows D3D12/Vulkan, and Linux Vulkan.",
        ]

    if fmt_docs:
        lines += [
            "",
            "## 4. Python Format Module Notes (`tools/formats/`)",
            "",
        ]
        for fname, doc in fmt_docs:
            lines += [
                f"### `tools/formats/{fname}`",
                "",
                "```text",
                doc,
                "```",
                "",
            ]

    return "\n".join(lines) + "\n"


def build_decomp_subsystems_md(main_repo: Path) -> str:
    src_dir = main_repo / "src"
    diff_h = (main_repo / "runtime" / "core" / "diff_harness.h").read_text(encoding="utf-8")

    # Extract comment banner from diff_harness.h
    diff_notes: list[str] = []
    for line in diff_h.splitlines():
        if line.startswith("//"):
            diff_notes.append(line[2:].strip())
        elif line.startswith("#pragma"):
            break

    decomp_headers = sorted(src_dir.glob("decomp_*.h"))
    decomp_cpps_only = sorted(
        p for p in src_dir.glob("decomp_*.cpp") if not (src_dir / (p.stem + ".h")).exists()
    )

    lines = [
        "# Decompiled SLUS_209.10 Subsystems & Parity Harness",
        "",
        "Complete inventory of portable C++ decompilations under `src/decomp_*` in `eod-recomp` (`main`) and the `EOD_DIFF=1` bit-exact equivalence verification harness (`runtime/core/diff_harness.h`).",
        "",
        "## Bit-Exact Verification (`EOD_DIFF` Harness)",
        "",
        "Every decompiled entry point is registered as `wrap` in `config/hle.txt` and routed through `diff_run(addr, replacement, f_XXXXXXXX_orig, flags)`:",
        "",
        "```text",
        *diff_notes,
        "```",
        "",
        f"## Decompiled Modules ({len(decomp_headers)} header/source pairs + {len(decomp_cpps_only)} source-only)",
        "",
        "| Module | Covered `SLUS_209.10` Addresses | Summary |",
        "| :--- | :--- | :--- |",
    ]

    module_details: list[tuple[str, list[str], str, list[str]]] = []
    for hdr in decomp_headers:
        text = hdr.read_text(encoding="utf-8")
        cpp_path = hdr.with_suffix(".cpp")
        cpp_text = cpp_path.read_text(encoding="utf-8") if cpp_path.exists() else ""
        # Top comment lines
        top_comments: list[str] = []
        for line in text.splitlines():
            s = line.strip()
            if s.startswith("//"):
                top_comments.append(s[2:].strip())
            elif s in ("", "#pragma once"):
                if top_comments and s == "#pragma once":
                    break
            else:
                break
        addrs = sorted(
            set(
                re.findall(r"\b0x00[0-9A-Fa-f]{6}\b", text + "\n" + cpp_text)
                + ["0x" + m.upper() for m in re.findall(r"\bf_(00[0-9A-Fa-f]{6})\b", text + "\n" + cpp_text)]
            )
        )
        # First non-empty summary sentence
        summary_lines = [c for c in top_comments if c and not c.startswith(("0x00", "Full instruction-level", "See docs/", "Each "))]
        summary = " ".join(summary_lines[:3])[:240]
        # Public declarations (functions/structs)
        decls = re.findall(r"^\s*(?:void|bool|int32_t|uint32_t|float|double|struct|constexpr)\s+[A-Za-z0-9_:*&\s]+\([^)]*\)\s*;", text, re.M)
        module_details.append((hdr.stem, addrs, "\n".join(top_comments).strip(), decls[:20]))
        addr_preview = ", ".join(f"`{a}`" for a in addrs[:6]) + (f" (+{len(addrs) - 6} more)" if len(addrs) > 6 else "")
        lines.append(f"| `src/{hdr.stem}.{{h,cpp}}` | {addr_preview or '—'} | {md_escape_cell(summary)} |")

    for cpp in decomp_cpps_only:
        text = cpp.read_text(encoding="utf-8")
        top_comments = []
        for line in text.splitlines()[:25]:
            s = line.strip()
            if s.startswith("//"):
                top_comments.append(s[2:].strip())
        addrs = sorted(
            set(
                re.findall(r"\b0x00[0-9A-Fa-f]{6}\b", text)
                + ["0x" + m.upper() for m in re.findall(r"\bf_(00[0-9A-Fa-f]{6})\b", text)]
            )
        )
        summary = " ".join(c for c in top_comments if c)[:240]
        addr_preview = ", ".join(f"`{a}`" for a in addrs[:6]) + (f" (+{len(addrs) - 6} more)" if len(addrs) > 6 else "")
        lines.append(f"| `src/{cpp.name}` | {addr_preview or '—'} | {md_escape_cell(summary)} |")
        module_details.append((cpp.stem, addrs, "\n".join(top_comments).strip(), []))

    lines += ["", "## Subsystem Details", ""]
    for stem, addrs, comments, decls in module_details:
        lines += [f"### `{stem}`", ""]
        if comments:
            lines += ["```text", comments, "```", ""]
        if addrs:
            lines.append("**Referenced addresses:** " + ", ".join(f"`{a}`" for a in addrs))
            lines.append("")
        if decls:
            lines += ["**Declared entry points:**", "", "```cpp", *[d.strip() for d in decls], "```", ""]

    return "\n".join(lines) + "\n"


def build_mcp_qa_tools_md(main_repo: Path, shadows_repo: Path) -> str:
    mcp_main = (main_repo / "src" / "agent_mcp.cpp").read_text(encoding="utf-8")
    mcp_shad = (shadows_repo / "src" / "agent_mcp.cpp").read_text(encoding="utf-8")

    # Extract guide topics: {"topic", R"( ... )"},
    guides: list[tuple[str, str]] = []
    for m in re.finditer(r'\{\s*"([a-z0-9_]+)"\s*,\s*R"\((.*?)\)"\s*\}', mcp_main, re.S):
        guides.append((m.group(1), m.group(2).strip()))

    def extract_tools(src: str) -> list[tuple[str, str, str]]:
        out: list[tuple[str, str, str]] = []
        seen: set[str] = set()
        pat = re.compile(
            r'\{\s*"([a-z0-9_]+)"\s*,\s*"((?:[^"\\]|\\.)*)"\s*,\s*R"j\((\{.*?\})\)j"',
            re.S,
        )
        for m in pat.finditer(src):
            name = m.group(1)
            if name in seen:
                continue
            seen.add(name)
            desc = m.group(2).replace('\\"', '"').strip()
            schema_raw = m.group(3).strip()
            # Extract top-level parameter keys from schema JSON if valid
            param_keys: list[str] = []
            try:
                obj = json.loads(schema_raw)
                if isinstance(obj, dict):
                    param_keys = list(obj.keys())
            except Exception:
                pass
            out.append((name, desc, ", ".join(f"`{k}`" for k in param_keys) if param_keys else "*(none)*"))
        return out

    main_tools = extract_tools(mcp_main)
    shad_tools = extract_tools(mcp_shad)
    main_names = {t[0] for t in main_tools}
    extra_shad_tools = [t for t in shad_tools if t[0] not in main_names]

    lines = [
        "# Built-In Game MCP Server & Automated QA Tools",
        "",
        "Extracted directly from `src/agent_mcp.cpp` in `eod-recomp` (`main`) and `eod-recomp-shadows` (`pbr-layer2a`).",
        "",
        "- **MCP entrypoint:** `build/eod --mcp` (configured in `.mcp.json` as `eod-game`).",
        "- **Direct CLI invocation (same tools without MCP):** `build/eod --agent <TOOL> [JSON]`.",
        "- **Isolation guarantee:** Each test launch runs against private copied settings, saves, and liveries without touching player profiles.",
        "",
    ]

    if main_tools:
        lines += [
            f"## Core Game MCP Tools (`main` — {len(main_tools)} tools)",
            "",
            "| Tool | Parameters | Description |",
            "| :--- | :--- | :--- |",
        ]
        for name, desc, params in main_tools:
            lines.append(f"| `{name}` | {params} | {md_escape_cell(desc)} |")
        lines.append("")

    if extra_shad_tools:
        lines += [
            f"## Puppet-Master & Graphics DevTools (`pbr-layer2a` — {len(extra_shad_tools)} additional tools)",
            "",
            "| Tool | Parameters | Description |",
            "| :--- | :--- | :--- |",
        ]
        for name, desc, params in extra_shad_tools:
            lines.append(f"| `{name}` | {params} | {md_escape_cell(desc)} |")
        lines.append("")

    if guides:
        lines += [
            "## Built-In `game_guide` Recipes",
            "",
        ]
        for topic, body in guides:
            lines += [
                f"### Topic: `{topic}`",
                "",
                "```text",
                body,
                "```",
                "",
            ]

    return "\n".join(lines) + "\n"


def build_release_history_md(main_repo: Path) -> str:
    dist_dir = main_repo / "dist"
    ordered = [
        ("v1.2", dist_dir / "release-v1.2.md"),
        ("v1.1.2 (Prerelease)", dist_dir / "prerelease-1.1.2.md"),
        ("v1.1.1 (Prerelease)", dist_dir / "prerelease-1.1.1.md"),
        ("v1.0", dist_dir / "release-v1.0.md"),
        ("Creation Kit Preview", dist_dir / "creation-kit-preview.md"),
    ]
    lines = [
        "# Shipped Release History (`eod-recomp`)",
        "",
        "Compiled directly from `eod-recomp/dist/*.md` release notes.",
        "",
    ]
    for label, path in ordered:
        if not path.is_file():
            continue
        body = path.read_text(encoding="utf-8").strip()
        # Demote headings by one level so every release sits cleanly under H2
        demoted = re.sub(r"^(#{1,5}) ", lambda m: "#" * (len(m.group(1)) + 1) + " ", body, flags=re.M)
        lines += [
            f"## Release {label} (`dist/{path.name}`)",
            "",
            demoted,
            "",
            "---",
            "",
        ]
    return "\n".join(lines).rstrip() + "\n"


def build_pbr_pipeline_status_md(shadows_repo: Path) -> str:
    # Find merge base with main (or fallback to recent log)
    base = git(shadows_repo, "merge-base", "main", "HEAD")
    if base and base != "unavailable":
        log_range = f"{base}..HEAD"
    else:
        log_range = "-n 20"

    commits = git(shadows_repo, "log", "--format=%h|%ad|%s", "--date=short", log_range).splitlines()
    diff_stat = (
        git(shadows_repo, "diff", "--stat", f"{base}..HEAD")
        if base and base != "unavailable"
        else ""
    )

    pbr_tools = [
        ("tools/pbr_pack_fast.cpp", "Multi-threaded C++ Hardware BC7 (`EODHTX2`) PBR texture packer using `bc7enc`"),
        ("tools/pbr_pack.py", "PBR pack orchestration & material mapping helper"),
        ("tools/hdri_prefilter.cpp", "C++ HDRI prefilter (irradiance + GGX prefiltered specular cubemap/env generator)"),
        ("tools/build_hdri_pack.py", "Per-track 4K CC0 HDRI IBL pack builder"),
        ("tools/fetch_pbr.py", "CC0 photogrammetry PBR material fetcher"),
        ("tools/pbr_audit.py", "Automated PBR coverage, material assignment & regression auditor"),
        ("tools/classify_asset_remaster_manifest.py", "Deterministic classifier producing the 3,961-row `docs/asset_remaster_manifest.csv`"),
        ("tools/pbr_vertical_slice_manifest.json", "Vertical-slice PBR material binding manifest"),
        ("tests/phase4c_culling_shadows_textures_test.cpp", "Automated regression tests for culling, shadow cascades, and BC7 textures"),
    ]

    lines = [
        "# PBR & Shadows Graphics Pipeline Status (`pbr-layer2a`)",
        "",
        "Live implementation status extracted from the `eod-recomp-shadows` repository (`pbr-layer2a` branch), cleanly separated from the `main` Native Plume Classic renderer.",
        "",
        "## Implemented Milestones Ahead of `main`",
        "",
        "| Commit | Date | Milestone / Change |",
        "| :--- | :--- | :--- |",
    ]
    for row in commits:
        parts = row.split("|", 2)
        if len(parts) == 3:
            lines.append(f"| `{parts[0]}` | {parts[1]} | {md_escape_cell(parts[2])} |")

    lines += [
        "",
        "## Key PBR Pipeline Components & Tooling",
        "",
        "| File | Role | Status |",
        "| :--- | :--- | :---: |",
    ]
    for rel, role in pbr_tools:
        exists = (shadows_repo / rel).is_file()
        lines.append(f"| `{rel}` | {role} | {'Present' if exists else 'Missing'} |")

    lines += [
        "",
        "## Architectural Summary (`pbr-layer2a`)",
        "",
        "- **Explicit `RenderPassTag` Pipeline:** Replaces legacy pass-detection heuristics with explicit pass classification across track, vehicle, prop, foliage, particle, sky, and HUD passes.",
        "- **HDR Lighting & Post-Processing (Layer 7):** True HDR render target, 3D depth haze, 5-mip Karis bloom, AgX tonemapping, and zero-diff HUD composition.",
        "- **Per-Track 4K CC0 HDRI IBL & Sky Domes:** Pre-filtered environment lighting calibrated per track (daytime unbaking/EV, indoor bounce for Welch, HDR stadium floodlights for night tracks).",
        "- **Surface Detail & Materials:** 8-step Parallax Occlusion Mapping (POM) on `PASS_TRACK`, dual-octave micro-detail, grazing rut roughness, roughness-aware Screen-Space Reflections (SSR), and dual-lobe clearcoat on vehicles.",
        "- **GPU-Instanced 3D Infield Grass (Phase 2):** Up to 1M instanced blades with live 12-car flattening, CSM + 4-tower shadow reception, and backlit translucency.",
        "- **Volumetric Lit Dust & Smoke (Phase 3A/3B):** Backlit daytime dust plumes and floodlight/fire-lit night smoke.",
        "- **Hardware BC7 (`EODHTX2`) & Reprojection TAA (Phase 4A–4C):** All 14 tracks and 37 vehicles packed into 4× smaller hardware BC7 textures paired with anti-ghosting reprojection TAA.",
        "",
        "For the complete adversarial audit of remaining delivery-boundary gaps, `H1–H16` heuristic elimination, offline cooker v8→v9 changes, and `G1–G10` MCP acceptance gates, see [Wreckfest 2–Grade Deep Audit & Plan](WRECKFEST2_DEEP_AUDIT_AND_PLAN.md).",
        "",
    ]

    if diff_stat:
        lines += [
            "## Files Modified Relative to `main`",
            "",
            "```text",
            diff_stat,
            "```",
            "",
        ]

    return "\n".join(lines) + "\n"


def build_asset_remaster_atlas(shadows_repo: Path, static_dir: Path) -> tuple[str, int]:
    csv_path = shadows_repo / "docs" / "asset_remaster_manifest.csv"
    rows: list[dict[str, str]] = []
    with csv_path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)

    # Export full machine-queryable JSON to static/asset-remaster-manifest.json
    compact_rows = []
    for r in rows:
        compact_rows.append(
            {
                "id": r["material_id"],
                "index_key": r["index_key"],
                "palette_key": r["palette_key"],
                "w": int(r["width"]),
                "h": int(r["height"]),
                "surface": r["mt_surface"],
                "alpha": r["mt_alpha"],
                "emissive": r["mt_emissive"] == "1",
                "metalness": float(r["mt_metalness"]),
                "roughness": float(r["mt_roughness"]),
                "primary_archive": r["primary_archive"],
                "all_archives": [a for a in r["all_archives"].split(";") if a],
                "samples": [s for s in r["sample_filenames"].split(";") if s],
                "duplicate": r["is_duplicate_runtime_key"] == "1",
                "winner": r["runtime_winner_id"],
                "pipeline": r["target_pipeline"],
                "subcategory": r["asset_subcategory"],
                "workflow": r["pbr_slot_or_workflow"],
                "geom_3d": r["geom_3d_overlay"],
                "target_res": r["target_resolution"],
                "bc7_packed": r["already_bc7_packed_99e34e8"] == "1",
                "pack_class": r["current_pack_class_99e34e8"],
                "rule": r["rule_id"],
            }
        )

    (static_dir / "asset-remaster-manifest.json").write_text(
        json.dumps(
            {
                "schema_version": 1,
                "source": "eod-recomp-shadows/docs/asset_remaster_manifest.csv",
                "total_entries": len(compact_rows),
                "entries": compact_rows,
            },
            separators=(",", ":"),
        )
        + "\n",
        encoding="utf-8",
    )

    total = len(rows)
    unique_runtime = sum(1 for r in rows if r["is_duplicate_runtime_key"] != "1")
    bc7_packed = sum(1 for r in rows if r["already_bc7_packed_99e34e8"] == "1")
    emissive_cnt = sum(1 for r in rows if r["needs_emissive_mask"] == "1")
    cutout_cnt = sum(1 for r in rows if r["needs_alpha_cutout"] == "1")

    by_pipeline = Counter(r["target_pipeline"] for r in rows)
    by_subcat = Counter((r["target_pipeline"], r["asset_subcategory"]) for r in rows)
    by_res = Counter(r["target_resolution"] for r in rows)
    by_surface = Counter(r["mt_surface"] for r in rows)

    by_archive: dict[str, dict[str, int]] = defaultdict(lambda: {"total": 0, "bc7": 0, "pbr": 0, "bespoke": 0})
    for r in rows:
        arch = r["primary_archive"] or "(none)"
        by_archive[arch]["total"] += 1
        if r["already_bc7_packed_99e34e8"] == "1":
            by_archive[arch]["bc7"] += 1
        if "CC0" in r["target_pipeline"] or "PBR" in r["target_pipeline"]:
            by_archive[arch]["pbr"] += 1
        if "BESPOKE" in r["target_pipeline"] or "NANO_BANANA" in r["target_pipeline"]:
            by_archive[arch]["bespoke"] += 1

    lines = [
        "# 3,961-Asset Remaster Material Atlas",
        "",
        "Complete statistical summary of every retail texture/material entry classified in `eod-recomp-shadows/docs/asset_remaster_manifest.csv` (matching all rows in `runtime/render/material_table.inc`).",
        "",
        f"The full {total:,}-row dataset is published in machine-readable JSON at [`/asset-remaster-manifest.json`](pathname:///asset-remaster-manifest.json) for automated pipelines and LLM queries.",
        "",
        "## Corpus Totals",
        "",
        "| Metric | Count |",
        "| :--- | ---: |",
        f"| Total `material_table.inc` entries | {total:,} |",
        f"| Unique runtime keys (`is_duplicate_runtime_key == 0`) | {unique_runtime:,} |",
        f"| Already Hardware BC7 packed (`99e34e8`) | {bc7_packed:,} ({bc7_packed * 100.0 / total:.1f}%) |",
        f"| Requiring HDR emissive masks | {emissive_cnt:,} |",
        f"| Requiring alpha-cutout masks | {cutout_cnt:,} |",
        f"| Distinct primary archives | {len(by_archive):,} |",
        "",
        "## Distribution by Target Pipeline",
        "",
        "| Target Pipeline | Entries | Share |",
        "| :--- | ---: | ---: |",
    ]
    for pipe, cnt in by_pipeline.most_common():
        lines.append(f"| `{pipe}` | {cnt:,} | {cnt * 100.0 / total:.1f}% |")

    lines += [
        "",
        "## Distribution by Subcategory",
        "",
        "| Target Pipeline | Asset Subcategory | Entries |",
        "| :--- | :--- | ---: |",
    ]
    for (pipe, sub), cnt in by_subcat.most_common():
        lines.append(f"| `{pipe}` | `{sub}` | {cnt:,} |")

    lines += [
        "",
        "## Target Resolution Breakdown",
        "",
        "| Target Resolution / Format | Entries |",
        "| :--- | ---: |",
    ]
    for res, cnt in by_res.most_common():
        lines.append(f"| `{res}` | {cnt:,} |")

    lines += [
        "",
        "## Retail Surface Classification (`mt_surface`)",
        "",
        "| Surface Type | Entries |",
        "| :--- | ---: |",
    ]
    for surf, cnt in by_surface.most_common():
        lines.append(f"| `{surf}` | {cnt:,} |")

    lines += [
        "",
        "## Per-Archive Coverage (Tracks, Vehicles & Shared `.RES`)",
        "",
        "| Primary Archive | Total Entries | BC7 Packed (`99e34e8`) | Bespoke Pipeline |",
        "| :--- | ---: | ---: | ---: |",
    ]
    for arch in sorted(by_archive):
        st = by_archive[arch]
        lines.append(f"| `{arch}` | {st['total']:,} | {st['bc7']:,} | {st['bespoke']:,} |")

    lines += [
        "",
        "## JSON Query Examples",
        "",
        "```sh",
        "# List all playable car liveries requiring bespoke remastering",
        "jq '.entries[] | select(.subcategory == \"NB_CAR_LIVERY_PLAYABLE\") | {id, primary_archive, samples, target_res}' static/asset-remaster-manifest.json",
        "",
        "# Count entries per track archive not yet BC7 packed",
        "jq '[.entries[] | select(.bc7_packed == false) | .primary_archive] | group_by(.) | map({archive: .[0], remaining: length})' static/asset-remaster-manifest.json",
        "```",
        "",
    ]

    return "\n".join(lines) + "\n", total


def build_workshop_catalog_md(mods_repo: Path) -> str:
    cat_path = mods_repo / "catalog.json"
    data = json.loads(cat_path.read_text(encoding="utf-8"))
    mods = data.get("mods", [])
    mirrors = data.get("mirrors", [])

    by_kind = Counter(m.get("kind", "unknown") for m in mods)
    total_bytes = sum(
        (m.get("versions", [{}])[-1].get("size", 0) if m.get("versions") else 0) for m in mods
    )

    lines = [
        "# Published Workshop Mod Catalog (`catsandsoup/eod-mods`)",
        "",
        f"Auto-generated index from `eod-mods/catalog.json` (schema v{data.get('schema', 1)}).",
        "",
        "## Summary & Mirrors",
        "",
        f"- **Published Mods:** {len(mods)} (" + ", ".join(f"{k}: {v}" for k, v in by_kind.most_common()) + ")",
        f"- **Combined Latest Package Size:** {total_bytes / (1024 * 1024):.1f} MB",
        "- **Content-Addressed Mirrors:**",
        *[f"  - `{m}`" for m in mirrors],
        "",
        "## Catalog Entries",
        "",
        "| Kind | Title | Latest Ver | Size (MB) | Updated | Mod ID |",
        "| :--- | :--- | :---: | ---: | :--- | :--- |",
    ]
    for m in sorted(mods, key=lambda x: (x.get("kind", ""), x.get("title", ""))):
        vers = m.get("versions") or []
        latest = vers[-1] if vers else {}
        size_mb = latest.get("size", 0) / (1024 * 1024)
        lines.append(
            f"| `{m.get('kind', '')}` | {md_escape_cell(m.get('title', ''))} | v{latest.get('version', '?')} | {size_mb:.2f} | {m.get('updated', '')} | `{m.get('id', '')[:12]}` |"
        )
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------------------
# Main orchestration
# ---------------------------------------------------------------------------


def main() -> None:
    parser = argparse.ArgumentParser(description="Build EOD technical wiki corpus from local repos.")
    parser.add_argument(
        "--main",
        "--ps2",
        dest="main_repo",
        type=Path,
        default=Path(os.environ.get("EOD_MAIN_SOURCE", os.environ.get("EOD_PS2_SOURCE", "../eod-recomp"))),
        help="Path to eod-recomp (main) checkout",
    )
    parser.add_argument(
        "--shadows",
        dest="shadows_repo",
        type=Path,
        default=Path(os.environ.get("EOD_SHADOWS_SOURCE", "../eod-recomp-shadows")),
        help="Path to eod-recomp-shadows (pbr-layer2a) checkout",
    )
    parser.add_argument(
        "--mods",
        dest="mods_repo",
        type=Path,
        default=Path(os.environ.get("EOD_MODS_SOURCE", "../eod-mods")),
        help="Optional path to eod-mods checkout (for catalog.json)",
    )
    args = parser.parse_args()

    main_repo = args.main_repo.resolve()
    shadows_repo = args.shadows_repo.resolve()
    mods_repo = args.mods_repo.resolve() if args.mods_repo else None

    if not (main_repo / "docs").is_dir() or not (main_repo / "config" / "symbols.txt").is_file():
        parser.error(f"Invalid eod-recomp checkout: {main_repo}")
    if not (shadows_repo / "docs" / "wreckfest2_deep_audit_and_plan.md").is_file():
        parser.error(f"Invalid eod-recomp-shadows checkout: {shadows_repo}")

    root = Path(__file__).resolve().parents[1]
    docs_root = root / "docs"
    static_root = root / "static"
    raw_root = static_root / "raw"

    # Clean stale domain directories and raw corpus while keeping docs/index.md intact.
    for stale_dir in ["ps2", "native", "research", "retail", "decomp", "engine", "remaster", "modding"]:
        target = docs_root / stale_dir
        if target.exists():
            shutil.rmtree(target)
    if raw_root.exists():
        shutil.rmtree(raw_root)
    raw_root.mkdir(parents=True, exist_ok=True)

    # Create category metadata for every active domain.
    for domain, label, position in DOMAINS:
        ddir = docs_root / domain
        ddir.mkdir(parents=True, exist_ok=True)
        (ddir / "_category_.json").write_text(
            json.dumps({"label": label, "position": position}, indent=2) + "\n",
            encoding="utf-8",
        )

    main_head = git(main_repo, "rev-parse", "HEAD")
    main_branch = git(main_repo, "rev-parse", "--abbrev-ref", "HEAD")
    shadows_head = git(shadows_repo, "rev-parse", "HEAD")
    shadows_branch = git(shadows_repo, "rev-parse", "--abbrev-ref", "HEAD")
    mods_head = git(mods_repo, "rev-parse", "HEAD") if mods_repo and (mods_repo / ".git").exists() else None

    # Build source -> dest path map for cross-doc link rewriting.
    imported_items: list[dict[str, Any]] = []
    mapping: dict[Path, Path] = {}

    for fname, (domain, subcat, evidence) in MAIN_DOC_ROUTES.items():
        src = main_repo / "docs" / fname
        if not src.is_file():
            continue
        dest = docs_root / domain / fname
        mapping[src.resolve()] = dest
        imported_items.append(
            {
                "kind": "import",
                "source": src,
                "dest": dest,
                "repo": main_repo,
                "repo_name": main_repo.name,
                "branch": main_branch,
                "head": main_head,
                "domain": domain,
                "subcategory": subcat,
                "evidence": evidence,
                "platform": "PC/Mac Native Remaster (SLUS_209.10 source)",
            }
        )

    for src_name, (dest_name, domain, subcat, evidence) in SHADOWS_DOC_ROUTES.items():
        src = shadows_repo / "docs" / src_name
        if not src.is_file():
            continue
        dest = docs_root / domain / dest_name
        mapping[src.resolve()] = dest
        mapping[(shadows_repo / "docs" / "asset_remaster_manifest.csv").resolve()] = (
            docs_root / "remaster" / "ASSET_REMASTER_ATLAS.md"
        )
        imported_items.append(
            {
                "kind": "import",
                "source": src,
                "dest": dest,
                "repo": shadows_repo,
                "repo_name": shadows_repo.name,
                "branch": shadows_branch,
                "head": shadows_head,
                "domain": domain,
                "subcategory": subcat,
                "evidence": evidence,
                "platform": "PBR Graphics Remaster (pbr-layer2a)",
            }
        )

    # Generated reference pages
    generated_specs: list[dict[str, Any]] = [
        {
            "dest": docs_root / "retail" / "SYMBOLS_AND_HLE.md",
            "domain": "retail",
            "subcategory": "symbols-and-hle",
            "evidence": "extracted-from-config",
            "platform": "PS2 SLUS_209.10 / Native Runtime",
            "repo_name": main_repo.name,
            "branch": main_branch,
            "head": main_head,
            "source_path": "config/symbols.txt + config/hle.txt",
            "source_files": [
                main_repo / "config" / "symbols.txt",
                main_repo / "config" / "hle.txt",
                shadows_repo / "config" / "hle.txt",
            ],
            "body": build_symbols_and_hle_md(main_repo, shadows_repo),
        },
        {
            "dest": docs_root / "retail" / "BINARY_FORMATS.md",
            "domain": "retail",
            "subcategory": "file-formats",
            "evidence": "extracted-from-code",
            "platform": "PS2 SLUS_209.10 / Cooked Native / BC7 PBR",
            "repo_name": main_repo.name,
            "branch": main_branch,
            "head": main_head,
            "source_path": "src/cooker/retail_formats.h + src/assets/cooked_format.h + tools/formats/",
            "source_files": [
                main_repo / "src" / "cooker" / "retail_formats.h",
                main_repo / "src" / "assets" / "cooked_format.h",
                shadows_repo / "tools" / "pbr_pack_fast.cpp",
            ],
            "body": build_binary_formats_md(main_repo, shadows_repo),
        },
        {
            "dest": docs_root / "decomp" / "DECOMP_SUBSYSTEMS.md",
            "domain": "decomp",
            "subcategory": "subsystems-and-parity",
            "evidence": "extracted-from-code",
            "platform": "PS2 SLUS_209.10 -> Portable C++20",
            "repo_name": main_repo.name,
            "branch": main_branch,
            "head": main_head,
            "source_path": "src/decomp_*.{h,cpp} + runtime/core/diff_harness.h",
            "source_files": sorted((main_repo / "src").glob("decomp_*.h"))
            + [main_repo / "runtime" / "core" / "diff_harness.h"],
            "body": build_decomp_subsystems_md(main_repo),
        },
        {
            "dest": docs_root / "engine" / "MCP_QA_TOOLS.md",
            "domain": "engine",
            "subcategory": "testing-and-mcp",
            "evidence": "extracted-from-code",
            "platform": "PC/Mac Native Remaster",
            "repo_name": main_repo.name,
            "branch": main_branch,
            "head": main_head,
            "source_path": "src/agent_mcp.cpp (main + pbr-layer2a)",
            "source_files": [
                main_repo / "src" / "agent_mcp.cpp",
                shadows_repo / "src" / "agent_mcp.cpp",
            ],
            "body": build_mcp_qa_tools_md(main_repo, shadows_repo),
        },
        {
            "dest": docs_root / "engine" / "RELEASE_HISTORY.md",
            "domain": "engine",
            "subcategory": "releases",
            "evidence": "shipped-release-notes",
            "platform": "Windows x64 / Apple Silicon macOS",
            "repo_name": main_repo.name,
            "branch": main_branch,
            "head": main_head,
            "source_path": "dist/release-*.md",
            "source_files": sorted((main_repo / "dist").glob("*.md")),
            "body": build_release_history_md(main_repo),
        },
        {
            "dest": docs_root / "remaster" / "PBR_PIPELINE_STATUS.md",
            "domain": "remaster",
            "subcategory": "pipeline-status",
            "evidence": "implemented-pbr-branch",
            "platform": "PBR Graphics Remaster (pbr-layer2a)",
            "repo_name": shadows_repo.name,
            "branch": shadows_branch,
            "head": shadows_head,
            "source_path": "git log main..HEAD + runtime/render/ + tools/",
            "source_files": [shadows_repo / "tools" / "pbr_pack_fast.cpp"],
            "body": build_pbr_pipeline_status_md(shadows_repo),
        },
    ]

    atlas_md, atlas_count = build_asset_remaster_atlas(shadows_repo, static_root)
    generated_specs.append(
        {
            "dest": docs_root / "remaster" / "ASSET_REMASTER_ATLAS.md",
            "domain": "remaster",
            "subcategory": "material-atlas",
            "evidence": "generated-from-csv",
            "platform": "PBR Graphics Remaster (pbr-layer2a)",
            "repo_name": shadows_repo.name,
            "branch": shadows_branch,
            "head": shadows_head,
            "source_path": "docs/asset_remaster_manifest.csv",
            "source_files": [shadows_repo / "docs" / "asset_remaster_manifest.csv"],
            "body": atlas_md,
        }
    )

    if mods_repo and (mods_repo / "catalog.json").is_file():
        generated_specs.append(
            {
                "dest": docs_root / "modding" / "WORKSHOP_CATALOG.md",
                "domain": "modding",
                "subcategory": "workshop-and-distribution",
                "evidence": "generated-from-catalog",
                "platform": "Workshop Mod Registry",
                "repo_name": mods_repo.name,
                "branch": git(mods_repo, "rev-parse", "--abbrev-ref", "HEAD"),
                "head": mods_head or "unavailable",
                "source_path": "catalog.json",
                "source_files": [mods_repo / "catalog.json"],
                "body": build_workshop_catalog_md(mods_repo),
            }
        )

    manifest: list[dict[str, Any]] = []
    index_entries: list[dict[str, Any]] = []
    sidebar_tree: dict[str, dict[str, list[str]]] = {}

    def emit_page(
        *,
        dest: Path,
        raw_text: str,
        source: Path | None,
        repo_name: str,
        branch: str,
        head: str,
        source_path: str,
        digest: str,
        dirty: bool,
        domain: str,
        subcategory: str,
        evidence: str,
        platform: str,
    ) -> None:
        cleaned = sanitize_prose(raw_text)
        mdx_safe = escape_mdx1(cleaned, source, dest, mapping)
        title, mdx_safe = ensure_h1(mdx_safe, dest.stem.replace("_", " ").title())
        raw_clean = ensure_h1(cleaned, title)[1]

        docid = str(dest.relative_to(docs_root).with_suffix("")).replace("\\", "/")
        tags = sorted(set([domain, subcategory, evidence]))
        frontmatter = (
            "---\n"
            f"id: {json.dumps(dest.stem)}\n"
            f"title: {json.dumps(title)}\n"
            f"tags: {json.dumps(tags)}\n"
            "---\n\n"
        )

        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(frontmatter + mdx_safe, encoding="utf-8")

        raw_dest = raw_root / dest.relative_to(docs_root)
        raw_dest.parent.mkdir(parents=True, exist_ok=True)
        raw_dest.write_text(raw_clean, encoding="utf-8")

        manifest.append(
            {
                "page": str(dest.relative_to(root)).replace("\\", "/"),
                "domain": domain,
                "source_repository": repo_name,
                "source_branch": branch,
                "source_path": source_path,
                "repository_head": head,
                "working_copy_modified": dirty,
                "source_sha256": digest,
            }
        )

        addrs = sorted(
            set(re.findall(r"\b(?:f_)?(?:0x)?00[0-9a-fA-F]{6}\b", raw_clean))
        )
        index_entries.append(
            {
                "id": docid,
                "title": title,
                "domain": domain,
                "subcategory": subcategory,
                "tags": tags,
                "platform": platform,
                "evidence": evidence,
                "source_repository": repo_name,
                "source_branch": branch,
                "source_revision": head,
                "source_path": source_path,
                "source_sha256": digest,
                "url": f"{SITE_BASE}/{docid}",
                "raw_url": f"{SITE_BASE}/raw/{docid}.md",
                "function_addresses": addrs[:200],
                "function_address_count": len(addrs),
            }
        )
        sidebar_tree.setdefault(domain, {}).setdefault(subcategory, []).append(docid)

    for item in imported_items:
        src: Path = item["source"]
        raw_bytes = src.read_bytes()
        rel = str(src.relative_to(item["repo"])).replace("\\", "/")
        dirty = bool(git(item["repo"], "status", "--porcelain", "--", rel))
        emit_page(
            dest=item["dest"],
            raw_text=raw_bytes.decode("utf-8"),
            source=src,
            repo_name=item["repo_name"],
            branch=item["branch"],
            head=item["head"],
            source_path=rel,
            digest=sha256_bytes(raw_bytes),
            dirty=dirty,
            domain=item["domain"],
            subcategory=item["subcategory"],
            evidence=item["evidence"],
            platform=item["platform"],
        )

    for spec in generated_specs:
        emit_page(
            dest=spec["dest"],
            raw_text=spec["body"],
            source=None,
            repo_name=spec["repo_name"],
            branch=spec["branch"],
            head=spec["head"],
            source_path=spec["source_path"],
            digest=sha256_files(spec["source_files"]),
            dirty=False,
            domain=spec["domain"],
            subcategory=spec["subcategory"],
            evidence=spec["evidence"],
            platform=spec["platform"],
        )

    # Sort outputs deterministically by domain order, then doc id
    manifest.sort(key=lambda x: (DOMAIN_ORDER.get(x["domain"], 99), x["page"]))
    index_entries.sort(key=lambda x: (DOMAIN_ORDER.get(x["domain"], 99), x["id"]))

    (root / "knowledge-manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
    )

    # Build clean domain-first sidebar
    domain_labels = {d: lbl for d, lbl, _ in DOMAINS}
    sidebar_items: list[Any] = ["index"]
    for domain, _, _ in DOMAINS:
        subs = sidebar_tree.get(domain, {})
        if not subs:
            continue
        sub_nodes: list[Any] = []
        for sub, docids in sorted(subs.items()):
            docids_sorted = sorted(docids)
            if len(subs) == 1:
                sub_nodes.extend(docids_sorted)
            else:
                sub_label = sub.replace("-", " ").title()
                sub_nodes.append({"type": "category", "label": sub_label, "items": docids_sorted})
        sidebar_items.append(
            {
                "type": "category",
                "label": domain_labels[domain],
                "collapsed": False,
                "items": sub_nodes,
            }
        )

    (root / "sidebars.js").write_text(
        "module.exports = " + json.dumps({"knowledge": sidebar_items}, indent=2) + ";\n",
        encoding="utf-8",
    )

    (static_root / "knowledge-index.json").write_text(
        json.dumps(
            {
                "schema_version": 2,
                "generated_date": date.today().isoformat(),
                "purpose": "Structured technical and modding retrieval for developers, Context7 MCP, and LLMs",
                "sources": {
                    "eod-recomp": {"branch": main_branch, "head": main_head},
                    "eod-recomp-shadows": {"branch": shadows_branch, "head": shadows_head},
                    **(
                        {"eod-mods": {"head": mods_head}}
                        if mods_head and mods_head != "unavailable"
                        else {}
                    ),
                },
                "entry_count": len(index_entries),
                "asset_remaster_manifest_count": atlas_count,
                "entries": index_entries,
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )

    llms_lines = [
        "# Test Drive: Eve of Destruction — Technical & Modding Knowledge Corpus",
        "",
        "Authoritative engineering reference for the native PC/Mac remaster (`eod-recomp` `main`), the next-gen PBR/shadows renderer (`eod-recomp-shadows` `pbr-layer2a`), and PlayStation 2 `SLUS_209.10` reverse engineering.",
        "",
        "## Machine Retrieval Endpoints",
        "",
        f"- [Structured Knowledge Index (JSON)]({SITE_BASE}/knowledge-index.json)",
        f"- [3,961-Asset Remaster Manifest (JSON)]({SITE_BASE}/asset-remaster-manifest.json)",
        f"- [Full Concatenated Markdown Corpus]({SITE_BASE}/llms-full.txt)",
        "",
        "## Indexed Documents",
        "",
    ]
    for entry in index_entries:
        llms_lines.append(
            f"- [{entry['title']}]({entry['raw_url']}) — `{entry['domain']}/{entry['subcategory']}` ({entry['platform']}, `{entry['evidence']}`)"
        )
    (static_root / "llms.txt").write_text("\n".join(llms_lines) + "\n", encoding="utf-8")

    full_corpus = "\n\n---\n\n".join(
        f"<!-- doc:{e['id']} repo:{e['source_repository']}@{e['source_revision'][:8]} -->\n"
        + (raw_root / f"{e['id']}.md").read_text(encoding="utf-8")
        for e in index_entries
    )
    (static_root / "llms-full.txt").write_text(full_corpus + "\n", encoding="utf-8")

    print(
        f"Built wiki corpus: {len(imported_items)} imported specs + {len(generated_specs)} generated references "
        f"= {len(index_entries)} total pages ({atlas_count} asset manifest rows exported)."
    )


if __name__ == "__main__":
    main()
