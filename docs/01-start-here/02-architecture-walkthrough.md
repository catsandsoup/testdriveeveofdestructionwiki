---
id: "02-architecture-walkthrough"
title: "End-to-End Architecture Walkthrough"
sidebar_position: 2
description: "A visual, top-to-bottom map of how data flows through *Test Drive: Eve of Destruction* Remastered\u2014from a player's retail PS2 `.iso` all the way to rendered Plume/PBR frames, online multiplayer packets, and community serv"
tags: ["authored-code-verified", "start-here"]
---

# End-to-End Architecture Walkthrough

> **What this page is:** A visual, top-to-bottom map of how data flows through *Test Drive: Eve of Destruction* Remastered—from a player's retail PS2 `.iso` all the way to rendered Plume/PBR frames, online multiplayer packets, and community services.
> **Applies to:** `eod-recomp` (`main`) & `eod-recomp-shadows` (`pbr-layer2a`).
> **Prerequisites:** [Project Overview](01-project-overview.md).

## 1. Full Runtime & Asset Pipeline

```text
  [Player's Retail SLUS_209.10 .iso]          [Workshop Mods (.eodmod v2)]
                 |                                        |
                 v                                        v
     runtime/app/iso9660.cpp                  runtime/mods/mod_library.cpp
     (disc_import.cpp — one-time)             (SHA-256 verified + layered_vfs)
                 |                                        |
                 +-------------------+--------------------+
                                     v
                     src/cooker/ (eod_cooker, parallel)
              0TSR v6 (.TRK/.CAR/.RES) -> EODCOOK v9 (.eodtrack/.eodcar/.eodpak)
                     128-byte aligned zero-decode mmap SoA files
                                     |
                                     v
                runtime/ui/ (Unified Play Hub & 3D Paint Shop)
       Solo | 2-4P Split-Screen | Online / Joint Play | Career | Dares | Workshop
                                     |
                                     v
           +-------------------------+--------------------------+
           |                                                    |
           v                                                    v
  [Simulation & Game Logic]                           [Online & Streaming]
  - 34 portable C++ src/decomp_* modules              - netplay_wire v28 + v3 (0x40..0x5B)
  - 431 HLE hooks (config/hle.txt)                    - Garage Code UDP Relay (Oracle Sydney)
  - EOD_DIFF=1 live parity harness                    - Joint Play (2P split-screen online)
  - 128-car pools & CustomMapCollision BVH            - Hybrid GitHub/P2P Mod Streaming
  - Mutator Engine & 30 Restored Dares                - QOI-style Skin Streaming (0x60..0x67)
  - Remaining lifted gen/rec_*.c (EE CPU)             - 48 kHz Opus Voice Chat
           |
           v
  [Scene Capture & VIF/VU1 Bypass]
  src/render_queue.cpp + src/native_world.cpp
  -> scene_tap::Object / View
  -> native::dma_batch_ref() skips VIF1/VU1 completely
           |
           +-------------------------+--------------------------+
           | (main branch)                                      | (pbr-layer2a branch)
           v                                                    v
  [Native Plume Classic]                              [PBR / Shadows Plume]
  runtime/render/native_renderer.cpp                  - Explicit RenderPassTag (9 passes)
  - 28-byte native::scene::Vertex                     - 2048^2 2-Cascade CSM + 4-Tower Night Atlas
  - SIMD world_visibility.h                           - 4K CC0 HDRI IBL + 8-step PASS_TRACK POM
  - <600 draws/frame draw_batcher                     - 1M-blade GPU 3D Infield Grass + 12-car flatten
  - Plume Vulkan 1.3 / D3D12 / Metal                  - Volumetric Dust/Smoke + SSR + Dual Clearcoat
  - Strict 5K/widescreen HUD anchoring                - Layer 7 HDR + Karis Bloom + AgX + Reproj TAA
                                                      - Hardware BC7 (EODHTX2) across 14 tracks/37 cars
```

## 2. How Each Layer Hands Off Control

### Step A — Boot & Disc Import
On first launch, `runtime/app/disc_import.cpp` and `iso9660.cpp` verify the user's NTSC-U `SLUS_209.10` disc and extract/index retail archives (`DATA/TRK/*.TRK`, `DATA/CAR/*.CAR`, `DATA/RES/*.RES`). `src/cooker/cook.cpp` then compiles them in parallel into `cooked/` (`EODCOOK` v9 `.eodtrack`, `.eodcar`, `shared.eodpak`, `manifest.bin`). If `kAssetSchemaVersion` bumps, the cooker stages a fresh build and swaps `cooked/` atomically.

### Step B — Unified Play Hub (Zero Legacy Menus)
The executable boots straight into `runtime/ui/frontend.cpp` and `play_ui.cpp`. Every action (selecting tracks, cars, AI count up to 128, Dares, Mutator presets, Paint Shop liveries, Workshop downloads, or Online lobbies) mutates native C++ state and launches straight into gameplay via `src/session_start.cpp`—bypassing every legacy PS2 retail menu (`0x00116558`, `0x002A75E0`, etc.).

### Step C — Simulation Tick (`WorldStepTick` & Portable C++)
At 60 Hz, the game runs vehicle physics (`WheelGroundQuery` `0x00212500`, `ChassisSweptBoxCollide` `0x001DE7B0`, `DynamicEntitiesPhysicsStep` `0x00177CA0`), `Bone.mvl` collision deformation (`CarApplyCollisionDamage` `0x0018CA98`), Battle AI/chicken weapons (`src/decomp_battle_ai.cpp`, `decomp_chicken_weapon.cpp`), Mutator rules (`src/mutator_engine.cpp`), and online snapshot/impact/referee sync (`src/netplay_session.cpp`, `netplay_referee.cpp`). Any function listed in `src/decomp_*.cpp` can be bit-checked live against its recompiled MIPS original with `EOD_DIFF=1`.

### Step D — Rendering (Plume Classic vs. PBR Plume)
Instead of interpreting PS2 GS/VU1 packets, `src/render_queue.cpp` and `src/native_world.cpp` push structured `scene_tap::Object` records directly to `runtime/render/native_renderer.cpp`. When the DMAC sees a tagged batch reference, `native::dma_batch_ref()` short-circuits VIF/VU1 completely and Plume renders the decoded 28-byte geometry natively on Vulkan 1.3 / D3D12 / Metal. On `pbr-layer2a`, every submission requires an explicit `RenderPassTag` (`PASS_TRACK`..`PASS_HUD`) feeding the HDR/CSM/IBL/grass/volumetrics/TAA/BC7 pipeline while keeping `PASS_HUD` strictly bit-exact.

### Step E — External Free-Tier Services
- **Workshop (`catsandsoup/eod-mods`):** `src/workshop_service.cpp` pulls `catalog.json` and downloads `.eodmod` files from GitHub Releases (with GitHub Pages & raw fallbacks).
- **Online Rendezvous (`tools/relay/`):** Oracle Cloud Always Free (Sydney, UDP `27016`) handles Garage Code matchmaking, public lobby listings, and UDP relay fallback (`<= 16 MiB` mod cap; direct P2P `<= 64 MiB`).
- **Telemetry (`tools/crash_server/`):** Supabase Free Plan accepts write-only crash dumps and opt-in daily play stats via locked-down RPCs, inspected by developers/agents through `build/eod --mcp`.

## Next Steps

- **Find the exact page for your task →** [Documentation Map ("What Do You Want To Do?")](03-documentation-map.md)
- **Build & run the codebase →** [Quick-Start Build Guide](04-quick-start-build.md)
