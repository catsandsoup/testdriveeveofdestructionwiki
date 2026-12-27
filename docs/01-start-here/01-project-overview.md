---
id: "01-project-overview"
title: "Project Overview & Repository Map"
sidebar_position: 1
description: "The entry point for understanding *Test Drive: Eve of Destruction* Remastered, its three GitHub repositories/branches, and the engineering principles governing every change."
tags: ["authored-code-verified", "start-here"]
---

# Project Overview & Repository Map

> **What this page is:** The entry point for understanding *Test Drive: Eve of Destruction* Remastered, its three GitHub repositories/branches, and the engineering principles governing every change.
> **Applies to:** `eod-recomp` (`main`), `eod-recomp-shadows` (`pbr-layer2a`), `catsandsoup/eod-mods`, and retail PS2 `SLUS_209.10`.
> **Primary source files:** `README.md`, `CMakeLists.txt`, `config/symbols.txt`, `config/hle.txt`.

## What This Project Is

*Test Drive: Eve of Destruction* (2004, Monster Games / PlayStation 2 `SLUS_209.10`) started here as a static MIPS R5900-to-C recompilation (`13,890` lifted functions in `gen/funcs.h`) and has evolved into a full **native Windows & macOS C++20 PC remaster** with:

- **Native Plume Vulkan/D3D12/Metal rendering** (zero letterboxing, up to 5K resolution, uncapped frame rates, full far-clip world rendering with zero PS2 pop-in).
- **128-car grids** across races, derbies, battles, and custom arenas (up from the PS2's 20-car / 7-unique-chassis caps).
- **Online multiplayer + Joint Play (2P split-screen online)** with Garage Codes, clickable Discord invite links, host migration, live spectating, 48 kHz Opus voice chat, hybrid mod streaming, and live custom Paint Shop skin streaming.
- **Unified Play Hub & 3D Paint Shop** completely replacing every legacy PS2 retail menu.
- **In-game Workshop & Creation Kit** with 32 converted *NASCAR: Dirt to Daytona* tracks, 5 NASCAR vehicle packs, Blender 4.2+ bridge, and a C++20 World Editor.
- **Next-gen PBR/HDR/Shadows branch (`pbr-layer2a`)** adding 2-cascade CSM + 4-tower night stadium shadows, AgX HDR, 4K CC0 HDRI IBL, 1M-blade 3D GPU infield grass, volumetric dust/smoke, SSR + dual-lobe clearcoat, TAA, and Hardware BC7 (`EODHTX2`) across all 14 tracks and 37 vehicles.
- **Self-verifying Game MCP (`build/eod --mcp`) & `EOD_DIFF=1` bit-exact decompilation harness** so both humans and AI agents can prove zero regressions on real running game builds.

## The Three Repositories & Branches

Never mix branch scope when reading or writing code:

| Repository / Branch | Role | Renderer | Key Rule |
| :--- | :--- | :--- | :--- |
| **`eod-recomp` (`main`)** | Shipped Windows x64 & Apple Silicon macOS game (`v1.2+`), C++20 core, cooker, 34 `decomp_*` modules, online netplay, Paint Shop, Workshop, World Editor, `eod --mcp` | **Native Plume Classic** (`native_renderer=true`, `plume_modern=false`) | Keep retail look stable; strip legacy PS2 GS/VU scaffolding as subsystems move to native C++20 |
| **`eod-recomp-shadows` (`pbr-layer2a`)** | Next-gen Wreckfest 2–grade graphics remaster branch (`49` files ahead of `main`, `3,961`-row asset manifest, Puppet-Master MCP DevTools) | **PBR Plume** (`RenderPassTag`, HDR/AgX, CSM/4-tower shadows, 3D grass, BC7 `EODHTX2`) | Strictly separate from `main` until pre-VU1/GS delivery gates (`G1–G10`) close |
| **`catsandsoup/eod-mods` (`main`)** | Public free-hosted Workshop catalog (`catalog.json`), hero/tile art, and `.eodmod` releases (32 NASCAR tracks, 5 car packs, wraps/vinyls) | Consumed by `src/workshop_service.cpp` | 100% free GitHub hosting (Releases + Pages + raw); never paid, never Git LFS |

## Core Architectural Rules (Zero Ambiguity)

1. **Pure C++20 engine & cooker:** New engine, physics, rendering, asset-cooking, and editor code is written in C++20 (`src/core/`, `src/cooker/`, `src/editor/`). The legacy PySide6/Qt World Editor (`tools/world_editor/`) is frozen.
2. **Zero copyrighted game assets in repos:** Players bring their own NTSC-U `SLUS_209.10` `.iso`. No disc data, extracted textures, or original audio is ever committed to any repository.
3. **Bit-exact before lifting limits:** Every decompiled `SLUS_209.10` function under `src/decomp_*.cpp` is verified with `EOD_DIFF=1` (`runtime/core/diff_harness.h`) against its original recompiled function before expanding limits (like 128 cars or custom maps).
4. **Zero legacy menus:** Players boot directly into the Unified Play Hub (`runtime/ui/`) and never fall through to an original PS2 menu from any flow (Solo, Split-Screen, Online, Career, Pause, Results).
5. **100% free-tier community infrastructure:** GitHub hosts mod packages and game releases, Oracle Cloud Always Free (Sydney) runs the Garage Code UDP relay only, and Supabase Free Plan stores write-only crash reports and opt-in daily play stats.

## Next Steps

- **Continue the progression →** [Architecture Walkthrough (End-to-End Pipeline)](02-architecture-walkthrough.md)
- **Jump straight to a task →** [Documentation Map ("What Do You Want To Do?")](03-documentation-map.md)
