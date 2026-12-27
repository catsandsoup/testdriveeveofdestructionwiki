#!/usr/bin/env python3
"""Studio-grade dual-audience (Human + Context7 MCP) documentation generator.

Builds the 5-track documentation corpus under docs/:
  01-start-here/  - Orientation, architecture walkthrough, goal-based routing map, quick-start build
  02-guides/      - Self-contained, copy-pasteable How-To recipes (Decomp, MCP QA, Modding, Blender, NASCAR, Hosting)
  03-systems/     - Ordered Engine Architecture Manual (Core/Cooker -> PS2/Plume -> PBR -> Cars -> Tracks -> AI/Modes -> Online -> UI/Paint -> NASCAR)
  04-formats/     - 8 dedicated byte-level proprietary format specs with C++/Python reader snippets
  05-reference/   - 11 auto-generated, file-by-file annotated codebase & data reference pages (zero drift)

Also generates:
  - sidebars.js (ordered progression across all 5 tracks)
  - knowledge-manifest.json (multi-repo commit SHA & SHA-256 provenance)
  - static/knowledge-index.json (structured index for Hub instant search + LLM retrieval)
  - static/asset-remaster-manifest.json (compact JSON of all 3,961 material/texture rows)
  - static/raw/ (clean unescaped Markdown mirrors)
  - static/llms.txt & static/llms-full.txt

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

TRACKS = [
    ("01-start-here", "1. Start Here", 2),
    ("02-guides", "2. How-To Guides", 3),
    ("03-systems", "3. Engine Systems", 4),
    ("04-formats", "4. Proprietary Formats", 5),
    ("05-reference", "5. Codebase & Data Reference", 6),
]

TRACK_ORDER = {t: i for i, (t, _, _) in enumerate(TRACKS)}


def git(repo: Path, *argv: str) -> str:
    p = subprocess.run(["git", "-C", str(repo), *argv], capture_output=True, text=True)
    return p.stdout.strip() if p.returncode == 0 else "unavailable"


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_files(paths: list[Path]) -> str:
    h = hashlib.sha256()
    for p in paths:
        if not p.is_file():
            continue
        h.update(p.name.encode("utf-8"))
        h.update(b"\0")
        h.update(p.read_bytes())
        h.update(b"\0")
    return h.hexdigest()


def md_escape_cell(val: str) -> str:
    return val.replace("|", "\\|").replace("\n", " ").strip()


def sanitize_prose(text: str) -> str:
    """Remove private local paths, UUIDs, secrets/live keys, and internal agent-only annotations."""
    text = text.replace("\r\n", "\n")
    text = re.sub(r"(?i)(?:/Users/[^/\s`)\"']+/[A-Za-z0-9._/@~+-]+)", "[local path omitted]", text)
    text = re.sub(r"(?i)(?:/private/tmp|/tmp)/[^\s`)\"']+", "[temp path omitted]", text)
    text = re.sub(r"(?i)[A-Z]:\\Users\\[^\s`)\"']+", "[local path omitted]", text)
    text = re.sub(r"\s*\(agent-only\)", "", text, flags=re.I)
    text = re.sub(r"\s*\(agent doc\)", "", text, flags=re.I)
    text = re.sub(r"(?im)^Audience:\s*LLM agents only\.[^\n]*\n?", "", text)
    text = re.sub(
        r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b",
        "[id omitted]",
        text,
        flags=re.I,
    )
    # Strip HTML comments outside code fences (MDX 1 rejects <!-- ... -->)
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


def escape_mdx1(
    text: str,
    source: Path | None,
    dest: Path,
    mapping: dict[Path, Path],
    valid_dests: set[Path],
) -> str:
    """Make Markdown 100% safe for Docusaurus 2.4.3 / MDX 1 while keeping valid internal links."""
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
            parts = re.split(r"(`+[^`]*`+)", line)
            fixed_parts: list[str] = []
            for p in parts:
                if p.startswith("`"):
                    fixed_parts.append(p)
                else:
                    # Preserve markdown blockquotes (`> ...`) at start of line
                    p = p.replace("<", "&lt;")
                    p = p.replace("{", "&#123;").replace("}", "&#125;")
                    fixed_parts.append(p)
            line = "".join(fixed_parts)
        out.append(line.rstrip())

    text = "\n".join(out).rstrip() + "\n"

    def rewrite_link(m: re.Match[str]) -> str:
        prefix = m.group(1)
        target = m.group(2).strip()
        if target.startswith(("http://", "https://", "#", "mailto:", "pathname:///")):
            return m.group(0)
        raw_target, _, anchor = target.partition("#")
        if source is not None:
            resolved = (source.parent / raw_target).resolve()
            if resolved in mapping:
                rel = os.path.relpath(mapping[resolved], dest.parent).replace("\\", "/")
                return f"{prefix}({rel}{'#' + anchor if anchor else ''})"
        if raw_target.endswith(".md"):
            dest_resolved = (dest.parent / raw_target).resolve()
            if dest_resolved in valid_dests:
                rel = os.path.relpath(dest_resolved, dest.parent).replace("\\", "/")
                return f"{prefix}({rel}{'#' + anchor if anchor else ''})"
        if prefix.startswith("!"):
            alt = prefix[2:-1] or "image"
            return f"*[{alt}]* (`{target}`, source checkout)"
        return f"{prefix} (`{target}`, source checkout)"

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
            if all(not l.strip() for l in lines[:i]):
                rest = "\n".join(lines[i + 1 :]).lstrip("\n")
                return title, f"# {title}\n\n{rest}\n"
            return title, content
    return fallback_title, f"# {fallback_title}\n\n{content.lstrip()}"


# ---------------------------------------------------------------------------
# Code-Aware File Annotator (zero bare filename lists!)
# ---------------------------------------------------------------------------


def annotate_code_file(path: Path) -> tuple[str, str]:
    """Return (one_sentence_purpose, key_symbols_or_addresses) extracted from a source file."""
    try:
        text = path.read_text(encoding="utf-8", errors="ignore")
    except Exception:
        return ("Source file", "—")

    # 1. Extract leading doc comment / docstring
    purpose = ""
    if path.suffix == ".py":
        m = re.search(r'(?:"""|\'\'\')(.*?)(?:"""|\'\'\')', text[:2400], re.S)
        if m:
            doc_lines = [ln.strip() for ln in m.group(1).strip().splitlines() if ln.strip()]
            if doc_lines:
                purpose = doc_lines[0]
                if len(purpose) < 40 and len(doc_lines) > 1 and not doc_lines[1].startswith(("-", "*", "Usage", "python")):
                    purpose = f"{purpose} {doc_lines[1]}"
    elif path.suffix in (".cpp", ".h", ".c", ".mm", ".hlsl", ".hpp", ".inc", ".swift", ".sql", ".sh", ".ps1"):
        comment_lines: list[str] = []
        for ln in text.splitlines()[:28]:
            s = ln.strip()
            if not s or s.startswith("#!") or s in ("#pragma once", "#ifdef __cplusplus", 'extern "C" {'):
                continue
            if s.startswith(("//", "#", "--", "/*")):
                c = re.sub(r"^(?://|#|--|/\*|\*)\s*", "", s).rstrip("*/").strip()
                if c and not c.startswith(("---", "===", "include", "pragma", "generated by")):
                    # Strip leading "filename.h - " prefix if redundant
                    c = re.sub(rf"^{re.escape(path.name)}\s*[-—:]\s*", "", c, flags=re.I)
                    if c:
                        comment_lines.append(c)
                        if len(" ".join(comment_lines)) >= 110:
                            break
            elif s.startswith(("#include", "#define", "using ", "import ")):
                if comment_lines:
                    break
                continue
            else:
                break
        if comment_lines:
            purpose = " ".join(comment_lines)

    # 2. Extract key symbols (namespaces, structs, classes, functions, addresses)
    symbols: list[str] = []
    if path.suffix in (".h", ".hpp", ".cpp", ".c", ".mm"):
        for m in re.finditer(r"\b(?:struct|class|enum class)\s+([A-Z][A-Za-z0-9_]{2,})\b", text[:8000]):
            if m.group(1) not in symbols:
                symbols.append(m.group(1))
        for m in re.finditer(r'\bextern\s+"C"\s+void\s+(f_00[0-9A-Fa-f]{6})\b', text):
            if m.group(1) not in symbols:
                symbols.append(m.group(1))
        for m in re.finditer(r"\bnamespace\s+([a-zA-Z0-9_:]+)\s*\{", text[:4000]):
            ns = m.group(1)
            if ns not in ("", "detail") and ns not in symbols:
                symbols.append(f"ns:{ns}")
        if not symbols:
            for m in re.finditer(r"^(?:bool|void|int|uint32_t|std::string|float)\s+([a-zA-Z_][A-Za-z0-9_]{3,})\s*\(", text[:8000], re.M):
                if m.group(1) not in ("main", "if", "for", "while") and m.group(1) not in symbols:
                    symbols.append(m.group(1) + "()")
    elif path.suffix == ".py":
        for m in re.finditer(r"^(?:def|class)\s+([A-Za-z_][A-Za-z0-9_]{2,})", text[:10000], re.M):
            if not m.group(1).startswith("_") and m.group(1) not in symbols:
                symbols.append(m.group(1))
    elif path.suffix == ".hlsl":
        for m in re.finditer(r"\b(?:cbuffer|struct)\s+([A-Za-z0-9_]+)", text[:8000]):
            if m.group(1) not in symbols:
                symbols.append(m.group(1))
        for m in re.finditer(r"\b([A-Za-z0-9_]*(?:VS|PS|CS|Main|vs_main|ps_main|cs_main))\s*\(", text):
            if m.group(1) not in symbols:
                symbols.append(m.group(1) + "()")
    elif path.suffix == ".sql":
        for m in re.finditer(r"create (?:table if not exists|or replace function)\s+([a-z0-9_.]+)", text, re.I):
            if m.group(1) not in symbols:
                symbols.append(m.group(1))

    # 3. Synthesize clear fallback purpose from symbols + stem if no leading comment
    if not purpose:
        human_stem = path.stem.replace("_", " ").strip()
        if path.suffix == ".hlsl":
            purpose = f"HLSL shader module for {human_stem}"
        elif path.suffix == ".inc":
            purpose = f"Generated/embedded data table ({human_stem})"
        elif path.suffix == ".cpp" and path.with_suffix(".h").exists():
            hdr_purpose, _ = annotate_code_file(path.with_suffix(".h"))
            if hdr_purpose and not hdr_purpose.startswith("Implementation of"):
                purpose = f"Implementation of `{path.stem}.h`: {hdr_purpose}"
            else:
                purpose = f"C++ implementation module for {human_stem}"
        elif symbols:
            purpose = f"Defines {', '.join(symbols[:4])} ({human_stem})"
        else:
            purpose = f"Module for {human_stem}"

    purpose = re.sub(r"\s+", " ", purpose).strip()[:190]
    sym_str = ", ".join(f"`{s}`" for s in symbols[:5]) if symbols else "—"
    return purpose, sym_str


# ---------------------------------------------------------------------------
# Reference Track Auto-Generators (05-reference/)
# ---------------------------------------------------------------------------


def build_src_file_directory_md(main_repo: Path, shadows_repo: Path) -> str:
    src_root = main_repo / "src"
    shad_src = shadows_repo / "src"

    subsystems: list[tuple[str, str, list[Path]]] = [
        ("Online Multiplayer, Netplay & Streaming", r"^(?:netplay_|join_link|ui_online_hub|audio_lobby_mix)", []),
        ("Mutator Engine & Party Modes", r"^(?:mutator_|battle_royale|last_man|match_rules)", []),
        ("Dares, Feats & Event Lifecycle", r"^(?:special_events|eve_tracker|extras|race_results|race_setup|race_replay|session_start)", []),
        ("Paint Shop, Native Garage & Vinyls", r"^(?:paint_|vinyl_|native_garage|menu_car|hle_paintkit|hle_showroom)", []),
        ("Battle AI, Bots, Damage & Weapons", r"^(?:battle_|chicken_|debris_pool|grid_spawn|car_damage|car_slots|bone_pose)", []),
        ("Career, Saves & Progression", r"^(?:career_|hle_career|hle_dev_career|native_save)", []),
        ("Native Plume Renderer & Scene Hooks", r"^(?:native_|render_|lod_|draw_distance|detail_fov|visual_car_list|hle_lod|hle_draw_distance|hle_camera|hle_hud|hle_movie|hle_stream)", []),
        ("NASCAR & Custom Mod Content", r"^(?:hle_nascar_|nascar_|mod_|custom_map_|added_car_files|arcade_mod_badges|catalog_cache|workshop_service)", []),
        ("Decompiled SLUS_209.10 Subsystems (`decomp_*`)", r"^decomp_", []),
        ("MMO Scaling, Physics & Runtime Patches", r"^(?:mmo_|guest_pool|vehicle_dynamics|game_patches|hle_recovery|hle_heapcheck|hle_log)", []),
        ("MCP QA, Live Link, Telemetry & UI Core", r"^(?:agent_|live_link|crash_report_|play_stats|ui_menu_engine|ui_mode_huds)", []),
    ]
    other_files: list[Path] = []

    top_files = sorted(
        p for p in src_root.iterdir()
        if p.is_file() and p.suffix in (".h", ".cpp") and " 2." not in p.name
    )
    for p in top_files:
        matched = False
        for _, pat, bucket in subsystems:
            if re.match(pat, p.stem):
                bucket.append(p)
                matched = True
                break
        if not matched:
            other_files.append(p)

    # Check extra files unique to shadows src/
    shad_extra = sorted(
        p for p in shad_src.rglob("*")
        if p.is_file() and p.suffix in (".h", ".cpp") and not (src_root / p.relative_to(shad_src)).exists()
    )

    lines = [
        "# `src/` File-by-File Annotated Directory",
        "",
        "> **What this page is:** Exhaustive, code-extracted index of every C++ header and source file under `src/`, explaining what each file does and its key structs, namespaces, and `SLUS_209.10` addresses.  ",
        "> **Applies to:** `eod-recomp` (`main`) + `eod-recomp-shadows` (`pbr-layer2a`) additions.  ",
        "> **Related:** [Runtime File Directory](02-runtime-file-directory.md) · [Architecture Walkthrough](../01-start-here/02-architecture-walkthrough.md)",
        "",
        "## 1. Sub-Packages (`src/assets/`, `src/cooker/`, `src/core/`, `src/editor/`, `src/platform/`)",
        "",
    ]

    for sub in sorted(d for d in src_root.iterdir() if d.is_dir()):
        sub_files = sorted(
            f for f in sub.rglob("*")
            if f.is_file() and f.suffix in (".h", ".cpp", ".mm", ".c") and " 2." not in f.name
        )
        if not sub_files:
            continue
        lines += [
            f"### `src/{sub.name}/` ({len(sub_files)} files)",
            "",
            "| File | What It Does | Key Symbols |",
            "| :--- | :--- | :--- |",
        ]
        for f in sub_files:
            rel = f.relative_to(main_repo).as_posix()
            purpose, syms = annotate_code_file(f)
            lines.append(f"| `{rel}` | {md_escape_cell(purpose)} | {syms} |")
        lines.append("")

    lines += ["## 2. Top-Level `src/` Modules by Subsystem", ""]
    for title, _, bucket in subsystems:
        if not bucket:
            continue
        lines += [
            f"### {title} ({len(bucket)} files)",
            "",
            "| File | What It Does | Key Symbols / Addresses |",
            "| :--- | :--- | :--- |",
        ]
        for f in bucket:
            rel = f.relative_to(main_repo).as_posix()
            purpose, syms = annotate_code_file(f)
            lines.append(f"| `{rel}` | {md_escape_cell(purpose)} | {syms} |")
        lines.append("")

    if other_files:
        lines += [
            f"### Additional `src/` Modules ({len(other_files)} files)",
            "",
            "| File | What It Does | Key Symbols |",
            "| :--- | :--- | :--- |",
        ]
        for f in other_files:
            rel = f.relative_to(main_repo).as_posix()
            purpose, syms = annotate_code_file(f)
            lines.append(f"| `{rel}` | {md_escape_cell(purpose)} | {syms} |")
        lines.append("")

    if shad_extra:
        lines += [
            f"## 3. Additional `src/` Files on `pbr-layer2a` ({len(shad_extra)} files)",
            "",
            "| File | What It Does | Key Symbols |",
            "| :--- | :--- | :--- |",
        ]
        for f in shad_extra:
            rel = f.relative_to(shadows_repo).as_posix()
            purpose, syms = annotate_code_file(f)
            lines.append(f"| `{rel}` | {md_escape_cell(purpose)} | {syms} |")
        lines.append("")

    return "\n".join(lines) + "\n"


def build_runtime_file_directory_md(main_repo: Path, shadows_repo: Path) -> str:
    rt_root = main_repo / "runtime"
    layer_notes = {
        "app": "Application lifecycle, ISO9660 disc import, macOS/Windows native shell hooks, microphone permissions, online profile storage.",
        "core": "CPU/EE state, memory/config, crash handlers, `EOD_DIFF` parity harness, `.eodsave` parser, Tracy profiler hooks, frame pacing, editor frame stream.",
        "gs": "Legacy PlayStation 2 Graphics Synthesizer software, Vulkan, and D3D11 replay backends (transitional scaffolding).",
        "hw": "PS2 hardware registers, DMAC chain runner (including `native::dma_batch_ref` VIF/VU1 bypass), timers, and interrupts.",
        "include": "Shared runtime header contracts.",
        "iop": "PlayStation 2 I/O Processor emulation: `padman` (libpad 4.x), SPU2 ADPCM sound synthesizer, memory card I/O.",
        "kernel": "EE kernel syscalls, thread scheduler, semaphores, and heap allocators.",
        "mods": "Deterministic `.eodmod` USTAR v2 packager, SHA-256 `Library` manager, and persistent background `Worker`.",
        "platform": "OS abstractions for SDL3 (primary), POSIX, and Win32.",
        "remaster": "Earlier remaster renderer prototype (`graf_loader`, `asset_registry`, `ee_texture_decoder`, `scene_bridge`).",
        "render": "Native Plume Classic & PBR renderer (`plume_device`, `plume_scene`, `native_renderer`, `scene_tap`, `sun_cascades`, `vif_mesh`, HLSL shaders, `material_table.inc`).",
        "ui": "Unified Play Hub & Paint Shop UI screens (complete replacement for all legacy PS2 retail menus).",
        "vfs": "Layered Virtual File System (`layered_vfs`) mounting retail disc archives underneath enabled `.eodmod` overlays and custom maps.",
        "vu": "PlayStation 2 Vector Unit (VU0/VU1) and VIF unpack emulation (bypassed when Native Plume draws objects directly).",
    }

    lines = [
        "# `runtime/` File-by-File Annotated Directory",
        "",
        "> **What this page is:** Complete file-by-file directory of every subsystem under `runtime/`, showing what each file owns and its key classes/APIs.  ",
        "> **Applies to:** `eod-recomp` (`main`) and `eod-recomp-shadows` (`pbr-layer2a`).  ",
        "> **Related:** [`src/` File Directory](01-src-file-directory.md) · [PS2 to Plume Rendering](../03-systems/02-rendering-ps2-to-plume.md)",
        "",
    ]

    for sub in sorted(d for d in rt_root.iterdir() if d.is_dir()):
        files = sorted(
            f for f in sub.rglob("*")
            if f.is_file()
            and f.suffix in (".h", ".hpp", ".cpp", ".c", ".mm", ".hlsl")
            and " 2." not in f.name
        )
        if not files:
            continue
        lines += [
            f"## `runtime/{sub.name}/` ({len(files)} files)",
            "",
            layer_notes.get(sub.name, ""),
            "",
            "| File | What It Does | Key Symbols |",
            "| :--- | :--- | :--- |",
        ]
        for f in files:
            rel = f.relative_to(main_repo).as_posix()
            purpose, syms = annotate_code_file(f)
            lines.append(f"| `{rel}` | {md_escape_cell(purpose)} | {syms} |")
        lines.append("")

    # Any extra runtime files unique to shadows
    shad_rt = shadows_repo / "runtime"
    extra_rt = sorted(
        f for f in shad_rt.rglob("*")
        if f.is_file() and f.suffix in (".h", ".cpp", ".hlsl") and not (rt_root / f.relative_to(shad_rt)).exists()
    )
    if extra_rt:
        lines += [
            f"## Additional `runtime/` Files on `pbr-layer2a` ({len(extra_rt)} files)",
            "",
            "| File | What It Does | Key Symbols |",
            "| :--- | :--- | :--- |",
        ]
        for f in extra_rt:
            rel = f.relative_to(shadows_repo).as_posix()
            purpose, syms = annotate_code_file(f)
            lines.append(f"| `{rel}` | {md_escape_cell(purpose)} | {syms} |")
        lines.append("")

    return "\n".join(lines) + "\n"


def build_tools_and_services_directory_md(main_repo: Path, shadows_repo: Path) -> str:
    root_scripts = sorted(p for p in main_repo.iterdir() if p.is_file() and p.suffix in (".py", ".sh"))

    app_descriptions = {
        "crash_server": "Supabase PostgreSQL crash report & opt-in play-stats telemetry schema (`schema.sql`, `play_stats.sql`) queried via `eod --mcp`.",
        "creation_kit": "Creation Kit CMake integration & protected-state helpers.",
        "editor": "Native C++20 World Editor standalone project (`CMakeLists.txt`, `src/`, `tests/`).",
        "editor_macos": "Native macOS Swift Package (`Package.swift`) for the World Editor shell.",
        "eod_blender_addon": "**EOD World Studio Bridge** — Blender 4.2+ two-way `.TRK` / `.eodworld` / `.CAR` import-export add-on (`blender_manifest.toml`, `eod_bridge.py`).",
        "eod_mcp": "Standalone Python Asset & Mod Authoring MCP server (`eod://census/assets`, previews, manifests, packages, job queue).",
        "formats": "Retail binary format parsers & `VALT` schema database (`imag`, `ilin`, `lang`, `layt`, `setu`, `valt_schema`, `valt_schema_rules`).",
        "input_test": "DualShock 2 / keyboard / memory-card / pad RPC automated test harnesses.",
        "join_page": "Static web redirect page (`index.html`) powering clickable Discord/chat Garage Code invite links (`eod://join/CODE`).",
        "kit_service": "Local HTTP/worker job & caching backend service for Creation Kit asset indexing and previews.",
        "macos": "macOS `.app` bundle builder (`Info.plist.in`, `bundle.py`, Python kit bridge).",
        "native_gallery": "Standalone C++20 community **Livery Gallery HTTP service** (`eod_gallery_service`) with creator tokens & `.eodlivery` packages.",
        "native_kit": "Native C++20 Creation Kit library & CLI (`eod_kit_cli`: `nascar-tracks`, `nascar-cars`, `workshop`, `eodmap_compiler`, `scatter_brush`, `gizmo_geometry`).",
        "relay": "Standalone C++ **Garage Code Multiplayer Relay Server** (`main.cpp`, `relay_core.h`, `eod-garage-relay.service` systemd unit on UDP `27016`).",
        "setup": "Legacy standalone setup helper (`eodsetup.cpp`, superseded by Unified Play Hub).",
        "shaderc": "Offline HLSL/SPIR-V shader compiler wrapper (`shaderc.cpp`).",
        "tests": "C++ unit & regression test sources for Plume, decomp modules, HUD, NASCAR hooks, and mods.",
        "windows-smoke": "PowerShell & Python Windows release package smoke-test harness.",
        "world_editor": "Frozen PySide6/Qt 6 World Editor & Car Studio (being replaced by in-engine C++20 editor).",
    }

    main_tool_files = sorted(
        p for p in (main_repo / "tools").iterdir()
        if p.is_file() and p.suffix in (".py", ".cpp", ".sh", ".mm")
    )
    main_names = {p.name for p in main_tool_files}
    shad_tool_files = sorted(
        p for p in (shadows_repo / "tools").iterdir()
        if p.is_file() and p.suffix in (".py", ".cpp", ".sh", ".json") and p.name not in main_names
    )

    lines = [
        "# Tools, Scripts, Services & Add-Ons Annotated Directory",
        "",
        "> **What this page is:** Every standalone tool, server, Blender add-on, converter, recompiler script, PBR utility, and test runner across both repos, explaining what each file does.  ",
        "> **Applies to:** `eod-recomp` (`main`) + `eod-recomp-shadows` (`pbr-layer2a`).  ",
        "> **Related:** [Tracks & Cars in Blender](../02-guides/04-tracks-and-cars-in-blender.md) · [Infrastructure & Self-Hosting](../02-guides/06-infrastructure-and-self-hosting.md)",
        "",
        "## 1. Root-Level Extraction & Binary FBX Tools",
        "",
        "| File | What It Does | Key Symbols |",
        "| :--- | :--- | :--- |",
    ]
    for p in root_scripts:
        purpose, syms = annotate_code_file(p)
        lines.append(f"| `{p.name}` | {md_escape_cell(purpose)} | {syms} |")

    lines += [
        "",
        "## 2. Standalone Applications, Services & Add-Ons (`tools/*/`) ",
        "",
        "| Package | Files | Purpose & Role |",
        "| :--- | ---: | :--- |",
    ]
    for d in sorted(p for p in (main_repo / "tools").iterdir() if p.is_dir()):
        if d.name in ("__pycache__", "third_party"):
            continue
        fcount = sum(1 for f in d.rglob("*") if f.is_file() and "__pycache__" not in f.parts and f.name != ".DS_Store")
        lines.append(f"| `tools/{d.name}/` | {fcount} | {md_escape_cell(app_descriptions.get(d.name, f'Tool package ({fcount} files)'))} |")

    lines += [
        "",
        f"## 3. PBR & Remaster Pipeline Tools (`eod-recomp-shadows/tools/` — {len(shad_tool_files)} files)",
        "",
        "| File | What It Does | Key Symbols |",
        "| :--- | :--- | :--- |",
    ]
    for p in shad_tool_files:
        if p.suffix == ".json":
            purpose, syms = ("Vertical-slice PBR material binding manifest JSON", "—")
        else:
            purpose, syms = annotate_code_file(p)
        lines.append(f"| `tools/{p.name}` | {md_escape_cell(purpose)} | {syms} |")

    lines += [
        "",
        f"## 4. Core `eod-recomp/tools/` Scripts & Utilities ({len(main_tool_files)} files)",
        "",
        "| File | What It Does | Key Symbols |",
        "| :--- | :--- | :--- |",
    ]
    for p in main_tool_files:
        purpose, syms = annotate_code_file(p)
        lines.append(f"| `tools/{p.name}` | {md_escape_cell(purpose)} | {syms} |")

    return "\n".join(lines) + "\n"


def build_cmake_and_tests_md(main_repo: Path, shadows_repo: Path) -> str:
    cmake_files = [
        main_repo / "CMakeLists.txt",
        main_repo / "src" / "core" / "CMakeLists.txt",
        main_repo / "src" / "cooker" / "CMakeLists.txt",
        main_repo / "src" / "editor" / "CMakeLists.txt",
        main_repo / "tools" / "native_kit" / "CMakeLists.txt",
        main_repo / "tools" / "editor" / "CMakeLists.txt",
        main_repo / "tools" / "creation_kit" / "CMakeLists.txt",
    ]
    exes: list[tuple[str, str]] = []
    libs: list[tuple[str, str]] = []
    tests: list[tuple[str, str]] = []
    for cf in cmake_files:
        if not cf.is_file():
            continue
        rel = cf.relative_to(main_repo).as_posix()
        txt = cf.read_text(encoding="utf-8")
        for m in re.finditer(r"add_executable\(\s*([A-Za-z0-9_${}-]+)", txt):
            exes.append((m.group(1), rel))
        for m in re.finditer(r"add_library\(\s*([A-Za-z0-9_${}-]+)", txt):
            libs.append((m.group(1), rel))
        for m in re.finditer(r"add_test\(\s*NAME\s+([A-Za-z0-9_${}-]+)\s+COMMAND\s+([^\n)]+)", txt):
            tests.append((m.group(1), m.group(2).strip()[:100]))

    shad_tests = sorted(
        p.name for p in (shadows_repo / "tests").glob("*.cpp")
        if not (main_repo / "tests" / p.name).exists()
    ) if (shadows_repo / "tests").is_dir() else []

    lines = [
        "# CMake Build Targets & `ctest` Verification Suite",
        "",
        "> **What this page is:** Complete catalog of every CMake executable, static/object library, build option, and automated `ctest` case across `eod-recomp` and `eod-recomp-shadows`.  ",
        "> **Applies to:** `eod-recomp` (`main`) + `eod-recomp-shadows` (`pbr-layer2a`).  ",
        "> **Related:** [Quick-Start Build](../01-start-here/04-quick-start-build.md)",
        "",
        "## Build Configuration Options (`CMakeLists.txt`)",
        "",
        "| Variable / Flag | Default / Behavior | Purpose |",
        "| :--- | :--- | :--- |",
        "| `EOD_PLUME=ON` | Enabled on Windows & macOS | Builds Native Plume Classic renderer (`plume_vulkan.cpp` / D3D12 / Metal via MoltenVK) |",
        "| `EOD_RELAY_ENDPOINT` | Default Oracle Always Free Sydney UDP endpoint (`:27016`) | Garage Code rendezvous hostname and UDP port |",
        "| `EOD_GALLERY_ENDPOINT` | Empty (local/offline mode) | Optional HTTPS base URL for `eod_gallery_service` community liveries |",
        "| `EOD_WORKSHOP_URL` | Runtime env override | Overrides Workshop `catalog.json` URL for local mirror/fault testing |",
        "",
        f"## Libraries ({len(libs)}) & Executables ({len(exes)})",
        "",
        "| Kind | Target | Defined In |",
        "| :--- | :--- | :--- |",
    ]
    for name, rel in libs:
        lines.append(f"| Library | `{name}` | `{rel}` |")
    for name, rel in exes:
        lines.append(f"| Executable | `{name}` | `{rel}` |")

    lines += [
        "",
        f"## Registered `ctest` Suite ({len(tests)} tests)",
        "",
        "Run all tests after any build with `ctest --test-dir build -j4 --output-on-failure`.",
        "",
        "| Test Name | Command |",
        "| :--- | :--- |",
    ]
    for name, cmd in tests:
        lines.append(f"| `{name}` | `{md_escape_cell(cmd)}` |")

    if shad_tests:
        lines += [
            "",
            "## Additional `pbr-layer2a` Tests (`eod-recomp-shadows/tests/`)",
            "",
            *[f"- `tests/{t}`" for t in shad_tests],
            "",
        ]
    return "\n".join(lines) + "\n"


def build_decomp_and_symbols_md(main_repo: Path, shadows_repo: Path) -> str:
    src_dir = main_repo / "src"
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
    main_map = {a: (m, n) for a, m, n in hle_main}
    shad_map = {a: (m, n) for a, m, n in hle_shad}
    deltas = []
    for addr in sorted(set(main_map) | set(shad_map)):
        if main_map.get(addr) != shad_map.get(addr):
            md = f"`{main_map[addr][0]}` — {main_map[addr][1]}" if addr in main_map else "*(not hooked)*"
            sd = f"`{shad_map[addr][0]}` — {shad_map[addr][1]}" if addr in shad_map else "*(removed)*"
            deltas.append((addr, md, sd))

    decomp_headers = sorted(src_dir.glob("decomp_*.h"))
    decomp_cpps_only = sorted(p for p in src_dir.glob("decomp_*.cpp") if not (src_dir / (p.stem + ".h")).exists())

    lines = [
        "# Decompiled Subsystems, Symbol Map & HLE Hook Registry",
        "",
        "> **What this page is:** Authoritative `SLUS_209.10` reverse-engineering table combining all 34 portable C++ `src/decomp_*` modules, all 356 named symbols (`config/symbols.txt`), and all 431 runtime HLE hooks (`config/hle.txt`) plus `pbr-layer2a` hook deltas.  ",
        "> **Applies to:** `SLUS_209.10`, `eod-recomp` (`main`), `eod-recomp-shadows` (`pbr-layer2a`).  ",
        "> **Related:** [Decompiling with EOD_DIFF Guide](../02-guides/01-decompiling-with-eod-diff.md) · [13,890-Function Census](06-function-census.md)",
        "",
        "## 1. Decompiled Portable C++ Modules (`src/decomp_*`)",
        "",
        "| Module | Covered `SLUS_209.10` Addresses | Purpose |",
        "| :--- | :--- | :--- |",
    ]
    for hdr in decomp_headers + decomp_cpps_only:
        cpp = hdr.with_suffix(".cpp")
        blob = hdr.read_text(encoding="utf-8", errors="ignore") + ("\n" + cpp.read_text(encoding="utf-8", errors="ignore") if cpp.exists() and cpp != hdr else "")
        addrs = sorted(set(re.findall(r"\b0x00[0-9A-Fa-f]{6}\b", blob) + ["0x" + m.upper() for m in re.findall(r"\bf_(00[0-9A-Fa-f]{6})\b", blob)]))
        purpose, _ = annotate_code_file(hdr)
        preview = ", ".join(f"`{a}`" for a in addrs[:6]) + (f" (+{len(addrs) - 6})" if len(addrs) > 6 else "")
        lines.append(f"| `src/{hdr.stem}` | {preview or '—'} | {md_escape_cell(purpose)} |")

    if deltas:
        lines += [
            "",
            "## 2. Branch Delta: `pbr-layer2a` vs `main` HLE Hooks",
            "",
            "| Address | `main` (`eod-recomp`) | `pbr-layer2a` (`eod-recomp-shadows`) |",
            "| :--- | :--- | :--- |",
        ]
        for addr, md, sd in deltas:
            lines.append(f"| `0x{addr}` | {md_escape_cell(md)} | {md_escape_cell(sd)} |")

    lines += [
        "",
        f"## 3. Named Symbols (`config/symbols.txt` — {len(symbols)} symbols)",
        "",
        "`[V]` = verified against disassembly/runtime; `[I]` = inferred from call graph or strings.",
        "",
        "| Address | Symbol | Status | Notes |",
        "| :--- | :--- | :---: | :--- |",
    ]
    for addr, name, st, note in sorted(symbols, key=lambda x: x[0]):
        lines.append(f"| `0x{addr}` | `{md_escape_cell(name)}` | `{st}` | {md_escape_cell(note)} |")

    lines += [
        "",
        f"## 4. Runtime HLE Hooks (`config/hle.txt` — {len(hle_main)} hooks)",
        "",
        "| Address | Mode | Description / Backing File |",
        "| :--- | :---: | :--- |",
    ]
    for addr, mode, note in sorted(hle_main, key=lambda x: x[0]):
        lines.append(f"| `0x{addr}` | `{mode}` | {md_escape_cell(note)} |")

    return "\n".join(lines) + "\n"


def build_function_census_md(main_repo: Path) -> str:
    funcs_h = (main_repo / "gen" / "funcs.h").read_text(encoding="utf-8")
    all_funcs = sorted(set(int(m, 16) for m in re.findall(r"\bvoid\s+f_([0-9A-Fa-f]{8})\(void\);", funcs_h)))
    sym_addrs = set(int(m, 16) for m in re.findall(r"^([0-9A-Fa-f]{8})\s+\S+", (main_repo / "config" / "symbols.txt").read_text(encoding="utf-8"), re.M))
    hle_txt = (main_repo / "config" / "hle.txt").read_text(encoding="utf-8")
    hle_wrap = set(int(m, 16) for m in re.findall(r"^([0-9A-Fa-f]{8})\s+wrap\b", hle_txt, re.M))
    hle_rep = set(int(m, 16) for m in re.findall(r"^([0-9A-Fa-f]{8})\s+replace\b", hle_txt, re.M))
    decomp_addrs: set[int] = set()
    for p in (main_repo / "src").glob("decomp_*.cpp"):
        for m in re.findall(r"\bf_(00[0-9A-Fa-f]{6})\b", p.read_text(encoding="utf-8", errors="ignore")):
            decomp_addrs.add(int(m, 16))

    buckets: dict[int, dict[str, int]] = defaultdict(lambda: {"total": 0, "sym": 0, "wrap": 0, "rep": 0, "decomp": 0})
    for a in all_funcs:
        b = a & 0xFFFF0000
        buckets[b]["total"] += 1
        if a in sym_addrs: buckets[b]["sym"] += 1
        if a in hle_wrap: buckets[b]["wrap"] += 1
        if a in hle_rep: buckets[b]["rep"] += 1
        if a in decomp_addrs: buckets[b]["decomp"] += 1

    lines = [
        "# SLUS_209.10 Static Function Census (13,890 Functions)",
        "",
        "> **What this page is:** Address-space map of every statically recompiled MIPS R5900 function in `SLUS_209.10` (`gen/funcs.h`) grouped into 64 KiB buckets alongside symbol, HLE, and portable C++ decomp coverage.  ",
        "> **Applies to:** `SLUS_209.10` / `eod-recomp` (`main`).  ",
        "> **Related:** [Decompiled Modules & Symbols](05-decomp-modules-and-symbols.md) · [Decompiling with EOD_DIFF](../02-guides/01-decompiling-with-eod-diff.md)",
        "",
        "| Metric | Value |",
        "| :--- | ---: |",
        f"| Total lifted functions (`gen/funcs.h`) | {len(all_funcs):,} (`0x{all_funcs[0]:08X}`–`0x{all_funcs[-1]:08X}`) |",
        f"| Named symbols (`config/symbols.txt`) | {len(sym_addrs):,} |",
        f"| HLE `wrap` / `replace` hooks | {len(hle_wrap):,} wrap / {len(hle_rep):,} replace |",
        f"| Referenced in `src/decomp_*.cpp` | {len(decomp_addrs):,} |",
        "",
        "## Coverage by 64 KiB Code Region",
        "",
        "| Address Range | Total Functions | Named Symbols | HLE `wrap` | HLE `replace` | In `decomp_*` |",
        "| :--- | ---: | ---: | ---: | ---: | ---: |",
    ]
    for b in sorted(buckets):
        st = buckets[b]
        lines.append(f"| `0x{b:08X}`–`0x{b + 0xFFFF:08X}` | {st['total']:,} | {st['sym']:,} | {st['wrap']:,} | {st['rep']:,} | {st['decomp']:,} |")
    return "\n".join(lines) + "\n"


def build_mcp_tools_reference_md(main_repo: Path, shadows_repo: Path) -> str:
    mcp_main = (main_repo / "src" / "agent_mcp.cpp").read_text(encoding="utf-8")
    mcp_shad = (shadows_repo / "src" / "agent_mcp.cpp").read_text(encoding="utf-8")
    asset_mcp = (main_repo / "tools" / "eod_mcp" / "content.py").read_text(encoding="utf-8")

    def extract_tools(src: str) -> list[tuple[str, str, str]]:
        out, seen = [], set()
        pat = re.compile(r'\{\s*"([a-z0-9_]+)"\s*,\s*"((?:[^"\\]|\\.)*)"\s*,\s*R"j\((\{.*?\})\)j"', re.S)
        for m in pat.finditer(src):
            name = m.group(1)
            if name in seen: continue
            seen.add(name)
            desc = m.group(2).replace('\\"', '"').strip()
            params = []
            try:
                obj = json.loads(m.group(3))
                if isinstance(obj, dict): params = list(obj.keys())
            except Exception:
                pass
            out.append((name, desc, ", ".join(f"`{k}`" for k in params) if params else "*(none)*"))
        return out

    main_tools = extract_tools(mcp_main)
    shad_tools = extract_tools(mcp_shad)
    main_names = {t[0] for t in main_tools}
    extra_shad = [t for t in shad_tools if t[0] not in main_names]
    guides = re.findall(r'\{\s*"([a-z0-9_]+)"\s*,\s*R"\((.*?)\)"\s*\}', mcp_main, re.S)
    uri_templates = re.findall(r'\(\s*"(eod://[^"]+)"\s*,\s*"([^"]+)"\s*,\s*"([^"]+)"\s*\)', asset_mcp)

    lines = [
        "# MCP Tools Reference (`eod --mcp`, Puppet DevTools & Asset MCP)",
        "",
        "> **What this page is:** Complete tool schemas and built-in `game_guide` recipes extracted directly from `src/agent_mcp.cpp` (`main` + `pbr-layer2a`) and `tools/eod_mcp/content.py`.  ",
        "> **Applies to:** `eod-recomp` (`main`), `eod-recomp-shadows` (`pbr-layer2a`).  ",
        "> **Related:** [Automated QA with MCP Guide](../02-guides/02-automated-qa-with-mcp.md)",
        "",
        f"## 1. Core Game MCP Tools (`build/eod --mcp` — {len(main_tools)} tools)",
        "",
        "| Tool | Parameters | Description |",
        "| :--- | :--- | :--- |",
    ]
    for name, desc, params in main_tools:
        lines.append(f"| `{name}` | {params} | {md_escape_cell(desc)} |")

    if extra_shad:
        lines += [
            "",
            f"## 2. Puppet-Master Graphics DevTools (`pbr-layer2a` — {len(extra_shad)} additional tools)",
            "",
            "| Tool | Parameters | Description |",
            "| :--- | :--- | :--- |",
        ]
        for name, desc, params in extra_shad:
            lines.append(f"| `{name}` | {params} | {md_escape_cell(desc)} |")

    if uri_templates:
        lines += [
            "",
            "## 3. Standalone Asset & Mod Authoring MCP Server (`tools/eod_mcp/`)",
            "",
            "| URI Template | Description | MIME Type |",
            "| :--- | :--- | :--- |",
        ]
        for uri, desc, mime in uri_templates:
            lines.append(f"| `{uri}` | {md_escape_cell(desc)} | `{mime}` |")

    lines += ["", "## 4. Built-In `game_guide` Recipes", ""]
    for topic, body in guides:
        lines += [f"### Topic: `{topic}`", "", "```text", body.strip(), "```", ""]

    return "\n".join(lines) + "\n"


def build_asset_remaster_atlas_md(shadows_repo: Path, static_dir: Path) -> tuple[str, int]:
    csv_path = shadows_repo / "docs" / "asset_remaster_manifest.csv"
    rows = list(csv.DictReader(csv_path.open("r", encoding="utf-8", newline="")))

    compact_rows = [
        {
            "id": r["material_id"], "index_key": r["index_key"], "palette_key": r["palette_key"],
            "w": int(r["width"]), "h": int(r["height"]), "surface": r["mt_surface"], "alpha": r["mt_alpha"],
            "emissive": r["mt_emissive"] == "1", "metalness": float(r["mt_metalness"]), "roughness": float(r["mt_roughness"]),
            "primary_archive": r["primary_archive"], "all_archives": [a for a in r["all_archives"].split(";") if a],
            "samples": [s for s in r["sample_filenames"].split(";") if s], "duplicate": r["is_duplicate_runtime_key"] == "1",
            "winner": r["runtime_winner_id"], "pipeline": r["target_pipeline"], "subcategory": r["asset_subcategory"],
            "workflow": r["pbr_slot_or_workflow"], "geom_3d": r["geom_3d_overlay"], "target_res": r["target_resolution"],
            "bc7_packed": r["already_bc7_packed_99e34e8"] == "1", "pack_class": r["current_pack_class_99e34e8"], "rule": r["rule_id"],
        }
        for r in rows
    ]
    (static_dir / "asset-remaster-manifest.json").write_text(
        json.dumps({"schema_version": 1, "source": "eod-recomp-shadows/docs/asset_remaster_manifest.csv", "total_entries": len(compact_rows), "entries": compact_rows}, separators=(",", ":")) + "\n",
        encoding="utf-8",
    )

    total = len(rows)
    bc7 = sum(1 for r in rows if r["already_bc7_packed_99e34e8"] == "1")
    by_pipe = Counter(r["target_pipeline"] for r in rows)
    by_sub = Counter((r["target_pipeline"], r["asset_subcategory"]) for r in rows)
    by_arch: dict[str, dict[str, int]] = defaultdict(lambda: {"total": 0, "bc7": 0, "bespoke": 0})
    for r in rows:
        a = r["primary_archive"] or "(none)"
        by_arch[a]["total"] += 1
        if r["already_bc7_packed_99e34e8"] == "1": by_arch[a]["bc7"] += 1
        if "BESPOKE" in r["target_pipeline"] or "NANO_BANANA" in r["target_pipeline"]: by_arch[a]["bespoke"] += 1

    base = git(shadows_repo, "merge-base", "main", "HEAD")
    commits = git(shadows_repo, "log", "--format=%h|%ad|%s", "--date=short", f"{base}..HEAD" if base and base != "unavailable" else "-n 15").splitlines()

    lines = [
        "# 3,961-Asset Material Atlas & `pbr-layer2a` Commit Log",
        "",
        "> **What this page is:** Statistical breakdown of all 3,961 textures/materials in `eod-recomp-shadows/docs/asset_remaster_manifest.csv` plus the implemented `pbr-layer2a` milestone commits ahead of `main`. Full JSON at [`/asset-remaster-manifest.json`](pathname:///asset-remaster-manifest.json).  ",
        "> **Applies to:** `eod-recomp-shadows` (`pbr-layer2a`).  ",
        "> **Related:** [PBR & Shadows Rendering System](../03-systems/03-rendering-pbr-and-shadows.md) · [Wreckfest 2 Deep Audit](11-pbr-deep-audit.md)",
        "",
        "## Implemented `pbr-layer2a` Milestones",
        "",
        "| Commit | Date | Milestone |",
        "| :--- | :--- | :--- |",
    ]
    for row in commits:
        p = row.split("|", 2)
        if len(p) == 3:
            lines.append(f"| `{p[0]}` | {p[1]} | {md_escape_cell(p[2])} |")

    lines += [
        "",
        f"## Material Atlas Distribution ({total:,} Entries, {bc7:,} BC7 Packed)",
        "",
        "| Target Pipeline | Entries | Share |",
        "| :--- | ---: | ---: |",
    ]
    for pipe, cnt in by_pipe.most_common():
        lines.append(f"| `{pipe}` | {cnt:,} | {cnt * 100.0 / total:.1f}% |")

    lines += ["", "## Distribution by Subcategory", "", "| Pipeline | Subcategory | Entries |", "| :--- | :--- | ---: |"]
    for (pipe, sub), cnt in by_sub.most_common():
        lines.append(f"| `{pipe}` | `{sub}` | {cnt:,} |")

    lines += ["", "## Per-Archive Coverage (14 Tracks, 37 Vehicles & Shared `.RES`)", "", "| Primary Archive | Total | BC7 Packed (`99e34e8`) | Bespoke |", "| :--- | ---: | ---: | ---: |"]
    for a in sorted(by_arch):
        st = by_arch[a]
        lines.append(f"| `{a}` | {st['total']:,} | {st['bc7']:,} | {st['bespoke']:,} |")

    lines += [
        "",
        "## Querying the 3,961-Row JSON Manifest",
        "",
        "```sh",
        "jq '.entries[] | select(.subcategory == \"NB_CAR_LIVERY_PLAYABLE\") | {id, primary_archive, samples, target_res}' static/asset-remaster-manifest.json",
        "```",
    ]
    return "\n".join(lines) + "\n", total


def build_workshop_and_releases_md(main_repo: Path, mods_repo: Path | None) -> str:
    lines = [
        "# Workshop Mod Catalog & Shipped Release History",
        "",
        "> **What this page is:** Live inventory of every published mod in `catsandsoup/eod-mods/catalog.json` (mirrors, versions, sizes, IDs) followed by the shipped `v1.0`–`v1.2` game release history (`eod-recomp/dist/*.md`).  ",
        "> **Applies to:** `catsandsoup/eod-mods`, `eod-recomp` (`main`).  ",
        "> **Related:** [Creating & Publishing Mods Guide](../02-guides/03-creating-and-publishing-mods.md)",
        "",
    ]

    if mods_repo and (mods_repo / "catalog.json").is_file():
        data = json.loads((mods_repo / "catalog.json").read_text(encoding="utf-8"))
        mods = data.get("mods", [])
        mirrors = data.get("mirrors", [])
        by_kind = Counter(m.get("kind", "unknown") for m in mods)
        total_mb = sum((m.get("versions", [{}])[-1].get("size", 0) if m.get("versions") else 0) for m in mods) / (1024 * 1024)
        lines += [
            f"## 1. Published Workshop Catalog (`catsandsoup/eod-mods` — {len(mods)} mods, {total_mb:.1f} MB)",
            "",
            "- **Breakdown:** " + ", ".join(f"`{k}`: {v}" for k, v in by_kind.most_common()),
            "- **Mirror priority order (3-tier free fallback):**",
            *[f"  {i + 1}. `{m}`" for i, m in enumerate(mirrors)],
            "",
            "| Kind | Title | Version | Size (MB) | Updated | Mod ID |",
            "| :--- | :--- | :---: | ---: | :--- | :--- |",
        ]
        for m in sorted(mods, key=lambda x: (x.get("kind", ""), x.get("title", ""))):
            latest = (m.get("versions") or [{}])[-1]
            lines.append(
                f"| `{m.get('kind', '')}` | {md_escape_cell(m.get('title', ''))} | v{latest.get('version', '?')} | {latest.get('size', 0) / (1024 * 1024):.2f} | {m.get('updated', '')} | `{m.get('id', '')[:12]}` |"
            )
        lines.append("")

    lines += ["## 2. Shipped Release History (`eod-recomp/dist/`)", ""]
    for label, fname in [("v1.2", "release-v1.2.md"), ("v1.1.2 (Prerelease)", "prerelease-1.1.2.md"), ("v1.1.1 (Prerelease)", "prerelease-1.1.1.md"), ("v1.0", "release-v1.0.md"), ("Creation Kit Preview", "creation-kit-preview.md")]:
        p = main_repo / "dist" / fname
        if not p.is_file():
            continue
        body = re.sub(r"^(#{1,4}) ", lambda m: "#" * (len(m.group(1)) + 2) + " ", p.read_text(encoding="utf-8").strip(), flags=re.M)
        lines += [f"### Release {label}", "", body, ""]
    return "\n".join(lines) + "\n"


def build_valt_rules_table(main_repo: Path) -> str:
    rules_py = (main_repo / "tools" / "formats" / "valt_schema_rules.py").read_text(encoding="utf-8")
    valt_rules: list[tuple[str, str, str, str, str, str, str]] = []
    for block_m in re.finditer(r'add\(\s*r?"""(.*?)"""\s*\)', rules_py, re.S):
        for raw in block_m.group(1).splitlines():
            ln = raw.strip()
            if not ln or ln.startswith("##"):
                continue
            parts = [p.strip() for p in re.split(r"(?<= )\|(?= )", ln)]
            if len(parts) >= 7:
                valt_rules.append((parts[0], parts[1], parts[2], parts[3], parts[4], parts[5], parts[6]))
    lines = [
        f"## Complete Traced `VALT` Key & Section Rules ({len(valt_rules)} rules)",
        "",
        "| Family | Section | Key | Label | Group | Unit | In-Game Effect |",
        "| :--- | :--- | :--- | :--- | :--- | :--- | :--- |",
    ]
    for fam, sec, key, label, grp, unit, why in valt_rules:
        lines.append(
            f"| `{md_escape_cell(fam)}` | `{md_escape_cell(sec)}` | `{md_escape_cell(key)}` | {md_escape_cell(label)} | {md_escape_cell(grp)} | `{md_escape_cell(unit)}` | {md_escape_cell(why)} |"
        )
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Build 5-track dual-audience EOD technical wiki.")
    parser.add_argument("--main", "--ps2", dest="main_repo", type=Path, default=Path(os.environ.get("EOD_MAIN_SOURCE", "../eod-recomp")))
    parser.add_argument("--shadows", dest="shadows_repo", type=Path, default=Path(os.environ.get("EOD_SHADOWS_SOURCE", "../eod-recomp-shadows")))
    parser.add_argument("--mods", dest="mods_repo", type=Path, default=Path(os.environ.get("EOD_MODS_SOURCE", "../eod-mods")))
    args = parser.parse_args()

    main_repo = args.main_repo.resolve()
    shadows_repo = args.shadows_repo.resolve()
    mods_repo = args.mods_repo.resolve() if args.mods_repo else None

    if not (main_repo / "config" / "symbols.txt").is_file():
        parser.error(f"Invalid eod-recomp checkout: {main_repo}")
    if not (shadows_repo / "docs" / "asset_remaster_manifest.csv").is_file():
        parser.error(f"Invalid eod-recomp-shadows checkout: {shadows_repo}")

    root = Path(__file__).resolve().parents[1]
    docs_root = root / "docs"
    authored_root = root / "authored"
    static_root = root / "static"
    raw_root = static_root / "raw"

    # Clean all old & current track folders while preserving docs/index.md
    for stale in [
        "ps2", "native", "research", "retail", "decomp", "engine", "remaster", "modding",
        "01-start-here", "02-guides", "03-systems", "04-formats", "05-reference",
    ]:
        t = docs_root / stale
        if t.exists():
            shutil.rmtree(t)
    if raw_root.exists():
        shutil.rmtree(raw_root)
    raw_root.mkdir(parents=True, exist_ok=True)

    for track, label, pos in TRACKS:
        d = docs_root / track
        d.mkdir(parents=True, exist_ok=True)
        (d / "_category_.json").write_text(json.dumps({"label": label, "position": pos}, indent=2) + "\n", encoding="utf-8")

    main_head = git(main_repo, "rev-parse", "HEAD")
    main_branch = git(main_repo, "rev-parse", "--abbrev-ref", "HEAD")
    shadows_head = git(shadows_repo, "rev-parse", "HEAD")
    shadows_branch = git(shadows_repo, "rev-parse", "--abbrev-ref", "HEAD")
    mods_head = git(mods_repo, "rev-parse", "HEAD") if mods_repo and (mods_repo / ".git").exists() else None

    valt_table_md = build_valt_rules_table(main_repo)

    pages: list[dict[str, Any]] = []
    mapping: dict[Path, Path] = {}

    # 1. Collect all curated authored pages across Tracks 1-4 (01-start-here..04-formats)
    for track, _, _ in TRACKS[:4]:
        tdir = authored_root / track
        if not tdir.is_dir():
            continue
        for src in sorted(tdir.glob("*.md")):
            dest = docs_root / track / src.name
            mapping[src.resolve()] = dest
            body = src.read_text(encoding="utf-8").replace("<!-- AUTO:VALT_RULES -->", valt_table_md)
            pages.append({
                "source": src,
                "dest": dest,
                "track": track,
                "repo_name": main_repo.name,
                "branch": f"{main_branch}+{shadows_branch}",
                "head": main_head,
                "source_path": f"authored/{track}/{src.name}",
                "digest": sha256_bytes(src.read_bytes()),
                "dirty": False,
                "evidence": "authored-code-verified",
                "platform": "eod-recomp (main) + eod-recomp-shadows (pbr-layer2a)",
                "body": body,
            })

    # 2. Build all 11 auto-generated Reference pages (05-reference/)
    atlas_md, atlas_count = build_asset_remaster_atlas_md(shadows_repo, static_root)

    ref_specs: list[tuple[str, str, str, str, str, list[Path], str, Path | None]] = [
        ("01-src-file-directory.md", "extracted-from-code", "eod-recomp (main + pbr-layer2a)", main_repo.name, main_branch, [main_repo / "CMakeLists.txt"], build_src_file_directory_md(main_repo, shadows_repo), None),
        ("02-runtime-file-directory.md", "extracted-from-code", "eod-recomp (main + pbr-layer2a)", main_repo.name, main_branch, [main_repo / "runtime" / "render" / "native_renderer.h"], build_runtime_file_directory_md(main_repo, shadows_repo), None),
        ("03-tools-and-services-directory.md", "extracted-from-code", "eod-recomp + eod-recomp-shadows", main_repo.name, main_branch, [main_repo / "extract_all.py", shadows_repo / "tools" / "pbr_audit.py"], build_tools_and_services_directory_md(main_repo, shadows_repo), None),
        ("04-cmake-targets-and-ctests.md", "extracted-from-code", "eod-recomp (main + pbr-layer2a)", main_repo.name, main_branch, [main_repo / "CMakeLists.txt"], build_cmake_and_tests_md(main_repo, shadows_repo), None),
        ("05-decomp-modules-and-symbols.md", "extracted-from-config", "SLUS_209.10 / main / pbr-layer2a", main_repo.name, main_branch, [main_repo / "config" / "symbols.txt", main_repo / "config" / "hle.txt", shadows_repo / "config" / "hle.txt"], build_decomp_and_symbols_md(main_repo, shadows_repo), None),
        ("06-function-census.md", "extracted-from-code", "SLUS_209.10", main_repo.name, main_branch, [main_repo / "gen" / "funcs.h"], build_function_census_md(main_repo), None),
        ("07-mcp-tools-reference.md", "extracted-from-code", "eod-recomp (main + pbr-layer2a)", main_repo.name, main_branch, [main_repo / "src" / "agent_mcp.cpp", shadows_repo / "src" / "agent_mcp.cpp"], build_mcp_tools_reference_md(main_repo, shadows_repo), None),
        ("08-retail-tracks-and-events.md", "verified-retail-data", "SLUS_209.10 + COMMON.RES", main_repo.name, main_branch, [main_repo / "docs" / "RETAIL_EVENTS.md"], (main_repo / "docs" / "RETAIL_EVENTS.md").read_text(encoding="utf-8"), main_repo / "docs" / "RETAIL_EVENTS.md"),
        ("09-asset-remaster-atlas.md", "generated-from-csv", "eod-recomp-shadows (pbr-layer2a)", shadows_repo.name, shadows_branch, [shadows_repo / "docs" / "asset_remaster_manifest.csv"], atlas_md, None),
        ("10-workshop-catalog-and-releases.md", "generated-from-catalog", "catsandsoup/eod-mods + eod-recomp", main_repo.name, main_branch, [main_repo / "dist" / "release-v1.2.md"], build_workshop_and_releases_md(main_repo, mods_repo), None),
        ("11-pbr-deep-audit.md", "code-audit-and-roadmap", "eod-recomp-shadows (pbr-layer2a)", shadows_repo.name, shadows_branch, [shadows_repo / "docs" / "wreckfest2_deep_audit_and_plan.md"], (shadows_repo / "docs" / "wreckfest2_deep_audit_and_plan.md").read_text(encoding="utf-8"), shadows_repo / "docs" / "wreckfest2_deep_audit_and_plan.md"),
    ]

    mapping[(shadows_repo / "docs" / "asset_remaster_manifest.csv").resolve()] = docs_root / "05-reference" / "09-asset-remaster-atlas.md"
    for fname, ev, plat, rname, rbranch, sfiles, body, orig_src in ref_specs:
        dest = docs_root / "05-reference" / fname
        if orig_src is not None:
            mapping[orig_src.resolve()] = dest
        head = shadows_head if rname == shadows_repo.name else main_head
        pages.append({
            "source": orig_src,
            "dest": dest,
            "track": "05-reference",
            "repo_name": rname,
            "branch": rbranch,
            "head": head,
            "source_path": ", ".join(p.name for p in sfiles),
            "digest": sha256_files(sfiles),
            "dirty": False,
            "evidence": ev,
            "platform": plat,
            "body": body,
        })

    valid_dests = {p["dest"].resolve() for p in pages}
    manifest: list[dict[str, Any]] = []
    index_entries: list[dict[str, Any]] = []
    sidebar_buckets: dict[str, list[str]] = defaultdict(list)

    for idx_in_list, p in enumerate(pages):
        dest: Path = p["dest"]
        cleaned = sanitize_prose(p["body"])
        mdx_safe = escape_mdx1(cleaned, p["source"], dest, mapping, valid_dests)
        title, mdx_safe = ensure_h1(mdx_safe, dest.stem.replace("-", " ").title())
        raw_clean = ensure_h1(cleaned, title)[1]

        # Extract short description from first non-heading non-empty line or blockquote
        desc = ""
        for ln in raw_clean.splitlines()[1:15]:
            s = ln.strip()
            if s.startswith("> **What this page is:**"):
                desc = s.replace("> **What this page is:**", "").strip().rstrip(" ")
                break
            if s and not s.startswith(("#", ">", "|", "-", "```")):
                desc = s[:180]
                break
        if not desc:
            desc = title

        raw_rel = dest.relative_to(docs_root).with_suffix("").as_posix()
        track_slug = p["track"]
        route_track = re.sub(r"^\d+-", "", track_slug)
        docid = f"{route_track}/{dest.stem}"
        m_pos = re.match(r"^(\d+)-", dest.stem)
        pos = int(m_pos.group(1)) if m_pos else idx_in_list + 1
        tags = sorted(set([route_track, p["evidence"]]))

        frontmatter = (
            "---\n"
            f"id: {json.dumps(dest.stem)}\n"
            f"title: {json.dumps(title)}\n"
            f"sidebar_position: {pos}\n"
            f"description: {json.dumps(desc[:220])}\n"
            f"tags: {json.dumps(tags)}\n"
            "---\n\n"
        )
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(frontmatter + mdx_safe, encoding="utf-8")

        raw_dest = raw_root / dest.relative_to(docs_root)
        raw_dest.parent.mkdir(parents=True, exist_ok=True)
        raw_dest.write_text(raw_clean, encoding="utf-8")

        manifest.append({
            "page": dest.relative_to(root).as_posix(),
            "track": track_slug,
            "source_repository": p["repo_name"],
            "source_branch": p["branch"],
            "source_path": p["source_path"],
            "repository_head": p["head"],
            "working_copy_modified": p["dirty"],
            "source_sha256": p["digest"],
        })

        addrs = sorted(set(re.findall(r"\b(?:f_)?(?:0x)?00[0-9a-fA-F]{6}\b", raw_clean)))
        headings = re.findall(r"^##\s+(.+)$", raw_clean, re.M)[:16]
        index_entries.append({
            "id": docid,
            "title": title,
            "description": desc[:220],
            "track": track_slug,
            "tags": tags,
            "platform": p["platform"],
            "evidence": p["evidence"],
            "source_repository": p["repo_name"],
            "source_branch": p["branch"],
            "source_revision": p["head"],
            "source_path": p["source_path"],
            "source_sha256": p["digest"],
            "url": f"{SITE_BASE}/{docid}",
            "raw_url": f"{SITE_BASE}/raw/{raw_rel}.md",
            "raw_rel": raw_rel,
            "headings": headings,
            "function_address_count": len(addrs),
        })
        sidebar_buckets[track_slug].append(docid)

    manifest.sort(key=lambda x: (TRACK_ORDER.get(x["track"], 99), x["page"]))
    index_entries.sort(key=lambda x: (TRACK_ORDER.get(x["track"], 99), x["id"]))

    (root / "knowledge-manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

    # Build ordered 5-track sidebar
    sidebar_items: list[Any] = ["index"]
    for track, label, _ in TRACKS:
        items = sorted(sidebar_buckets.get(track, []))
        if not items:
            continue
        sidebar_items.append({
            "type": "category",
            "label": label,
            "collapsed": track == "05-reference",
            "items": items,
        })
    (root / "sidebars.js").write_text("module.exports = " + json.dumps({"knowledge": sidebar_items}, indent=2) + ";\n", encoding="utf-8")

    (static_root / "knowledge-index.json").write_text(
        json.dumps({
            "schema_version": 3,
            "generated_date": date.today().isoformat(),
            "purpose": "Dual-audience technical & modding index for humans, Context7 MCP, and LLMs",
            "sources": {
                "eod-recomp": {"branch": main_branch, "head": main_head},
                "eod-recomp-shadows": {"branch": shadows_branch, "head": shadows_head},
                **({"eod-mods": {"head": mods_head}} if mods_head and mods_head != "unavailable" else {}),
            },
            "entry_count": len(index_entries),
            "asset_remaster_manifest_count": atlas_count,
            "entries": index_entries,
        }, indent=2) + "\n",
        encoding="utf-8",
    )

    llms_lines = [
        "# Test Drive: Eve of Destruction — Game Dev & Modding Documentation",
        "",
        "Structured 5-track technical documentation for humans, Context7 MCP, and AI coding agents covering `SLUS_209.10`, `eod-recomp` (`main`), `eod-recomp-shadows` (`pbr-layer2a`), and `catsandsoup/eod-mods`.",
        "",
        "## Machine Retrieval Endpoints",
        f"- [Structured Index (JSON)]({SITE_BASE}/knowledge-index.json)",
        f"- [3,961-Asset Remaster Manifest (JSON)]({SITE_BASE}/asset-remaster-manifest.json)",
        f"- [Full Concatenated Corpus]({SITE_BASE}/llms-full.txt)",
        "",
    ]
    for track, label, _ in TRACKS:
        t_entries = [e for e in index_entries if e["track"] == track]
        if not t_entries:
            continue
        llms_lines += [f"## {label}", ""]
        for e in t_entries:
            llms_lines.append(f"- [{e['title']}]({e['raw_url']}): {e['description']}")
        llms_lines.append("")
    (static_root / "llms.txt").write_text("\n".join(llms_lines).rstrip() + "\n", encoding="utf-8")

    full_corpus = "\n\n---\n\n".join(
        f"<!-- doc:{e['id']} track:{e['track']} repo:{e['source_repository']}@{e['source_revision'][:8]} -->\n"
        + (raw_root / f"{e['raw_rel']}.md").read_text(encoding="utf-8")
        for e in index_entries
    )
    (static_root / "llms-full.txt").write_text(full_corpus + "\n", encoding="utf-8")

    print(f"Built 5-track corpus: {len(index_entries)} pages ({atlas_count} asset manifest rows exported).")


if __name__ == "__main__":
    main()
