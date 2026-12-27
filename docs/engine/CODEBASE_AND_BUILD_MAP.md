---
id: "CODEBASE_AND_BUILD_MAP"
title: "Complete Codebase, Runtime & CMake Build Map"
tags: ["architecture-and-core", "engine", "extracted-from-code"]
---

# Complete Codebase, Runtime & CMake Build Map

Exhaustive index of every C++ subsystem in `src/` and `runtime/`, every CMake executable and library target, and the automated `ctest` verification suite across `eod-recomp` (`main`) and `eod-recomp-shadows` (`pbr-layer2a`).

## Summary Counts

| Area | Count |
| :--- | ---: |
| Top-level `src/` module stems | 170 (249 `.cpp`/`.h` files) |
| `src/` sub-packages (`assets`, `cooker`, `core`, `editor`, `platform`) | 5 |
| `runtime/` subsystems | 14 |
| CMake executables | 122 |
| CMake libraries | 11 |
| Registered `ctest` cases | 139 |
| Unit/integration test sources (`tests/*.cpp`) | 56 (`+0` on `pbr-layer2a`) |

## 1. `src/` Sub-Packages

| Package | Files | Contents |
| :--- | ---: | :--- |
| `src/assets/` | 1 | `cooked_format.h` |
| `src/cooker/` | 16 | `CMakeLists.txt`, `archive.cpp`, `cook.cpp`, `cooker.h`, `formats.cpp`, `geometry.cpp`, `nascar_car.cpp`, `nascar_car.h`, `nascar_track.cpp`, `nascar_track.h`, `retail_formats.h`, `retail_writer.cpp`, `retail_writer.h`, `surface_check.cpp`, `surface_check.h`, `textures.cpp` |
| `src/core/` | 12 | `CMakeLists.txt`, `arena.cpp`, `arena.h`, `engine.cpp`, `engine.h`, `hot_path.h`, `jobs.cpp`, `jobs.h`, `spatial.cpp`, `spatial.h`, `track_world.cpp`, `track_world.h` |
| `src/editor/` | 5 | `CMakeLists.txt`, `editor_document.cpp`, `editor_state.h`, `editor_ui.cpp`, `editor_ui.h` |
| `src/platform/` | 3 | `file_io.h`, `file_io_posix.cpp`, `file_io_win32.cpp` |

## 2. `src/` Modules by Subsystem

| Subsystem | Count | Modules |
| :--- | ---: | :--- |
| **Online Multiplayer & Netplay** | 41 | `src/audio_lobby_mix` (.cpp/.h), `src/join_link` (.cpp/.h), `src/netplay_battle` (.h), `src/netplay_car` (.cpp/.h), `src/netplay_chicken` (.h), `src/netplay_content` (.h), `src/netplay_control` (.h), `src/netplay_damage_detail` (.cpp/.h), `src/netplay_design_offer` (.h), `src/netplay_eve` (.cpp/.h), `src/netplay_event_completion` (.h), `src/netplay_hooks` (.h), `src/netplay_impact_fixture` (.h), `src/netplay_impacts` (.cpp/.h), `src/netplay_invariants` (.h), `src/netplay_link` (.cpp/.h), `src/netplay_livery` (.h), `src/netplay_lobby_browser` (.h), `src/netplay_lobby_maps` (.h), `src/netplay_map_transfer` (.h), `src/netplay_mod_stream` (.cpp/.h), `src/netplay_modes_sync` (.cpp/.h), `src/netplay_names` (.cpp/.h), `src/netplay_online` (.cpp/.h), `src/netplay_online_wire` (.h), `src/netplay_peer_activity` (.h), `src/netplay_protocol` (.h), `src/netplay_protocol_v3` (.h), `src/netplay_puppet` (.h), `src/netplay_referee` (.cpp/.h), `src/netplay_relay` (.cpp/.h), `src/netplay_report` (.cpp/.h), `src/netplay_safety` (.cpp/.h), `src/netplay_session` (.cpp/.h), `src/netplay_slot_mask` (.h), `src/netplay_snapshot` (.h), `src/netplay_towed` (.cpp/.h), `src/netplay_trace` (.cpp/.h), `src/netplay_voice` (.cpp/.h), `src/netplay_wire` (.h), `src/ui_online_hub` (.cpp/.h) |
| **Mutator Engine & Party Modes** | 11 | `src/battle_royale` (.h), `src/last_man` (.cpp/.h), `src/match_rules` (.h), `src/mutator_chain` (.cpp/.h), `src/mutator_engine` (.cpp/.h), `src/mutator_hooks` (.h), `src/mutator_native_bridge` (.cpp), `src/mutator_presets` (.h), `src/mutator_schema` (.h), `src/mutator_triggers` (.cpp/.h), `src/mutator_warp` (.cpp/.h) |
| **Dares, Feats & Special Events** | 6 | `src/eve_tracker` (.cpp/.h), `src/extras` (.cpp/.h), `src/race_replay` (.cpp), `src/race_results` (.cpp/.h), `src/race_setup` (.cpp), `src/special_events` (.cpp/.h) |
| **Paint Shop, Garage & Vinyls** | 22 | `src/hle_paintkit` (.cpp), `src/hle_showroom` (.cpp/.h), `src/menu_car` (.cpp/.h), `src/native_garage` (.h), `src/native_garage_appearance` (.h), `src/native_garage_damage` (.h), `src/native_garage_parts` (.h), `src/native_garage_preview` (.h), `src/native_garage_retail_parts` (.h), `src/native_garage_scene` (.h), `src/paint_gallery_client` (.cpp/.h), `src/paint_group_store` (.h), `src/paint_interior` (.h), `src/paint_library` (.cpp/.h), `src/paint_network_raster` (.h), `src/paint_png` (.h), `src/paint_projection` (.h), `src/paint_sheet` (.h), `src/paint_studio` (.cpp/.h), `src/paint_uv_domain` (.h), `src/vinyl_library` (.cpp/.h), `src/vinyl_packs` (.cpp/.h) |
| **Battle AI, Bots & Weapons** | 13 | `src/battle_bots` (.cpp/.h), `src/battle_driver` (.cpp/.h), `src/battle_events` (.cpp/.h), `src/battle_layout` (.h), `src/battle_navigation` (.cpp/.h), `src/bone_pose` (.cpp), `src/car_damage` (.cpp), `src/car_slots` (.cpp), `src/chicken_prop` (.h), `src/chicken_replay` (.cpp), `src/chicken_weapon` (.h), `src/debris_pool` (.cpp), `src/grid_spawn` (.cpp/.h) |
| **Career, Saves & Progression** | 6 | `src/career_saves` (.cpp/.h), `src/career_upgrades` (.cpp/.h), `src/career_warp` (.cpp), `src/hle_career` (.cpp/.h), `src/hle_dev_career` (.cpp), `src/native_save` (.cpp/.h) |
| **Native Plume Renderer & Scene Hooks** | 20 | `src/detail_fov_policy` (.h), `src/draw_distance` (.h), `src/hle_camera` (.cpp), `src/hle_draw_distance` (.cpp), `src/hle_hud` (.cpp), `src/hle_lod` (.cpp), `src/hle_movie` (.cpp), `src/hle_stream` (.cpp), `src/lod_thresholds` (.h), `src/native_effects_imm` (.cpp), `src/native_fog` (.cpp), `src/native_lod` (.cpp), `src/native_material_state` (.cpp), `src/native_shadows_flares` (.cpp), `src/native_texstate` (.cpp), `src/native_texture_upload` (.cpp), `src/native_world` (.cpp), `src/render_queue` (.cpp), `src/render_trace` (.cpp), `src/visual_car_list` (.cpp) |
| **NASCAR & Custom Mod Content** | 11 | `src/added_car_files` (.h), `src/arcade_mod_badges` (.cpp), `src/catalog_cache` (.h), `src/custom_map_collision` (.cpp/.h), `src/custom_map_physics` (.cpp), `src/hle_nascar_audio` (.cpp/.h), `src/hle_nascar_class` (.cpp/.h), `src/hle_nascar_wheels` (.cpp), `src/mod_cars` (.cpp/.h), `src/mod_tracks` (.cpp/.h), `src/nascar_engine_audio` (.h) |
| **Decompiled SLUS_209.10 Subsystems** | 18 | `src/decomp_asymmetric_events` (.cpp/.h), `src/decomp_battle_ai` (.cpp/.h), `src/decomp_battle_roster` (.cpp/.h), `src/decomp_career_garage` (.cpp/.h), `src/decomp_chicken_weapon` (.cpp/.h), `src/decomp_ghost_race` (.cpp), `src/decomp_graphics_env` (.cpp/.h), `src/decomp_hud_audio_cam` (.cpp/.h), `src/decomp_mmo_broadphase_scol` (.cpp/.h), `src/decomp_mmo_entity_physics` (.cpp/.h), `src/decomp_mmo_sim` (.cpp/.h), `src/decomp_online_sim` (.cpp/.h), `src/decomp_physics_collision` (.cpp/.h), `src/decomp_race_lifecycle` (.cpp/.h), `src/decomp_race_trailer_chain` (.cpp/.h), `src/decomp_session_eve` (.cpp/.h), `src/decomp_vehicle_control` (.cpp), `src/decomp_vehicle_interactions` (.cpp/.h) |
| **MMO Scaling, Physics & Simulation Pools** | 8 | `src/game_patches` (.cpp/.h), `src/guest_pool` (.cpp), `src/hle_heapcheck` (.cpp), `src/hle_log` (.cpp), `src/hle_recovery` (.cpp), `src/mmo_entity_pools` (.cpp/.h), `src/session_start` (.cpp/.h), `src/vehicle_dynamics` (.cpp) |
| **MCP QA, Telemetry, Live Link & Crash Reports** | 11 | `src/agent_bad_line` (.cpp), `src/agent_mcp` (.cpp/.h), `src/agent_online_qa` (.cpp/.h), `src/crash_report_server` (.h), `src/crash_report_text` (.cpp), `src/crash_report_upload` (.cpp/.h), `src/live_link` (.cpp/.h), `src/play_stats` (.cpp/.h), `src/play_stats_watch` (.cpp), `src/ui_menu_engine` (.cpp/.h), `src/ui_mode_huds` (.cpp/.h) |
| **Other `src/` Modules** | 3 | `src/movie_bits` (.cpp/.h), `src/watch_camera` (.cpp/.h), `src/workshop_service` (.cpp/.h) |

## 3. `runtime/` Subsystems

| Subsystem | Files | Key Modules |
| :--- | ---: | :--- |
| `runtime/app/` | 14 | `disc_import.cpp`, `disc_import.h`, `game_frontend.h`, `iso9660.cpp`, `iso9660.h`, `macos_app.h`, `macos_app.mm`, `microphone_permission.h`, `microphone_permission.mm`, `online_profile.cpp`, `online_profile.h`, `windows_disc.cpp`, `windows_disc.h`, `windows_settings.h` |
| `runtime/core/` | 41 | `config.cpp`, `config.h`, `cpu.cpp`, `cpu.h`, `crash_context.h`, `crash_handler.cpp`, `crash_handler.h`, `diff_harness.cpp`, `diff_harness.h`, `editor_frame_stream.cpp`, `editor_frame_stream.h`, `editor_input.cpp`, `editor_input.h`, `ee_format.cpp` (+27 more) |
| `runtime/gs/` | 45 | `alpha_order.h`, `alpha_range.h`, `alpha_tiles.h`, `display_history_vk.hlsl`, `display_history_vk.inc`, `gpu_upload_blocks.h`, `gs.cpp`, `gs.h`, `gs_capture_io.h`, `gs_d3d11.cpp`, `gs_draw.cpp`, `gs_env.h`, `gs_hw.h`, `gs_hw_select.cpp` (+31 more) |
| `runtime/hw/` | 7 | `hw.cpp`, `hw.h`, `ipu.cpp`, `ipu.h`, `ipu_vlc.inc`, `offload.cpp`, `offload.h` |
| `runtime/include/` | 7 | `ee.h`, `matrix_producer.h`, `physics_transfer.h`, `sse_compat.h`, `vehicle_dynamics.h`, `visual_car_list.h`, `vu.h` |
| `runtime/iop/` | 23 | `chord_guard.h`, `custom_music.cpp`, `custom_music.h`, `fileio.cpp`, `iop.h`, `mc.cpp`, `menu_music.cpp`, `menu_music.h`, `misc.cpp`, `modules.cpp`, `music_blocks.h`, `music_core.cpp`, `music_core.h`, `music_decode.cpp` (+9 more) |
| `runtime/kernel/` | 4 | `kernel.cpp`, `kernel.h`, `vblank_input.h`, `vblank_pacing.h` |
| `runtime/mods/` | 7 | `mod_library.cpp`, `mod_library.h`, `mod_package.cpp`, `mod_package.h`, `mod_types.h`, `mod_worker.cpp`, `mod_worker.h` |
| `runtime/platform/` | 16 | `audio_gain.h`, `display_rect.h`, `editor_test_startup.h`, `headless_controller.h`, `keyboard_input.h`, `pad_script.h`, `platform.h`, `platform_posix.cpp`, `platform_sdl3.cpp`, `platform_win32.cpp`, `presentation.h`, `screenshot_size.h`, `sdl_input.cpp`, `sdl_input.h` (+2 more) |
| `runtime/remaster/` | 13 | `asset_registry.cpp`, `asset_registry.h`, `ee_texture_decoder.cpp`, `ee_texture_decoder.h`, `graf_loader.cpp`, `graf_loader.h`, `remaster_pbr.hlsl`, `remaster_renderer.cpp`, `remaster_renderer.h`, `remaster_shaders_spv.inc`, `scene_bridge.cpp`, `scene_bridge.h`, `scene_types.h` |
| `runtime/render/` | 37 | `bootstrap_quad.hlsl`, `bootstrap_quad_spv.inc`, `cooked_interior.h`, `custom_world_raster.h`, `draw_batcher.h`, `editor_environment.h`, `hud_trace.cpp`, `hud_trace.h`, `material_table.inc`, `menu_model.cpp`, `menu_model.h`, `menu_model.hlsl`, `menu_model_spv.inc`, `native_feed.cpp` (+23 more) |
| `runtime/ui/` | 128 | `Anoka.jpg`, `Ashland.jpg`, `Baxter.jpg`, `Dennison.jpg`, `Dundas.jpg`, `Eagan.jpg`, `Gilroy.jpg`, `Hampton.jpg`, `Hastings.jpg`, `Home.jpg`, `Kenyon.jpg`, `Mankato.jpg`, `README.md`, `Welch.jpg` (+114 more) |
| `runtime/vfs/` | 4 | `custom_map.cpp`, `custom_map.h`, `layered_vfs.cpp`, `layered_vfs.h` |
| `runtime/vu/` | 10 | `reference_control.cpp`, `reference_interpreter.inc`, `scene_capture.cpp`, `scene_capture.h`, `scene_emit.cpp`, `scene_emit.h`, `unretired.cpp`, `vif.cpp`, `vif.h`, `vu.cpp` |

## 4. CMake Executables & Libraries

| Kind | Target | Defined In |
| :--- | :--- | :--- |
| Library | `eod_plume` | `CMakeLists.txt` |
| Library | `eod_plume_scene` | `CMakeLists.txt` |
| Library | `eod_gen` | `CMakeLists.txt` |
| Library | `eod_tracy_client` | `CMakeLists.txt` |
| Library | `eod_headless_server_core` | `CMakeLists.txt` |
| Library | `eod_gallery_core` | `CMakeLists.txt` |
| Library | `eod_core` | `src/core/CMakeLists.txt` |
| Library | `eod_cooker` | `src/cooker/CMakeLists.txt` |
| Library | `eod_editor` | `src/editor/CMakeLists.txt` |
| Library | `eod_native_kit_core` | `tools/native_kit/CMakeLists.txt` |
| Library | `eod_native_kit` | `tools/native_kit/CMakeLists.txt` |
| Executable | `eod` | `CMakeLists.txt` |
| Executable | `plume_scene_test` | `CMakeLists.txt` |
| Executable | `plume_s5_budget_test` | `CMakeLists.txt` |
| Executable | `plume_pacing_cull_test` | `CMakeLists.txt` |
| Executable | `editor_test_startup_test` | `CMakeLists.txt` |
| Executable | `eod_nascar_wheel_hook_test` | `CMakeLists.txt` |
| Executable | `nascar_class_test` | `CMakeLists.txt` |
| Executable | `nascar_audio_gear_test` | `CMakeLists.txt` |
| Executable | `eod_${overlay_kind}_overlay_test` | `CMakeLists.txt` |
| Executable | `layered_vfs_test` | `CMakeLists.txt` |
| Executable | `mod_library_test` | `CMakeLists.txt` |
| Executable | `eod_gs_capture_io_test` | `CMakeLists.txt` |
| Executable | `eod_alpha_range_test` | `CMakeLists.txt` |
| Executable | `eod_texture_replacements_test` | `CMakeLists.txt` |
| Executable | `eod_hud_edge_test` | `CMakeLists.txt` |
| Executable | `eod_recovery_test` | `CMakeLists.txt` |
| Executable | `eod_live_cheats_test` | `CMakeLists.txt` |
| Executable | `eod_career_unlocks_test` | `CMakeLists.txt` |
| Executable | `eod_showroom_camera_test` | `CMakeLists.txt` |
| Executable | `ui_menu_engine_test` | `CMakeLists.txt` |
| Executable | `ui_menu_crash_experiment_test` | `CMakeLists.txt` |
| Executable | `battle_driver_test` | `CMakeLists.txt` |
| Executable | `battle_navigation_test` | `CMakeLists.txt` |
| Executable | `battle_events_test` | `CMakeLists.txt` |
| Executable | `session_start_test` | `CMakeLists.txt` |
| Executable | `arcade_mod_badges_test` | `CMakeLists.txt` |
| Executable | `frontend_menu_test` | `CMakeLists.txt` |
| Executable | `observability_test` | `CMakeLists.txt` |
| Executable | `phase2_stability_test` | `CMakeLists.txt` |
| Executable | `phase4a_display_vsync_test` | `CMakeLists.txt` |
| Executable | `phase4b_culling_lod_fov_test` | `CMakeLists.txt` |
| Executable | `phase4c_culling_shadows_textures_test` | `CMakeLists.txt` |
| Executable | `phase6_input_mapping_test` | `CMakeLists.txt` |
| Executable | `custom_music_test` | `CMakeLists.txt` |
| Executable | `custom_world_raster_test` | `CMakeLists.txt` |
| Executable | `custom_map_physics_test` | `CMakeLists.txt` |
| Executable | `battle_bots_test` | `CMakeLists.txt` |
| Executable | `eod_lod_runtime_test` | `CMakeLists.txt` |
| Executable | `eod_native_texture_upload_test` | `CMakeLists.txt` |
| Executable | `eod_visual_car_list_test` | `CMakeLists.txt` |
| Executable | `eod_decomp_career_garage_test` | `CMakeLists.txt` |
| Executable | `eod_decomp_hud_audio_cam_test` | `CMakeLists.txt` |
| Executable | `eod_decomp_mmo_entity_physics_test` | `CMakeLists.txt` |
| Executable | `eod_decomp_race_trailer_chain_test` | `CMakeLists.txt` |
| Executable | `eod_mmo_pool_limits_test` | `CMakeLists.txt` |
| Executable | `eod_decomp_asymmetric_events_test` | `CMakeLists.txt` |
| Executable | `multitarget_asymmetric_events_test` | `CMakeLists.txt` |
| Executable | `eod_decomp_vehicle_interactions_test` | `CMakeLists.txt` |
| Executable | `eod_decomp_session_eve_test` | `CMakeLists.txt` |
| Executable | `eod_render_queue_test` | `CMakeLists.txt` |
| Executable | `eod_alpha_tiles_test` | `CMakeLists.txt` |
| Executable | `eod_alpha_order_test` | `CMakeLists.txt` |
| Executable | `eod_physics_transfer_test` | `CMakeLists.txt` |
| Executable | `eod_vehicle_dynamics_test` | `CMakeLists.txt` |
| Executable | `eod_native_camera_test` | `CMakeLists.txt` |
| Executable | `r0_2a_resident_texture_test` | `CMakeLists.txt` |
| Executable | `r0_2b_draw_batching_test` | `CMakeLists.txt` |
| Executable | `eod_present_timing_test` | `CMakeLists.txt` |
| Executable | `eod_gs_pixel_math_test` | `CMakeLists.txt` |
| Executable | `eod_gs_sprite_edges_test` | `CMakeLists.txt` |
| Executable | `eod_gs_page_coverage_test` | `CMakeLists.txt` |
| Executable | `eod_gpu_upload_blocks_test` | `CMakeLists.txt` |
| Executable | `eod_static_immediate_test` | `CMakeLists.txt` |
| Executable | `eod_gs_transfer_chunk_test` | `CMakeLists.txt` |
| Executable | `eod_gs_cpu_write_fixture` | `CMakeLists.txt` |
| Executable | `eod_gs_pixel_fixture` | `CMakeLists.txt` |
| Executable | `eodsetup` | `CMakeLists.txt` |
| Executable | `eod_input_test` | `CMakeLists.txt` |
| Executable | `eod_pad_rpc_test` | `CMakeLists.txt` |
| Executable | `eod_mc_test` | `CMakeLists.txt` |
| Executable | `eod_keyboard_test` | `CMakeLists.txt` |
| Executable | `eod_pad_script_test` | `CMakeLists.txt` |
| Executable | `eod_mac_mod_profile_test` | `CMakeLists.txt` |
| Executable | `host_file_test` | `CMakeLists.txt` |
| Executable | `windows_player_library_test` | `CMakeLists.txt` |
| Executable | `iso9660_test` | `CMakeLists.txt` |
| Executable | `disc_import_cli` | `CMakeLists.txt` |
| Executable | `macos_startup_test` | `CMakeLists.txt` |
| Executable | `audio_volume_test` | `CMakeLists.txt` |
| Executable | `world_visibility_test` | `CMakeLists.txt` |
| Executable | `native_weapon_test` | `CMakeLists.txt` |
| Executable | `movie_bits_test` | `CMakeLists.txt` |
| Executable | `display_composition_test` | `CMakeLists.txt` |
| Executable | `eod_worker_shutdown_test` | `CMakeLists.txt` |
| Executable | `netplay_map_transfer_test` | `CMakeLists.txt` |
| Executable | `netplay_content_test` | `CMakeLists.txt` |
| Executable | `live_link_test` | `CMakeLists.txt` |
| Executable | `netplay_mod_stream_test` | `CMakeLists.txt` |
| Executable | `netplay_livery_test` | `CMakeLists.txt` |
| Executable | `netplay_design_offer_test` | `CMakeLists.txt` |
| Executable | `garage_relay_test` | `CMakeLists.txt` |
| Executable | `garage_relay` | `CMakeLists.txt` |
| Executable | `netplay_rules_test` | `CMakeLists.txt` |
| Executable | `netplay_event_completion_test` | `CMakeLists.txt` |
| Executable | `netplay_control_test` | `CMakeLists.txt` |
| Executable | `music_volume_test` | `CMakeLists.txt` |
| Executable | `netplay_voice_test` | `CMakeLists.txt` |
| Executable | `netplay_state_test` | `CMakeLists.txt` |
| Executable | `mutator_engine_test` | `CMakeLists.txt` |
| Executable | `netplay_protocol_test` | `CMakeLists.txt` |
| Executable | `netplay_protocol_v3_test` | `CMakeLists.txt` |
| Executable | `netplay_latency_loopback_test` | `CMakeLists.txt` |
| Executable | `netplay_modes_sync_test` | `CMakeLists.txt` |
| Executable | `netplay_fuzz_safety_test` | `CMakeLists.txt` |
| Executable | `ui_hub_zero_cli_test` | `CMakeLists.txt` |
| Executable | `ui_mode_huds_test` | `CMakeLists.txt` |
| Executable | `netplay_online_test` | `CMakeLists.txt` |
| Executable | `netplay_server_core_test` | `CMakeLists.txt` |
| Executable | `remaster_engine_test` | `CMakeLists.txt` |
| Executable | `netplay_online_probe` | `CMakeLists.txt` |
| Executable | `paint_studio_test` | `CMakeLists.txt` |
| Executable | `paint_library_test` | `CMakeLists.txt` |
| Executable | `paint_shop_input_test` | `CMakeLists.txt` |
| Executable | `visual_inspector_test` | `CMakeLists.txt` |
| Executable | `native_save_test` | `CMakeLists.txt` |
| Executable | `eod_gallery_service` | `CMakeLists.txt` |
| Executable | `paint_gallery_service_test` | `CMakeLists.txt` |
| Executable | `eod_kit_cli` | `tools/native_kit/CMakeLists.txt` |
| Executable | `native_kit_test` | `tools/native_kit/CMakeLists.txt` |
| Executable | `eod_editor` | `tools/editor/CMakeLists.txt` |
| Executable | `eod_mod_validator` | `tools/editor/CMakeLists.txt` |
| Executable | `eod_editor_tests` | `tools/editor/CMakeLists.txt` |

## 5. Registered `ctest` Verification Suite (139 tests)

| Test Name | Command |
| :--- | :--- |
| `PlumeScene` | `plume_scene_test` |
| `PlumePaintMaterials` | `plume_scene_test --paint-only` |
| `PlumeS5Budget` | `plume_s5_budget_test` |
| `PlumePacingCull` | `plume_pacing_cull_test` |
| `EditorTestStartup` | `editor_test_startup_test` |
| `SymbolsDB` | `${Python3_EXECUTABLE} ${CMAKE_SOURCE_DIR}/tools/tests/test_symbols.py` |
| `NascarWheelHook` | `eod_nascar_wheel_hook_test` |
| `NascarClass4` | `nascar_class_test` |
| `NascarAudioGear` | `nascar_audio_gear_test` |
| `ModOverlay-${overlay_kind}` | `eod_${overlay_kind}_overlay_test` |
| `LayeredVfs` | `layered_vfs_test` |
| `ModLibrary` | `mod_library_test` |
| `GSCaptureIO` | `eod_gs_capture_io_test` |
| `AlphaPassRange` | `eod_alpha_range_test` |
| `HostTextureReplacements` | `eod_texture_replacements_test` |
| `HUDEdges` | `eod_hud_edge_test` |
| `HUDEdgesDisabled` | `eod_hud_edge_test disabled` |
| `HUDEdgesTrace` | `eod_hud_edge_test` |
| `ManualRecovery` | `eod_recovery_test` |
| `LiveCheats` | `eod_live_cheats_test` |
| `CareerUnlocks` | `eod_career_unlocks_test` |
| `ShowroomCamera` | `eod_showroom_camera_test` |
| `UIMenuEngine` | `ui_menu_engine_test` |
| `UIMenuCrashExperiment` | `ui_menu_crash_experiment_test` |
| `battle_course_navigation` | `battle_navigation_test` |
| `battle_event_resources` | `battle_events_test` |
| `session_start_parser` | `session_start_test` |
| `ArcadeModBadges` | `arcade_mod_badges_test "${CMAKE_CURRENT_BINARY_DIR}/test-arcade-mod-badges"` |
| `frontend_menu` | `frontend_menu_test` |
| `observability` | `observability_test` |
| `phase2_stability` | `phase2_stability_test` |
| `phase4a_display_vsync` | `phase4a_display_vsync_test` |
| `phase4b_culling_lod_fov` | `phase4b_culling_lod_fov_test` |
| `phase4c_culling_shadows_textures` | `phase4c_culling_shadows_textures_test` |
| `phase6_input_mapping` | `phase6_input_mapping_test` |
| `CustomMusic` | `custom_music_test` |
| `CustomWorldRaster` | `custom_world_raster_test` |
| `CustomMapPhysics` | `custom_map_physics_test` |
| `battle_bot_construction` | `battle_bots_test` |
| `battle_driver_controls` | `battle_driver_test` |
| `CreatorLiveNavigation` | `battle_driver_test --navigation-route` |
| `LODRuntime-${lod_mode}` | `eod_lod_runtime_test ${lod_mode}` |
| `LODRuntime-maximum-distance` | `eod_lod_runtime_test maximum 8` |
| `NativeTextureUploadProducer` | `eod_native_texture_upload_test` |
| `VisualCarListNative` | `eod_visual_car_list_test` |
| `VisualCarListOriginal` | `eod_visual_car_list_test original` |
| `VisualCarListDiff` | `eod_visual_car_list_test diff` |
| `DecompCareerGarage` | `eod_decomp_career_garage_test` |
| `DecompHudAudioCam` | `eod_decomp_hud_audio_cam_test` |
| `DecompMmoEntityPhysics` | `eod_decomp_mmo_entity_physics_test` |
| `DecompRaceTrailerChain` | `eod_decomp_race_trailer_chain_test` |
| `MmoPoolLimits-diff` | `eod_mmo_pool_limits_test diff` |
| `MmoPoolLimits-stress` | `eod_mmo_pool_limits_test stress` |
| `DecompAsymmetricEvents` | `eod_decomp_asymmetric_events_test` |
| `MultiTargetAsymmetricEvents` | `multitarget_asymmetric_events_test` |
| `DecompVehicleInteractions` | `eod_decomp_vehicle_interactions_test` |
| `DecompSessionEve` | `eod_decomp_session_eve_test` |
| `DecompSessionEve-hooks` | `eod_decomp_session_eve_test hooks` |
| `RenderQueue-${queue_mode}` | `eod_render_queue_test ${queue_mode}` |
| `AlphaPassTiles` | `eod_alpha_tiles_test` |
| `AlphaPassOrder` | `eod_alpha_order_test` |
| `RibbonStripInterpreterParity` | `eod --test-ribbon-strip ${CMAKE_SOURCE_DIR}/SLUS_209.10` |
| `PhysicsRecordTransfers` | `eod_physics_transfer_test` |
| `VehicleDynamicsKernel` | `eod_vehicle_dynamics_test` |
| `NativeCamera-${camera_aspect}` | `eod_native_camera_test "${camera_aspect}"` |
| `R02aResidentTexture` | `r0_2a_resident_texture_test` |
| `R02bDrawBatching` | `r0_2b_draw_batching_test` |
| `VulkanPresentTiming` | `eod_present_timing_test` |
| `GSPixelArithmetic` | `eod_gs_pixel_math_test` |
| `GSSpriteEdges` | `eod_gs_sprite_edges_test` |
| `GSPageCoverage` | `eod_gs_page_coverage_test` |
| `GPUUploadBlocks` | `eod_gpu_upload_blocks_test` |
| `NativeStaticImmediate` | `eod_static_immediate_test` |
| `GSTransferChunks` | `eod_gs_transfer_chunk_test` |
| `R7ReleaseGate` | `${Python3_EXECUTABLE}` |
| `VulkanGSCPUWrites` | `${Python3_EXECUTABLE}` |
| `VulkanGSCPUWrites6x` | `${Python3_EXECUTABLE}` |
| `VulkanGSUploads${upload_scale}x` | `${Python3_EXECUTABLE}` |
| `GSCaptureReplay` | `${Python3_EXECUTABLE}` |
| `VulkanGSPixels` | `${Python3_EXECUTABLE}` |
| `VulkanGSAlphaRange${alpha_scale}x` | `${Python3_EXECUTABLE}` |
| `VulkanGSStateCache${alpha_scale}x` | `${Python3_EXECUTABLE}` |
| `VulkanGSTextureHash${alpha_scale}x` | `${Python3_EXECUTABLE}` |
| `keyboard` | `eod_keyboard_test` |
| `pad_script` | `eod_pad_script_test` |
| `mc_persistence` | `eod_mc_test` |
| `pad_rpc` | `eod_pad_rpc_test` |
| `input` | `eod_input_test` |
| `mac_mod_profiles` | `eod_mac_mod_profile_test "${CMAKE_CURRENT_BINARY_DIR}/test-mac-mod-profiles"` |
| `mac_public_mod_profile` | `${Python3_EXECUTABLE}` |
| `windows_player_library` | `windows_player_library_test` |
| `host_file` | `host_file_test` |
| `iso9660` | `iso9660_test` |
| `macos_startup_headless` | `macos_startup_test` |
| `macos_self_contained` | `sh -c` |
| `audio_volume_offline` | `audio_volume_test` |
| `world_visibility_boundaries` | `world_visibility_test` |
| `r7_audit_parser` | `${Python3_EXECUTABLE} "${CMAKE_SOURCE_DIR}/tests/r7_audit_test.py"` |
| `native_chicken_weapon` | `native_weapon_test` |
| `movie_bits_differential` | `movie_bits_test` |
| `display_composition_cpu` | `display_composition_test` |
| `WorkerShutdown` | `eod_worker_shutdown_test` |
| `NetplayMapTransfer` | `${Python3_EXECUTABLE}` |
| `netplay_content` | `netplay_content_test` |
| `LiveLink` | `live_link_test` |
| `netplay_mod_stream` | `netplay_mod_stream_test` |
| `netplay_livery` | `netplay_livery_test` |
| `netplay_design_offer` | `netplay_design_offer_test` |
| `netplay_garage_relay` | `garage_relay_test` |
| `netplay_rules` | `netplay_rules_test` |
| `netplay_event_completion` | `netplay_event_completion_test` |
| `netplay_control_codec` | `netplay_control_test` |
| `netplay_trace_compare` | `${Python3_EXECUTABLE} ${CMAKE_SOURCE_DIR}/tests/netplay_compare_test.py` |
| `music_volume` | `music_volume_test` |
| `netplay_voice_codec` | `netplay_voice_test` |
| `netplay_state_sync` | `netplay_state_test` |
| `MutatorEngine` | `mutator_engine_test` |
| `netplay_protocol_codec` | `netplay_protocol_test` |
| `netplay_protocol_v3` | `netplay_protocol_v3_test` |
| `netplay_latency_loopback` | `netplay_latency_loopback_test` |
| `netplay_modes_sync` | `netplay_modes_sync_test` |
| `netplay_fuzz_safety` | `netplay_fuzz_safety_test` |
| `ui_hub_zero_cli` | `ui_hub_zero_cli_test` |
| `ui_mode_huds` | `ui_mode_huds_test` |
| `netplay_invariants_test` | `${Python3_EXECUTABLE} ${CMAKE_SOURCE_DIR}/tools/tests/netplay_invariants_test.py` |
| `netplay_online_codec` | `netplay_online_test` |
| `netplay_server_core` | `netplay_server_core_test` |
| `RemasterEngine` | `remaster_engine_test` |
| `PaintStudio` | `paint_studio_test` |
| `PaintLibrary` | `paint_library_test` |
| `PaintShopInput` | `paint_shop_input_test` |
| `VisualInspector` | `visual_inspector_test` |
| `NativeSave` | `native_save_test` |
| `PaintGalleryService` | `paint_gallery_service_test` |
| `NativeKit` | `native_kit_test` |
| `EditorSubsystems` | `eod_editor_tests` |
| `ModValidatorSelfTest` | `eod_mod_validator --self-test` |
| `CreationKit_${suite}` | `"${Python3_EXECUTABLE}" "${EOD_REPOSITORY}/tools/tests/test_${suite}.py"` |
| `CreationKit_Swift` | `"${SWIFT_EXECUTABLE}" test` |
