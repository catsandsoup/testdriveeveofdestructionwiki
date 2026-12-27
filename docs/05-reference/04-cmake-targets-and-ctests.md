---
id: "04-cmake-targets-and-ctests"
title: "CMake Build Targets & `ctest` Verification Suite"
sidebar_position: 4
description: "Complete catalog of every CMake executable, static/object library, build option, and automated `ctest` case across `eod-recomp` and `eod-recomp-shadows`."
tags: ["extracted-from-code", "reference"]
---

# CMake Build Targets & `ctest` Verification Suite

> **What this page is:** Complete catalog of every CMake executable, static/object library, build option, and automated `ctest` case across `eod-recomp` and `eod-recomp-shadows`.
> **Applies to:** `eod-recomp` (`main`) + `eod-recomp-shadows` (`pbr-layer2a`).
> **Related:** [Quick-Start Build](../01-start-here/04-quick-start-build.md)

## Build Configuration Options (`CMakeLists.txt`)

| Variable / Flag | Default / Behavior | Purpose |
| :--- | :--- | :--- |
| `EOD_PLUME=ON` | Enabled on Windows & macOS | Builds Native Plume Classic renderer (`plume_vulkan.cpp` / D3D12 / Metal via MoltenVK) |
| `EOD_RELAY_ENDPOINT` | Default Oracle Always Free Sydney UDP endpoint (`:27016`) | Garage Code rendezvous hostname and UDP port |
| `EOD_GALLERY_ENDPOINT` | Empty (local/offline mode) | Optional HTTPS base URL for `eod_gallery_service` community liveries |
| `EOD_WORKSHOP_URL` | Runtime env override | Overrides Workshop `catalog.json` URL for local mirror/fault testing |

## Libraries (11) & Executables (122)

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

## Registered `ctest` Suite (139 tests)

Run all tests after any build with `ctest --test-dir build -j4 --output-on-failure`.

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
