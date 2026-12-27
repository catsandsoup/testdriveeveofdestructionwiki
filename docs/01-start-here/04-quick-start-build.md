---
id: "04-quick-start-build"
title: "Quick-Start Build, Run & Verification"
sidebar_position: 4
description: "Exact prerequisites, CMake configure/build commands, `ctest` verification, and first-launch instructions for `eod` (game), `eod_cooker`, `eod_kit_cli`, and `eod --mcp`."
tags: ["authored-code-verified", "start-here"]
---

# Quick-Start Build, Run & Verification

> **What this page is:** Exact prerequisites, CMake configure/build commands, `ctest` verification, and first-launch instructions for `eod` (game), `eod_cooker`, `eod_kit_cli`, and `eod --mcp`.
> **Applies to:** `eod-recomp` (`main`) and `eod-recomp-shadows` (`pbr-layer2a`) on Windows 10/11 x64 and Apple Silicon macOS 12+.
> **Primary source files:** `CMakeLists.txt`, `tools/recomp.py`, `tools/publish_release.sh`.
> **Prerequisites:** [Documentation Map](03-documentation-map.md).

## Prerequisites

- **Compiler & Build Tools:** C++20 compiler (MSVC 2022 on Windows, Apple Clang on macOS), CMake 3.24+, Ninja, Python 3.11+.
- **Graphics Backend:** Plume (`EOD_PLUME=ON`) uses Vulkan 1.3 (Windows/Linux) or Metal via MoltenVK (macOS); SDL3 and Dear ImGui are fetched/vendored under `third_party/`.
- **Retail Disc (for runtime gameplay):** Your own NTSC-U PlayStation 2 *Test Drive: Eve of Destruction* (`SLUS_209.10`) `.iso`. Compilation and unit `ctest` suites do **not** require the disc.

## 1. Regenerate Lifted Code (Only When `config/hle.txt` or `tools/recomp.py` Changes)

```sh
python3 tools/recomp.py
```

`tools/recomp.py` reads `SLUS_209.10`, `config/symbols.txt`, and `config/hle.txt` to emit `gen/funcs.h` (`13,890` function declarations) and `gen/rec_*.c` while applying `IMM_REMAP` patches (such as expanding `CarMgrInit` from 20 to 128 cars).

## 2. Configure & Build in One Shared `build/` Directory

```sh
# Configure with Ninja and Native Plume enabled
cmake -S . -B build -G Ninja -DEOD_PLUME=ON

# Build the main game executable (eod / eod.exe)
cmake --build build --target eod

# Optional: build Creation Kit CLI (needed for NASCAR conversion & Workshop publishing)
cmake --build build --target eod_kit_cli

# Optional: build standalone backend services
cmake --build build --target eod_gallery_service
```

> **Project convention:** Maintain one shared `build/` directory per checkout (avoid creating parallel `build_*` or `out_*` trees) so `eod --mcp` and Play-in-Editor always launch the freshly compiled binary.

## 3. Run the Automated `ctest` Suite

```sh
ctest --test-dir build -j4 --output-on-failure
```

This executes all 60+ C++ unit and integration tests covering Plume budgets, `LayeredVfs`, `.eodmod` packaging, decompiled physics/AI/battle/career/trailer/session modules, HUD edge anchoring, manual recovery, and NASCAR Class 4 / wheel / audio hooks.

## 4. Launch the Game or Automated MCP Server

```sh
# Interactive launch (boots straight into the Unified Play Hub)
./build/eod --fullscreen

# Launch the built-in MCP server (configured in .mcp.json as "eod-game")
./build/eod --mcp

# Invoke any MCP tool directly from the CLI without an MCP client
./build/eod --agent game_guide '{"topic":"start"}'
```

## 5. Build the PBR Graphics Branch (`eod-recomp-shadows` `pbr-layer2a`)

The `pbr-layer2a` checkout uses the same CMake build plus native PBR asset tools:

```sh
# Build game on pbr-layer2a
cmake -S . -B build -G Ninja -DEOD_PLUME=ON
cmake --build build --target eod

# Run PBR culling, shadow cascade & BC7 texture regression tests
ctest --test-dir build -R phase4c --output-on-failure

# Compile the multi-threaded C++ Hardware BC7 (EODHTX2) texture packer
c++ -O3 -std=c++20 tools/pbr_pack_fast.cpp tools/third_party/bc7enc.cpp -o build/pbr_pack_fast -pthread
```

## Track 1 Conclusion — Where To Go Next

You now know what all three repositories do, how data flows from disc to rendered frame, where every doc lives, and how to compile and test `build/eod`. Pick your next track:

- **Ready to perform a concrete engineering task? →** [Track 2: How-To Guides](../02-guides/01-decompiling-with-eod-diff.md)
- **Want to learn how each engine subsystem works? →** [Track 3: Core, Memory & Cooker](../03-systems/01-core-memory-and-cooker.md)
- **Need exact byte layouts for proprietary files? →** [Track 4: `0TSR` Archive Format](../04-formats/01-0tsr-archives.md)
- **Looking up a specific file or symbol? →** [Track 5: `src/` File Directory](../05-reference/01-src-file-directory.md)
