---
id: "03-tools-and-services-directory"
title: "Tools, Scripts, Services & Add-Ons Annotated Directory"
sidebar_position: 3
description: "Every standalone tool, server, Blender add-on, converter, recompiler script, PBR utility, and test runner across both repos, explaining what each file does."
tags: ["extracted-from-code", "reference"]
---

# Tools, Scripts, Services & Add-Ons Annotated Directory

> **What this page is:** Every standalone tool, server, Blender add-on, converter, recompiler script, PBR utility, and test runner across both repos, explaining what each file does.
> **Applies to:** `eod-recomp` (`main`) + `eod-recomp-shadows` (`pbr-layer2a`).
> **Related:** [Tracks & Cars in Blender](../02-guides/04-tracks-and-cars-in-blender.md) · [Infrastructure & Self-Hosting](../02-guides/06-infrastructure-and-self-hosting.md)

## 1. Root-Level Extraction & Binary FBX Tools

| File | What It Does | Key Symbols |
| :--- | :--- | :--- |
| `blender_build_fbx.py` | blender_build_fbx.py - combine an extract_all.py output folder into ONE FBX, sorted into layers. | `wanted`, `import_obj`, `collection`, `move`, `base_name` |
| `extract_all.py` | extract_all.py - one-shot "extract everything" for a Test Drive: Eve of Destruction .TRK. | `Cancelled`, `find_blender`, `extract_everything` |
| `extract_layers.py` | extract_layers.py - export only the layers / categories you pick from a Test Drive: Eve of Destruction .TRK. | `layer_defs`, `layer_of_instance`, `valid_layer`, `merge_to_terrain` |
| `fbx_inspect.py` | fbx_inspect.py - independent binary-FBX reader/validator (separate code path from fbx_writer.py). | `FbxError`, `parse`, `meshes`, `inspect` |
| `fbx_writer.py` | fbx_writer.py - minimal, dependency-free binary FBX 7.4 writer (meshes, UV sets, materials, textures). | `Node`, `write_binary_fbx`, `FbxScene` |

## 2. Standalone Applications, Services & Add-Ons (`tools/*/`)

| Package | Files | Purpose & Role |
| :--- | ---: | :--- |
| `tools/crash_server/` | 2 | Supabase PostgreSQL crash report & opt-in play-stats telemetry schema (`schema.sql`, `play_stats.sql`) queried via `eod --mcp`. |
| `tools/creation_kit/` | 2 | Creation Kit CMake integration & protected-state helpers. |
| `tools/editor/` | 58 | Native C++20 World Editor standalone project (`CMakeLists.txt`, `src/`, `tests/`). |
| `tools/editor_macos/` | 11 | Native macOS Swift Package (`Package.swift`) for the World Editor shell. |
| `tools/eod_blender_addon/` | 3 | **EOD World Studio Bridge** — Blender 4.2+ two-way `.TRK` / `.eodworld` / `.CAR` import-export add-on (`blender_manifest.toml`, `eod_bridge.py`). |
| `tools/eod_mcp/` | 8 | Standalone Python Asset & Mod Authoring MCP server (`eod://census/assets`, previews, manifests, packages, job queue). |
| `tools/formats/` | 10 | Retail binary format parsers & `VALT` schema database (`imag`, `ilin`, `lang`, `layt`, `setu`, `valt_schema`, `valt_schema_rules`). |
| `tools/input_test/` | 6 | DualShock 2 / keyboard / memory-card / pad RPC automated test harnesses. |
| `tools/join_page/` | 1 | Static web redirect page (`index.html`) powering clickable Discord/chat Garage Code invite links (`eod://join/CODE`). |
| `tools/kit_service/` | 14 | Local HTTP/worker job & caching backend service for Creation Kit asset indexing and previews. |
| `tools/macos/` | 6 | macOS `.app` bundle builder (`Info.plist.in`, `bundle.py`, Python kit bridge). |
| `tools/native_gallery/` | 6 | Standalone C++20 community **Livery Gallery HTTP service** (`eod_gallery_service`) with creator tokens & `.eodlivery` packages. |
| `tools/native_kit/` | 18 | Native C++20 Creation Kit library & CLI (`eod_kit_cli`: `nascar-tracks`, `nascar-cars`, `workshop`, `eodmap_compiler`, `scatter_brush`, `gizmo_geometry`). |
| `tools/relay/` | 3 | Standalone C++ **Garage Code Multiplayer Relay Server** (`main.cpp`, `relay_core.h`, `eod-garage-relay.service` systemd unit on UDP `27016`). |
| `tools/setup/` | 3 | Legacy standalone setup helper (`eodsetup.cpp`, superseded by Unified Play Hub). |
| `tools/shaderc/` | 1 | Offline HLSL/SPIR-V shader compiler wrapper (`shaderc.cpp`). |
| `tools/tests/` | 109 | C++ unit & regression test sources for Plume, decomp modules, HUD, NASCAR hooks, and mods. |
| `tools/windows-smoke/` | 4 | PowerShell & Python Windows release package smoke-test harness. |
| `tools/world_editor/` | 82 | Frozen PySide6/Qt 6 World Editor & Car Studio (being replaced by in-engine C++20 editor). |

## 3. PBR & Remaster Pipeline Tools (`eod-recomp-shadows/tools/` — 9 files)

| File | What It Does | Key Symbols |
| :--- | :--- | :--- |
| `tools/build_hdri_pack.py` | Compile tools/hdri_prefilter.cpp and bake all visually matched per-track .hibl HDRI packs. | `main` |
| `tools/classify_asset_remaster_manifest.py` | Deterministic full-game texture classification manifest generator for EOD Recomp. | `stem_of`, `parse_material_table`, `load_disc_index`, `load_pbr_pack_tsv`, `primary_archive_of` |
| `tools/fetch_pbr.py` | Fetch CC0 Photogrammetry PBR Material Scans from Poly Haven & ambientCG via curl. | `curl_bytes`, `curl_json`, `curl_download`, `search_previews`, `download_polyhaven` |
| `tools/hdri_prefilter.cpp` | Multi-threaded C++20 Offline HDRI Prefilter & Grading Tool (Zero External Dependencies) Reads Radiance RGBE (.hdr) 4K equirectangular panoramas, applies exact per-track | `Vec3`, `HiblHeader` |
| `tools/pbr_all_tracks_manifest.json` | Vertical-slice PBR material binding manifest JSON | — |
| `tools/pbr_audit.py` | Phase 1 PBR Vertical-Slice Audit Tool (Layer 2A). | `load_material_table`, `lookup_material`, `classify_material_bible` |
| `tools/pbr_pack.py` | Phase 2 PBR Vertical-Slice & Anoka Pilot Packer using Real CC0 Photogrammetry Scans + Toksvig HTX. | `ensure_fast_binary`, `load_disc_texture`, `dilate_zero_alpha_rgb`, `select_vertical_slice_entries`, `resolution_for_entry` |
| `tools/pbr_pack_fast.cpp` | tools/pbr_pack_fast.cpp - Fast C++20 Layer 2A PBR Generator, Validator & Toksvig HTX Packer. Invoked by tools/pbr_pack.py with raw RGBA8 buffers on disk/pipe so 2048x2048 & 1024x1024 | `rgb_to_hsv()`, `read_raw()`, `write_htx()`, `write_htx_bc7()`, `enforce_seamless_rgba()` |
| `tools/pbr_vertical_slice_manifest.json` | Vertical-slice PBR material binding manifest JSON | — |

## 4. Core `eod-recomp/tools/` Scripts & Utilities (101 files)

| File | What It Does | Key Symbols |
| :--- | :--- | :--- |
| `tools/analyze.py` | Function discovery for the EE executable. | `extra_valid`, `load_overrides`, `Program` |
| `tools/analyze_battle_trace.py` | Summarize sampled EOD_BATTLE_TRACE output; not a gameplay acceptance oracle. | `summarize` |
| `tools/asset_registry.py` | Census of every archive and member on a retail disc (assetId contract v1). | `asset_id`, `sha256`, `classify_role`, `analyze_tex`, `analyze_member` |
| `tools/audio.py` | Audio and speech tool for Test Drive: Eve of Destruction. | `decode_spu2_adpcm`, `encode_spu2_adpcm`, `write_wav`, `read_wav`, `sfx_to_wav` |
| `tools/battle_test_inputs.py` | Adapt the Battle smoke journey to a native map and a longer chase test. | — |
| `tools/benchmark_world_assets.py` | Time real World Editor track loads with isolated asset caches. | `find_tracks`, `load_sample`, `run_worker`, `benchmark`, `main` |
| `tools/build_career_specials.py` | Career dealer stock for the special vehicles (docs/CAREER_UNLOCKS.md, "Special vehicles"). | `add_specials`, `build`, `main` |
| `tools/build_gameplay_mod.py` | Build opt-in Battle catalogs and selected native dynamic-barrier overlays. | `section`, `battle_catalog`, `respawn_layout`, `remove_layout_objects`, `read_val` |
| `tools/build_integrated_profile.py` | Compose accepted Phantom/Battle/Cup content against retail, with explicit ID migration. | `merge_valt_records` |
| `tools/build_mod_profiles.py` | Compose Phantom and Battle overlays without losing either COMMON.RES change. | `build_combined_profile`, `main` |
| `tools/build_modding_app.py` | Package a separate development Creation Kit; never build or deploy the game. | `build_layout`, `runtime_config`, `bundle_info`, `main` |
| `tools/build_modern_vk_shaders.py` | Compiles runtime/gs/vulkan/modern_vk.hlsl (the modern renderer's Vulkan | `main` |
| `tools/build_native_shaders.py` | Compiles runtime/render/native_shaders.hlsl (the native renderer's shaders) to SPIR-V: | `main`, `build` |
| `tools/build_remaster_shaders.py` | Compiles runtime/remaster/shaders/remaster_pbr.hlsl to SPIR-V: | `main` |
| `tools/build_renderer_grid_fixture.py` | Generate a local performance fixture from an extracted EOD disc. | `build` |
| `tools/build_shaders.py` | Compiles runtime/gs/d3d11/gs_shaders.hlsl to gs_shaders.inc (DXBC byte | `main` |
| `tools/build_vk_shaders.py` | Compiles runtime/gs/vulkan/gs_shaders_vk.hlsl to SPIR-V for the Vulkan GS | `run`, `compile_entry`, `emit`, `main` |
| `tools/career_content_check.py` | Career dealer content check (docs/CAREER_UNLOCKS.md). | `check_dealer_content`, `main` |
| `tools/contact_sheet.py` | Module for contact sheet | — |
| `tools/convert_ppm_to_png.py` | Defines convert_dir (convert ppm to png) | `convert_dir` |
| `tools/create_custom_car.py` | Build and package the custom car 'PHANTOM' for Test Drive: Eve of Destruction. | `create_phantom_texture`, `create_uicar_thumbnail`, `body_texture_names`, `asset_path`, `car_archive_filename` |
| `tools/decomp_scaffold.py` | Fast decompilation scaffold & dossier generator for EOD-Recomp. | `normalize_addr`, `find_file_case_insensitive`, `XboxFuncInfo`, `XboxMapping`, `XboxContext` |
| `tools/dent_preview.py` | Offline damage preview: deform a car's LOD the way TDEOD's VU1 program does | — |
| `tools/ee_dis.py` | Annotated disassembler for SLUS_209.10. usage: ee_dis.py &lt;hexaddr> [count] disassemble count instructions | `word`, `load_symbols`, `name`, `label_header`, `string_at` |
| `tools/elf.py` | Minimal ELF32 loader for the PS2 executable. | `Section`, `Elf` |
| `tools/embed_paint_ui_assets.py` | Embed the authored Paint Shop surface PNGs for the single-executable build. | — |
| `tools/ensure_phantom_mod.py` | First-run Phantom modded car auto-generator (zero copyrighted disc assets in release). | `ensure_phantom_mod`, `main` |
| `tools/eod_mod_gui.py` | EOD Recomp - Modding Suite and Vehicle Creator GUI. | `edit_career_money`, `default_config_path`, `save_gameplay_settings`, `EodModdingApp` |
| `tools/extract_movie_bits_reference.py` | Extract a local generated reference for tests. Never distribute the output. | — |
| `tools/extract_native_weapon_reference.py` | Extract native weapon routines from locally generated code; never ship output. | `main` |
| `tools/func_census.py` | Guest function census: live mode-slice runs and the static cross-reference. | `pad_timeline`, `camera_keys`, `action`, `write_ini`, `build_map` |
| `tools/gen_decomp_map.py` | Generate an interactive browser-viewable FULL-GAME engine decompilation progression map. | `parse_all_elf_funcs`, `parse_symbols`, `parse_hle`, `parse_diff_runs`, `classify_file_subsystem` |
| `tools/gen_inputs.py` | Fingerprint of every input that decides the contents of gen/. | `input_paths`, `compute`, `write_stamp`, `matches` |
| `tools/irx.py` | Disassembler for IOP modules (.irx), with import names. | `Irx` |
| `tools/kit_prototype_data.py` | Extracts the real disc names and values used by docs/design/kit-prototype.html. | `members`, `table`, `sections`, `first`, `num` |
| `tools/make_dmg.sh` | Personal local packaging only; this script never uploads anything. | — |
| `tools/material_runtime.py` | Builds the native renderer's material table (stage R6, docs/NATIVE_RENDERER.md "Stage R6"): | `stem_of`, `classify_vfx_stem`, `resolve_record`, `classify_unmatched`, `main` |
| `tools/mod_install.py` | EOD Creation Kit development profiles (docs/CREATION_KIT_TEXTURE_CONTRACTS.md section 6). | `jdump`, `profile_dir`, `locked`, `load`, `use_disc` |
| `tools/mod_package.py` | EOD mod packages (docs/CREATION_KIT_TEXTURE_CONTRACTS.md section 5). | `sha`, `file_sha`, `cached_file_sha`, `semver_key`, `check_rel` |
| `tools/mod_package_v2.py` | Schema v2 (.eodmod) content-addressed mod package format and stack composer. | `ModPackageError`, `ModPackageSecurityError`, `ModPackageIntegrityError`, `compute_digests`, `validate_safe_rel_path` |
| `tools/modding_backend.py` | Native retail asset/project backend shared by editor clients. JSON in, JSON out. | `PlainError`, `sha`, `inside`, `archive_path`, `directory` |
| `tools/modern_guardrails.py` | R6 Modern look guardrails (docs/MODERN_LOOK_GUARDRAILS.md), numbers only. | `lum`, `check`, `check_native_only`, `main` |
| `tools/modl.py` | MODL (3D Model v9) parser and manipulator for Test Drive: Eve of Destruction. | `parse_modl`, `retexture_modl`, `export_obj`, `export_json`, `inspect_file` |
| `tools/netplay_compare.py` | Strict ordered diagnostic comparison; no field masking or float tolerance. | `first_difference` |
| `tools/netplay_content_manifest.py` | Build a location-independent compatibility manifest for effective TDEOD data. | `build_manifest`, `main` |
| `tools/netplay_verify_invariants.py` | Directive 1 (w3-verify): Deterministic kinematic invariant checker for EOD netplay CSV traces. | `load_trace`, `format_failure`, `verify_traces` |
| `tools/p3_compare.py` | P3 Classic parity: live Plume frames vs the offline GS replay of the same frames (numbers only). | `load_rgb`, `load_z`, `replay`, `ssim_luma`, `metrics` |
| `tools/p3_hardware_compare.py` | Score manually synchronized PS2 and native Classic frames. See docs/SCENE_CAPTURE.md. | `required_text`, `load_png`, `score_pair`, `compare`, `main` |
| `tools/p3_run.sh` | P3 gate run (docs/NATIVE_RENDERER.md "Stage R5"): one headless, muted race with EOD_NATIVE_ONLY=2 (Plume draws all 3D, the GS only sprites), the GS command stream recorded at | — |
| `tools/package_creation_kit_release.py` | Package the development Kit and an isolated runtime without disc/project data. | `main` |
| `tools/package_macos_world_editor.py` | Build a relocatable macOS World Editor app with its native game and tools. | `run`, `package`, `main` |
| `tools/package_windows_release.py` | Assemble and verify a standalone Windows x64 release bundle for EOD Remaster + World Editor. | `sha256_file`, `verify_ast_import_closure`, `verify_source_inputs`, `verify_staged_bundle` |
| `tools/padscript.py` | Builds an EOD_PAD_SCRIPT value from button presses. | `mask`, `main` |
| `tools/paint_shop_atlas_compare.mm` | Offline exact-pixel checker for the approved 1920x1080 atlas. macOS ImageIO decodes the source JPEG and actual PNG into identical sRGB RGBA buffers. | `Image`, `Stats` |
| `tools/paint_shop_pixel_check.py` | Offline measurement aid for 1920x1080 mockups and headless captures. | `paeth`, `image_rows`, `pixel`, `patch`, `color_delta` |
| `tools/publish_release.sh` | Build a public macOS release from a committed revision on origin/main. | — |
| `tools/r7_audit.py` | Fail the R7 runtime gate on a nonzero or missing shutdown summary. | `check_vu_census`, `main` |
| `tools/recomp.py` | Static recompiler: MIPS R5900 (PS2 EE) machine code -> C. | `sx16`, `simm`, `Unsupported`, `U32`, `S32` |
| `tools/rst0.py` | 0TSR archive container unpacker and repacker for Test Drive: Eve of Destruction (PS2 / Xbox). | `eod_crc`, `unpack_archive` |
| `tools/run_diff_suite.py` | One-command multi-scene headless EOD_DIFF + EOD_HEAP_CHECK verification runner. | `run_scene`, `main` |
| `tools/run_online_e2e_suite.py` | Sequential low-CPU master E2E verification suite for ALL online functions. | `run_2p_impaired_scenario`, `main` |
| `tools/scenario.py` | Run a named game scenario headless and summarise it: one command per test situation. | `pad_script`, `contact_sheet`, `main` |
| `tools/scene_capture.py` | Read an EOD_SCENE_CAPTURE recording (runtime/vu/scene_capture.cpp). | `Run`, `load`, `gif_packets`, `cmd_stats`, `cmd_runs` |
| `tools/scene_view.py` | Test viewer for the decoded-batch emitter (EOD_SCENE_EMIT, docs/SCENE_CAPTURE.md). | `Frame`, `tag`, `load`, `pair_textures`, `role` |
| `tools/sky_export.py` | Native track sky tile-set export, panorama preview, reimport and test artwork. | `sha`, `write_json`, `display_records`, `sky_record`, `decode_parts` |
| `tools/test_2p_race.sh` | tools/test_2p_race.sh &lt;disc folder> [outdir] GOALS: 2-player split screen with two independent controllers. Without two | — |
| `tools/test_app_vulkan.sh` | Verify a relocated personal app draws on the GPU with nothing else installed. Every invocation is headless and muted. No disc data is copied or published. | — |
| `tools/test_battle.sh` | Reproducible scripted-input evidence, not a substitute for hands-on acceptance. Usage: tools/test_battle.sh DISC vanilla\|weapon\|single\|mixed [OUTPUT] [FRAMES] [Dennison\|Home\|Mankato\|Woodly\|A | — |
| `tools/test_gameplay_catalog.sh` | Normal-input Welch acceptance probe; no selection/match RAM injection. | — |
| `tools/test_online_chickens.py` | Exercise native human and AI Battle weapons over two game processes and a rematch. | `ChickenLossPath`, `pad_pulses`, `event_segment`, `wire_events`, `check_event` |
| `tools/test_online_completion.py` | Exercise online completion and rematch in separate headless game processes. | `ResultLossPath`, `BattleRespawnLossPath`, `await_output`, `launch`, `assert_received_voice` |
| `tools/test_online_content_rejoin.py` | Exercise a real incompatible guest and rejoin the same host using installed files. | `main` |
| `tools/test_online_driver_names.py` | Drive the lobby's gamertag switch across two native games and a rematch. | `main` |
| `tools/test_online_eve_marathon_e2e.py` | Persistent-Lobby Multi-Event Eve Marathon E2E Test (Aggressive Controls + Mod Stream + 200ms/3%). | `main` |
| `tools/test_online_impact.py` | Run two or three native EOD clients through the headless Anoka impact fixture. | `DelayedLoopback`, `read_log`, `wait_for`, `start_game`, `records` |
| `tools/test_online_join_handshake.py` | Run a real headless client through refusal, retry, and delayed lobby state. | `header`, `encode_string`, `read_string`, `read_join`, `lobby` |
| `tools/test_online_mod_chaos_e2e.py` | End-to-end 3-instance online mod-streaming & chaotic race verification harness. | `build_host_mod_car`, `launch_instance`, `main` |
| `tools/test_online_party.py` | Exercise online party recovery before, during and after events with three games. | `main` |
| `tools/test_online_pending_join.py` | Check pre-admission Start with a real host and a controlled Garage Code guest. | `main` |
| `tools/test_online_rematch.py` | Run a real host and guest through two races. Pass eod, disc folder and fresh log directory. | — |
| `tools/test_online_special_grid.py` | Verify native Trailer Race hitches or Detention roles on two headless games. | `main` |
| `tools/test_present_timing.sh` | CPU-only cadence regression; requires a C++17 compiler, no Vulkan/SDL runtime. | — |
| `tools/tex.py` | PS2 TEX texture decompiler and compiler for Test Drive: Eve of Destruction. | `gs_addr8`, `upload_addr8`, `write_png`, `read_png` |
| `tools/texture_edit.py` | Layout-preserving edits of native EOD indexed TEX files. | `export_png`, `tint_texture`, `import_png` |
| `tools/texture_export.py` | Batch export of native TEX mip zero to PNG plus export-manifest.json. | `ExportError`, `atomic_write`, `check_dest`, `output_relative`, `safe_target` |
| `tools/texture_identity.py` | Runtime-observable identity of native indexed EOD TEX resources. | `fnv1a64`, `index_plane`, `texture_identity` |
| `tools/texture_preview.py` | CPU previews of native EOD TEX mip zero; no encoder changes. | `decode_preview` |
| `tools/trk.py` | Track archive, geometry, collision, and AI tool for Test Drive: Eve of Destruction. | `decompile_ild`, `compile_ild`, `decompile_nascar_ild`, `convert_nascar_ild_to_eod`, `export_ild_to_obj` |
| `tools/valt.py` | VALT key/value table compiler and decompiler for Test Drive: Eve of Destruction. | `parse_binary_valt`, `compile_binary_valt`, `valt_to_text`, `text_to_valt`, `decompile_file` |
| `tools/valt_schema_build.py` | Rebuilds tools/formats/valt_schema_data.json from the retail disc and SLUS_209.10. | `iter_valts`, `main` |
| `tools/vehicle_export.py` | Export retail EOD vehicles (DATA/CAR/*.CAR) to OBJ + MTL + PNG + vehicle.json. | `file_sha`, `sha`, `disc_root`, `car_files`, `find_car` |
| `tools/vehicle_import.py` | Reimport edited vehicle OBJ/textures as native EOD data. | `ImportError_`, `split_obj`, `patch_models`, `compile_replacement`, `resolve_texture_target` |
| `tools/vehicle_materials.py` | Verified retail body material identifiers shared by tooling. | — |
| `tools/vif_mesh.py` | MODL v9 (Monster Games PS2 engine: TDEOD 2004 / NASCAR Dirt to Daytona 2002) | `f32`, `parse_modl`, `parse_tjrm`, `VifState`, `run_vif` |
| `tools/vif_patch.py` | In-place geometry patching of native MODL/VIF data (positions, normals, UVs). | `PatchError`, `u32`, `fbits`, `f32round`, `scan_part` |
| `tools/vramview.py` | Decode a region of a GS VRAM dump (EOD_DUMP_VRAM) to a PNG. | `tables`, `addr32`, `addr16`, `addr8`, `addr4` |
| `tools/vudis.py` | VU micro-instruction disassembler (upper + lower). | `upper`, `lower` |
| `tools/vurecomp.py` | Ahead-of-time compiler for the game's VU micro programs. | `dest_of`, `bcmask`, `imm11`, `imm15`, `upper_ext` |
| `tools/world_collision.py` | Track collision and boundary inspector/editor (track.sol SOBL, track.bsc SCOL). | `default_disc`, `disc_track_name`, `resolve_track`, `track_display_name`, `read_directory` |
| `tools/world_export.py` | Export a retail track world (GRAF display list) to OBJ+MTL+PNG and placements.json, | `sha`, `load_track`, `resolve_texture`, `classify`, `rebuild_billboard` |
| `tools/world_graf.py` | Native GRAF (track.grf, directory version 18) world scene parser. | `GrafError`, `parse_model`, `decode_model`, `parse_graf` |
