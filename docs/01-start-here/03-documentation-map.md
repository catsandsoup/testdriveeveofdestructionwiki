---
id: "03-documentation-map"
title: "Documentation Map: Find Your Exact Page, File or Format"
sidebar_position: 3
description: "The master routing table for both **human developers/modders** and **Context7 MCP AI agents**. Start here whenever you know *what you want to accomplish* and need the exact guide, architecture spec, format doc, or source"
tags: ["authored-code-verified", "start-here"]
---

# Documentation Map: Find Your Exact Page, File or Format

> **What this page is:** The master routing table for both **human developers/modders** and **Context7 MCP AI agents**. Start here whenever you know *what you want to accomplish* and need the exact guide, architecture spec, format doc, or source file immediately.
> **Applies to:** Entire wiki (`01-start-here` through `05-reference`).
> **Prerequisites:** [Architecture Walkthrough](02-architecture-walkthrough.md).

## "What Do You (or Your Agent) Want To Do?"

| Goal / Task | Start With This Page | Key Format / Reference Follow-Ups | Primary Code Locations |
| :--- | :--- | :--- | :--- |
| **Build the game, cooker, or tests from source** | [Quick-Start Build](04-quick-start-build.md) | [CMake Targets & ctests](../05-reference/04-cmake-targets-and-ctests.md) | `CMakeLists.txt`, `src/core/`, `src/cooker/` |
| **Decompile a PS2 `SLUS_209.10` function & prove parity** | [Decompiling with EOD_DIFF](../02-guides/01-decompiling-with-eod-diff.md) | [Decomp Modules & Symbols](../05-reference/05-decomp-modules-and-symbols.md), [13,890-Function Census](../05-reference/06-function-census.md) | `src/decomp_*.{h,cpp}`, `config/hle.txt`, `runtime/core/diff_harness.h` |
| **Test menus, races, online lobbies, Paint Shop, or PBR automatically** | [Automated QA with MCP](../02-guides/02-automated-qa-with-mcp.md) | [MCP Tools Reference](../05-reference/07-mcp-tools-reference.md) | `src/agent_mcp.cpp`, `src/agent_online_qa.cpp`, `src/live_link.cpp` |
| **Build, pack, test, and publish a `.eodmod` to the Workshop** | [Creating & Publishing Mods](../02-guides/03-creating-and-publishing-mods.md) | [Mods, Liveries & Saves Formats](../04-formats/08-mods-liveries-and-saves.md), [Workshop Catalog](../05-reference/10-workshop-catalog-and-releases.md) | `runtime/mods/`, `src/workshop_service.cpp`, `tools/native_kit/eod_kit_cli.cpp` |
| **Extract or edit tracks & cars in Blender 4.2+ / World Editor** | [Tracks & Cars in Blender](../02-guides/04-tracks-and-cars-in-blender.md) | [GRAF, Collision & Routes](../04-formats/04-graf-collision-and-routes.md), [Models, VIF & Bones](../04-formats/03-models-vif-and-bones.md) | `extract_all.py`, `fbx_writer.py`, `tools/eod_blender_addon/`, `src/editor/` |
| **Convert a *NASCAR: Dirt to Daytona* ISO into EOD mods** | [NASCAR ISO → EOD Pipeline](../02-guides/05-nascar-iso-to-eod-pipeline.md) | [NASCAR Runtime Extensions](../03-systems/09-nascar-runtime-extensions.md), [0TSR Archives](../04-formats/01-0tsr-archives.md) | `src/cooker/nascar_*.{h,cpp}`, `src/hle_nascar_*.{h,cpp}` |
| **Understand or self-host the Relay, Gallery, Supabase & GitHub infra** | [Infrastructure & Self-Hosting](../02-guides/06-infrastructure-and-self-hosting.md) | [Online, Joint Play & Streaming](../03-systems/07-online-joint-play-and-streaming.md) | `tools/relay/`, `tools/native_gallery/`, `tools/crash_server/`, `eod-mods/.github/` |
| **Work on Native Plume Classic (`main`) vs PS2 GS/VU** | [PS2 to Plume Rendering](../03-systems/02-rendering-ps2-to-plume.md) | [`runtime/` File Directory](../05-reference/02-runtime-file-directory.md), [EODCOOK v9 Format](../04-formats/02-eodcook-native-assets.md) | `runtime/render/`, `src/render_queue.cpp`, `src/native_world.cpp` |
| **Work on PBR, Shadows, HDR, 3D Grass, or BC7 (`pbr-layer2a`)** | [PBR & Shadows Rendering](../03-systems/03-rendering-pbr-and-shadows.md) | [3,961-Asset Material Atlas](../05-reference/09-asset-remaster-atlas.md), [Wreckfest 2 Deep Audit](../05-reference/11-pbr-deep-audit.md) | `eod-recomp-shadows/runtime/render/`, `tools/pbr_pack_fast.cpp`, `tools/pbr_audit.py` |
| **Modify car models, bone dents, physics, or 128-car slots** | [Vehicles, Physics & Damage](../03-systems/04-vehicles-physics-and-damage.md) | [Models, VIF & Bones](../04-formats/03-models-vif-and-bones.md), [VALT Tuning Rules](../04-formats/06-valt-and-ui-tables.md) | `src/car_damage.cpp`, `src/car_slots.cpp`, `src/decomp_vehicle_interactions.cpp` |
| **Modify tracks, collision, racing lines, or custom maps** | [Tracks, World & Collision](../03-systems/05-tracks-world-and-collision.md) | [GRAF, Collision & Routes](../04-formats/04-graf-collision-and-routes.md), [Retail Tracks & Events](../05-reference/08-retail-tracks-and-events.md) | `src/cooker/`, `src/core/spatial.h`, `src/custom_map_collision.h` |
| **Debug netplay, Joint Play, mod streaming, or skin streaming** | [Online, Joint Play & Streaming](../03-systems/07-online-joint-play-and-streaming.md) | [Mods, Liveries & Saves Formats](../04-formats/08-mods-liveries-and-saves.md) | `src/netplay_*.{h,cpp}`, `src/paint_network_raster.h` |
| **Work on Unified Play Hub, Paint Shop, or Livery Gallery** | [Unified UI & Paint Shop](../03-systems/08-unified-ui-and-paint-shop.md) | [`runtime/` File Directory](../05-reference/02-runtime-file-directory.md) | `runtime/ui/`, `src/paint_*.{h,cpp}`, `src/vinyl_*.{h,cpp}` |
| **Find what ANY `.cpp`, `.h`, `.hlsl`, or `.py` file does** | [`src/` File Directory](../05-reference/01-src-file-directory.md) | [`runtime/` File Directory](../05-reference/02-runtime-file-directory.md), [Tools & Services Directory](../05-reference/03-tools-and-services-directory.md) | All files across both repos |

## How the 5 Documentation Tracks Progress

1. **`01-start-here/` (Orientation):** Read sequentially to build a complete mental model and compile your first build.
2. **`02-guides/` (How-To Recipes):** Pick the exact cookbook for the task you are executing—every command and snippet is self-contained.
3. **`03-systems/` (Engine Architecture Manual):** Ordered along the real runtime pipeline from Core/Cooker → Rendering → Vehicles/Tracks → Gameplay/AI → Online/Streaming → UI/Paint Shop → NASCAR Runtime.
4. **`04-formats/` (Proprietary Binary Format Specs):** One byte-accurate specification page per format family (`0TSR`, `EODCOOK` v9, `MODL`/`VIF`/`Bone.mvl`, `GRAF`/`SCOL`/`ILIN`, `TEX`/`EODHTX2`, `VALT`, `SPU2`/`ESFX`, `.eodmod`/`.eodlivery`/`.eodsave`).
5. **`05-reference/` (Auto-Generated Codebase & Data Reference):** Rebuilt directly from source files, configs, CSVs, and JSON manifests so it never drifts out of date.

## Next Steps

- **Ready to compile and run tests? →** [Quick-Start Build Guide](04-quick-start-build.md)
