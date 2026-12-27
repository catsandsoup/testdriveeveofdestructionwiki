---
id: "TOOLS_AND_SCRIPTS"
title: "Complete Tools, Scripts, Services & Add-Ons Catalog"
tags: ["extracted-from-code", "modding", "tools-and-scripts"]
---

# Complete Tools, Scripts, Services & Add-Ons Catalog

Exhaustive inventory of every standalone application, backend service, Blender add-on, recompiler script, asset converter, PBR packer, and test script across `eod-recomp` (`main`) and `eod-recomp-shadows` (`pbr-layer2a`).

## 1. Root-Level Extraction & Binary FBX Tools

| Script | Purpose |
| :--- | :--- |
| `blender_build_fbx.py` | blender_build_fbx.py - combine an extract_all.py output folder into ONE FBX, sorted into layers. |
| `extract_all.py` | extract_all.py - one-shot "extract everything" for a Test Drive: Eve of Destruction .TRK. |
| `extract_layers.py` | extract_layers.py - export only the layers / categories you pick from a Test Drive: Eve of Destruction .TRK. |
| `fbx_inspect.py` | fbx_inspect.py - independent binary-FBX reader/validator (separate code path from fbx_writer.py). |
| `fbx_writer.py` | fbx_writer.py - minimal, dependency-free binary FBX 7.4 writer (meshes, UV sets, materials, textures). |

## 2. Standalone Services, Editors, MCP Servers & Add-Ons (19 packages)

| Package | Files | Role |
| :--- | ---: | :--- |
| `tools/crash_server/` | 2 | Supabase PostgreSQL crash report & opt-in play-stats telemetry schema (`schema.sql`, `play_stats.sql`) queried via `eod --mcp`. |
| `tools/creation_kit/` | 2 | Creation Kit CMake integration & protected-state helpers. |
| `tools/editor/` | 58 | Native C++ World Editor standalone project (`CMakeLists.txt`, `src/`, `tests/`). |
| `tools/editor_macos/` | 11 | Native macOS Swift Package (`Package.swift`) for the World Editor shell. |
| `tools/eod_blender_addon/` | 3 | **EOD World Studio Bridge** — Blender 4.2+ two-way `.TRK` / `.eodworld` / `.CAR` import-export add-on (`blender_manifest.toml`, `eod_bridge.py`). |
| `tools/eod_mcp/` | 8 | Standalone Python Asset & Mod Authoring MCP server (`eod://census/assets`, previews, manifests, packages, job runner). |
| `tools/formats/` | 10 | Retail binary format parsers and `VALT` schema database (`imag`, `ilin`, `lang`, `layt`, `setu`, `valt_schema`, `valt_schema_rules`). |
| `tools/input_test/` | 6 | DualShock 2 / keyboard / memory-card / pad RPC automated test harnesses. |
| `tools/join_page/` | 1 | Static web redirect page (`index.html`) powering clickable Discord/chat Garage Code invite links. |
| `tools/kit_service/` | 14 | Local HTTP/worker job & caching backend service for Creation Kit asset indexing and previews. |
| `tools/macos/` | 6 | macOS `.app` bundle builder (`Info.plist.in`, `bundle.py`, Python kit bridge). |
| `tools/native_gallery/` | 6 | Standalone C++20 community **Livery Gallery HTTP service** (`eod_gallery_service`) with creator tokens & `.eodlivery` packages. |
| `tools/native_kit/` | 18 | Native C++20 Creation Kit library & CLI (`eod_kit_cli`, `eodmap_compiler`, `asset_library`, `scatter_brush`, `gizmo_geometry`, `navigation_checks`). |
| `tools/relay/` | 3 | Standalone C++ **Garage Code Multiplayer Relay Server** (`main.cpp`, `relay_core.h`, `eod-garage-relay.service` systemd unit). |
| `tools/setup/` | 3 | Legacy standalone setup helper (`eodsetup.cpp`, superseded by Unified Play Hub). |
| `tools/shaderc/` | 1 | Offline HLSL/SPIR-V shader compiler wrapper (`shaderc.cpp`). |
| `tools/tests/` | 109 | C++ unit and regression test sources for Plume, decomp modules, HUD, NASCAR hooks, and mods. |
| `tools/windows-smoke/` | 4 | PowerShell & Python Windows release package smoke-test harness. |
| `tools/world_editor/` | 82 | Frozen PySide6/Qt 6 World Editor & Car Studio (superseded by in-engine C++20 editor per `CPP20_ARCHITECTURE_SPEC.md`). |

## 3. PBR & Graphics Remaster Tools (`eod-recomp-shadows/tools/` — 9 branch-specific tools)

| Tool | Purpose |
| :--- | :--- |
| `tools/build_hdri_pack.py` | Compile tools/hdri_prefilter.cpp and bake all visually matched per-track .hibl HDRI packs. |
| `tools/classify_asset_remaster_manifest.py` | Deterministic full-game texture classification manifest generator for EOD Recomp. |
| `tools/fetch_pbr.py` | Fetch CC0 Photogrammetry PBR Material Scans from Poly Haven & ambientCG via curl. |
| `tools/hdri_prefilter.cpp` | Multi-threaded C++20 Offline HDRI Prefilter & Grading Tool (Zero External Dependencies) |
| `tools/pbr_all_tracks_manifest.json` | Vertical-slice PBR material binding manifest JSON |
| `tools/pbr_audit.py` | Phase 1 PBR Vertical-Slice Audit Tool (Layer 2A). |
| `tools/pbr_pack.py` | Phase 2 PBR Vertical-Slice & Anoka Pilot Packer using Real CC0 Photogrammetry Scans + Toksvig HTX. |
| `tools/pbr_pack_fast.cpp` | tools/pbr_pack_fast.cpp - Fast C++20 Layer 2A PBR Generator, Validator & Toksvig HTX Packer. |
| `tools/pbr_vertical_slice_manifest.json` | Vertical-slice PBR material binding manifest JSON |

## 4. Core Scripts & CLI Utilities (`eod-recomp/tools/` — 101 scripts)

| Script | Purpose |
| :--- | :--- |
| `tools/analyze.py` | Function discovery for the EE executable. |
| `tools/analyze_battle_trace.py` | Summarize sampled EOD_BATTLE_TRACE output; not a gameplay acceptance oracle. |
| `tools/asset_registry.py` | Census of every archive and member on a retail disc (assetId contract v1). |
| `tools/audio.py` | Audio and speech tool for Test Drive: Eve of Destruction. |
| `tools/battle_test_inputs.py` | Adapt the Battle smoke journey to a native map and a longer chase test. |
| `tools/benchmark_world_assets.py` | Time real World Editor track loads with isolated asset caches. |
| `tools/build_career_specials.py` | Career dealer stock for the special vehicles (docs/CAREER_UNLOCKS.md, "Special vehicles"). |
| `tools/build_gameplay_mod.py` | Build opt-in Battle catalogs and selected native dynamic-barrier overlays. |
| `tools/build_integrated_profile.py` | Compose accepted Phantom/Battle/Cup content against retail, with explicit ID migration. |
| `tools/build_mod_profiles.py` | Compose Phantom and Battle overlays without losing either COMMON.RES change. |
| `tools/build_modding_app.py` | Package a separate development Creation Kit; never build or deploy the game. |
| `tools/build_modern_vk_shaders.py` | Compiles runtime/gs/vulkan/modern_vk.hlsl (the modern renderer's Vulkan |
| `tools/build_native_shaders.py` | Compiles runtime/render/native_shaders.hlsl (the native renderer's shaders) to SPIR-V: |
| `tools/build_remaster_shaders.py` | Compiles runtime/remaster/shaders/remaster_pbr.hlsl to SPIR-V: |
| `tools/build_renderer_grid_fixture.py` | Generate a local performance fixture from an extracted EOD disc. |
| `tools/build_shaders.py` | Compiles runtime/gs/d3d11/gs_shaders.hlsl to gs_shaders.inc (DXBC byte |
| `tools/build_vk_shaders.py` | Compiles runtime/gs/vulkan/gs_shaders_vk.hlsl to SPIR-V for the Vulkan GS |
| `tools/career_content_check.py` | Career dealer content check (docs/CAREER_UNLOCKS.md). |
| `tools/contact_sheet.py` | tools/contact_sheet.py &lt;dir> &lt;first_frame> [n] [cols] -- half-size contact sheet of frame_*.png or .ppm (macOS: sips makes the PNG) |
| `tools/convert_ppm_to_png.py` | Repository utility script |
| `tools/create_custom_car.py` | Build and package the custom car 'PHANTOM' for Test Drive: Eve of Destruction. |
| `tools/decomp_scaffold.py` | Fast decompilation scaffold & dossier generator for EOD-Recomp. |
| `tools/dent_preview.py` | Offline damage preview: deform a car's LOD the way TDEOD's VU1 program does |
| `tools/ee_dis.py` | Annotated disassembler for SLUS_209.10. |
| `tools/elf.py` | Minimal ELF32 loader for the PS2 executable. |
| `tools/embed_paint_ui_assets.py` | Embed the authored Paint Shop surface PNGs for the single-executable build. |
| `tools/ensure_phantom_mod.py` | First-run Phantom modded car auto-generator (zero copyrighted disc assets in release). |
| `tools/eod_mod_gui.py` | EOD Recomp - Modding Suite and Vehicle Creator GUI. |
| `tools/extract_movie_bits_reference.py` | Extract a local generated reference for tests. Never distribute the output. |
| `tools/extract_native_weapon_reference.py` | Extract native weapon routines from locally generated code; never ship output. |
| `tools/func_census.py` | Guest function census: live mode-slice runs and the static cross-reference. |
| `tools/gen_decomp_map.py` | Generate an interactive browser-viewable FULL-GAME engine decompilation progression map. |
| `tools/gen_inputs.py` | Fingerprint of every input that decides the contents of gen/. |
| `tools/irx.py` | Disassembler for IOP modules (.irx), with import names. |
| `tools/kit_prototype_data.py` | Extracts the real disc names and values used by docs/design/kit-prototype.html. |
| `tools/make_dmg.sh` | Personal local packaging only; this script never uploads anything. |
| `tools/material_runtime.py` | Builds the native renderer's material table (stage R6, docs/NATIVE_RENDERER.md "Stage R6"): |
| `tools/mod_install.py` | EOD Creation Kit development profiles (docs/CREATION_KIT_TEXTURE_CONTRACTS.md section 6). |
| `tools/mod_package.py` | EOD mod packages (docs/CREATION_KIT_TEXTURE_CONTRACTS.md section 5). |
| `tools/mod_package_v2.py` | Schema v2 (.eodmod) content-addressed mod package format and stack composer. |
| `tools/modding_backend.py` | Native retail asset/project backend shared by editor clients. JSON in, JSON out. |
| `tools/modern_guardrails.py` | R6 Modern look guardrails (docs/MODERN_LOOK_GUARDRAILS.md), numbers only. |
| `tools/modl.py` | MODL (3D Model v9) parser and manipulator for Test Drive: Eve of Destruction. |
| `tools/netplay_compare.py` | Strict ordered diagnostic comparison; no field masking or float tolerance. |
| `tools/netplay_content_manifest.py` | Build a location-independent compatibility manifest for effective TDEOD data. |
| `tools/netplay_verify_invariants.py` | Directive 1 (w3-verify): Deterministic kinematic invariant checker for EOD netplay CSV traces. |
| `tools/p3_compare.py` | P3 Classic parity: live Plume frames vs the offline GS replay of the same frames (numbers only). |
| `tools/p3_hardware_compare.py` | Score manually synchronized PS2 and native Classic frames. See docs/SCENE_CAPTURE.md. |
| `tools/p3_run.sh` | P3 gate run (docs/NATIVE_RENDERER.md "Stage R5"): one headless, muted race with |
| `tools/package_creation_kit_release.py` | Package the development Kit and an isolated runtime without disc/project data. |
| `tools/package_macos_world_editor.py` | Build a relocatable macOS World Editor app with its native game and tools. |
| `tools/package_windows_release.py` | Assemble and verify a standalone Windows x64 release bundle for EOD Remaster + World Editor. |
| `tools/padscript.py` | Builds an EOD_PAD_SCRIPT value from button presses. |
| `tools/paint_shop_atlas_compare.mm` | Offline exact-pixel checker for the approved 1920x1080 atlas. macOS ImageIO |
| `tools/paint_shop_pixel_check.py` | Offline measurement aid for 1920x1080 mockups and headless captures. |
| `tools/publish_release.sh` | Build a public macOS release from a committed revision on origin/main. |
| `tools/r7_audit.py` | Fail the R7 runtime gate on a nonzero or missing shutdown summary. |
| `tools/recomp.py` | Static recompiler: MIPS R5900 (PS2 EE) machine code -> C. |
| `tools/rst0.py` | 0TSR archive container unpacker and repacker for Test Drive: Eve of Destruction (PS2 / Xbox). |
| `tools/run_diff_suite.py` | One-command multi-scene headless EOD_DIFF + EOD_HEAP_CHECK verification runner. |
| `tools/run_online_e2e_suite.py` | Sequential low-CPU master E2E verification suite for ALL online functions. |
| `tools/scenario.py` | Run a named game scenario headless and summarise it: one command per test situation. |
| `tools/scene_capture.py` | Read an EOD_SCENE_CAPTURE recording (runtime/vu/scene_capture.cpp). |
| `tools/scene_view.py` | Test viewer for the decoded-batch emitter (EOD_SCENE_EMIT, docs/SCENE_CAPTURE.md). |
| `tools/sky_export.py` | Native track sky tile-set export, panorama preview, reimport and test artwork. |
| `tools/test_2p_race.sh` | tools/test_2p_race.sh &lt;disc folder> [outdir] |
| `tools/test_app_vulkan.sh` | Verify a relocated personal app draws on the GPU with nothing else installed. |
| `tools/test_battle.sh` | Reproducible scripted-input evidence, not a substitute for hands-on acceptance. |
| `tools/test_gameplay_catalog.sh` | Normal-input Welch acceptance probe; no selection/match RAM injection. |
| `tools/test_online_chickens.py` | Exercise native human and AI Battle weapons over two game processes and a rematch. |
| `tools/test_online_completion.py` | Exercise online completion and rematch in separate headless game processes. |
| `tools/test_online_content_rejoin.py` | Exercise a real incompatible guest and rejoin the same host using installed files. |
| `tools/test_online_driver_names.py` | Drive the lobby's gamertag switch across two native games and a rematch. |
| `tools/test_online_eve_marathon_e2e.py` | Persistent-Lobby Multi-Event Eve Marathon E2E Test (Aggressive Controls + Mod Stream + 200ms/3%). |
| `tools/test_online_impact.py` | Run two or three native EOD clients through the headless Anoka impact fixture. |
| `tools/test_online_join_handshake.py` | Run a real headless client through refusal, retry, and delayed lobby state. |
| `tools/test_online_mod_chaos_e2e.py` | End-to-end 3-instance online mod-streaming & chaotic race verification harness. |
| `tools/test_online_party.py` | Exercise online party recovery before, during and after events with three games. |
| `tools/test_online_pending_join.py` | Check pre-admission Start with a real host and a controlled Garage Code guest. |
| `tools/test_online_rematch.py` | Run a real host and guest through two races. Pass eod, disc folder and fresh log directory. |
| `tools/test_online_special_grid.py` | Verify native Trailer Race hitches or Detention roles on two headless games. |
| `tools/test_present_timing.sh` | CPU-only cadence regression; requires a C++17 compiler, no Vulkan/SDL runtime. |
| `tools/tex.py` | PS2 TEX texture decompiler and compiler for Test Drive: Eve of Destruction. |
| `tools/texture_edit.py` | Layout-preserving edits of native EOD indexed TEX files. |
| `tools/texture_export.py` | Batch export of native TEX mip zero to PNG plus export-manifest.json. |
| `tools/texture_identity.py` | Runtime-observable identity of native indexed EOD TEX resources. |
| `tools/texture_preview.py` | CPU previews of native EOD TEX mip zero; no encoder changes. |
| `tools/trk.py` | Track archive, geometry, collision, and AI tool for Test Drive: Eve of Destruction. |
| `tools/valt.py` | VALT key/value table compiler and decompiler for Test Drive: Eve of Destruction. |
| `tools/valt_schema_build.py` | Rebuilds tools/formats/valt_schema_data.json from the retail disc and SLUS_209.10. |
| `tools/vehicle_export.py` | Export retail EOD vehicles (DATA/CAR/*.CAR) to OBJ + MTL + PNG + vehicle.json. |
| `tools/vehicle_import.py` | Reimport edited vehicle OBJ/textures as native EOD data. |
| `tools/vehicle_materials.py` | Verified retail body material identifiers shared by tooling. |
| `tools/vif_mesh.py` | Repository utility script |
| `tools/vif_patch.py` | In-place geometry patching of native MODL/VIF data (positions, normals, UVs). |
| `tools/vramview.py` | Decode a region of a GS VRAM dump (EOD_DUMP_VRAM) to a PNG. |
| `tools/vudis.py` | VU micro-instruction disassembler (upper + lower). |
| `tools/vurecomp.py` | Ahead-of-time compiler for the game's VU micro programs. |
| `tools/world_collision.py` | Repository utility script |
| `tools/world_export.py` | Export a retail track world (GRAF display list) to OBJ+MTL+PNG and placements.json, |
| `tools/world_graf.py` | Native GRAF (track.grf, directory version 18) world scene parser. |
