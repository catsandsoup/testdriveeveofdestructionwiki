---
id: "PBR_PIPELINE_STATUS"
title: "PBR & Shadows Graphics Pipeline Status (`pbr-layer2a`)"
tags: ["implemented-pbr-branch", "pipeline-status", "remaster"]
---

# PBR & Shadows Graphics Pipeline Status (`pbr-layer2a`)

Live implementation status extracted from the `eod-recomp-shadows` repository (`pbr-layer2a` branch), cleanly separated from the `main` Native Plume Classic renderer.

## Implemented Milestones Ahead of `main`

| Commit | Date | Milestone / Change |
| :--- | :--- | :--- |
| `433a2b2` | 2026-12-28 | Docs: Wreckfest 2 deep decompilation audit, pre-VU1/GS delivery boundary spec, and 3,961-entry asset remaster manifest |
| `99e34e8` | 2026-12-27 | Phase 4B + Red-Team Zero-Guessing Fixes: All 14 Tracks + All 37 Vehicles Hardware BC7 Rollout |
| `3a3a4f6` | 2026-12-27 | Phase 4A + 4C + Look-Dev Polish: Hardware BC7 (EODHTX2 4x smaller), Anti-Ghosting Reprojection TAA, and Anoka/Daytime Fixes |
| `e1d7736` | 2026-12-27 | Phase 3A+3B: Volumetric lit dust/smoke (day backlit + night floodlight/fire) & roughness-aware SSR + dual-lobe clearcoat (87 FPS Retina) |
| `43724d3` | 2026-12-27 | Phase 2: Wreckfest 2-grade GPU-instanced 3D infield grass (1M blades, live 12-car flattening, CSM/4-tower shadows & backlit translucency, 83 FPS Retina) |
| `5740550` | 2026-12-27 | Phase 1 Look-Dev Calibration: daytime unbake & EV, Welch warm indoor bounce (0.0 spec), HDR stadium lamps, seamless Anoka skyline & 95 FPS Retina |
| `9a1579b` | 2026-12-27 | Phase 0 + Phase 1: Per-track 4K CC0 HDRI IBL, Option 1 sky domes, real displacement POM & UV-safe car delighting |
| `0741a3d` | 2026-12-27 | Merge layer7-hdr onto pbr-layer2a + PASS_TRACK 8-step POM, dual-octave micro-detail, and grazing rut roughness |
| `0319083` | 2026-12-27 | Layer 2A: CC0 photogrammetry Anoka pilot, rough derby metal clamps, and dbg_pbr_missing |
| `29b2f71` | 2026-12-27 | WIP: Layer 7 True HDR + 3D Depth Haze + 5-Mip Karis Bloom + AgX Tonemap (verified 87.7 FPS, 0 reverts, 0-diff HUD) |
| `c647d2a` | 2026-12-27 | Eliminate pass-detection heuristics, add explicit RenderPassTag pipeline & Layer 2A PBR vertical slice |
| `ca2e483` | 2026-12-26 | Add Puppet-Master MCP DevTools for live Free Roam, landmarks, car staging, and denting |
| `c7871c8` | 2026-12-26 | Decoupled Global Illumination & Real-Time Shadows on Native Plume Classic |

## Key PBR Pipeline Components & Tooling

| File | Role | Status |
| :--- | :--- | :---: |
| `tools/pbr_pack_fast.cpp` | Multi-threaded C++ Hardware BC7 (`EODHTX2`) PBR texture packer using `bc7enc` | Present |
| `tools/pbr_pack.py` | PBR pack orchestration & material mapping helper | Present |
| `tools/hdri_prefilter.cpp` | C++ HDRI prefilter (irradiance + GGX prefiltered specular cubemap/env generator) | Present |
| `tools/build_hdri_pack.py` | Per-track 4K CC0 HDRI IBL pack builder | Present |
| `tools/fetch_pbr.py` | CC0 photogrammetry PBR material fetcher | Present |
| `tools/pbr_audit.py` | Automated PBR coverage, material assignment & regression auditor | Present |
| `tools/classify_asset_remaster_manifest.py` | Deterministic classifier producing the 3,961-row `docs/asset_remaster_manifest.csv` | Present |
| `tools/pbr_vertical_slice_manifest.json` | Vertical-slice PBR material binding manifest | Present |
| `tests/phase4c_culling_shadows_textures_test.cpp` | Automated regression tests for culling, shadow cascades, and BC7 textures | Present |

## Architectural Summary (`pbr-layer2a`)

- **Explicit `RenderPassTag` Pipeline:** Replaces legacy pass-detection heuristics with explicit pass classification across track, vehicle, prop, foliage, particle, sky, and HUD passes.
- **HDR Lighting & Post-Processing (Layer 7):** True HDR render target, 3D depth haze, 5-mip Karis bloom, AgX tonemapping, and zero-diff HUD composition.
- **Per-Track 4K CC0 HDRI IBL & Sky Domes:** Pre-filtered environment lighting calibrated per track (daytime unbaking/EV, indoor bounce for Welch, HDR stadium floodlights for night tracks).
- **Surface Detail & Materials:** 8-step Parallax Occlusion Mapping (POM) on `PASS_TRACK`, dual-octave micro-detail, grazing rut roughness, roughness-aware Screen-Space Reflections (SSR), and dual-lobe clearcoat on vehicles.
- **GPU-Instanced 3D Infield Grass (Phase 2):** Up to 1M instanced blades with live 12-car flattening, CSM + 4-tower shadow reception, and backlit translucency.
- **Volumetric Lit Dust & Smoke (Phase 3A/3B):** Backlit daytime dust plumes and floodlight/fire-lit night smoke.
- **Hardware BC7 (`EODHTX2`) & Reprojection TAA (Phase 4A–4C):** All 14 tracks and 37 vehicles packed into 4× smaller hardware BC7 textures paired with anti-ghosting reprojection TAA.

For the complete adversarial audit of remaining delivery-boundary gaps, `H1–H16` heuristic elimination, offline cooker v8→v9 changes, and `G1–G10` MCP acceptance gates, see [Wreckfest 2–Grade Deep Audit & Plan] (`WRECKFEST2_DEEP_AUDIT_AND_PLAN.md`, source checkout).

## Files Modified Relative to `main`

```text
.gitignore                                      |     4 +
 assets/pbr_pack/manifest.tsv                    |  1876 +
 assets/pbr_sources/nb_concrete_barrier.jpg      |   Bin 0 -> 956976 bytes
 assets/pbr_sources/nb_hay_bale.jpg              |   Bin 0 -> 1466954 bytes
 assets/pbr_sources/nb_rubber_tire.jpg           |   Bin 0 -> 819470 bytes
 assets/pbr_sources/nb_track_dirt.jpg            |   Bin 0 -> 988628 bytes
 assets/pbr_sources/nb_wood_barn.jpg             |   Bin 0 -> 997769 bytes
 config/hle.txt                                  |     1 +
 docs/asset_remaster_manifest.csv                |  3962 +++
 docs/wreckfest2_deep_audit_and_plan.md          |   279 +
 runtime/render/menu_model_spv.inc               |  1641 +-
 runtime/render/native_feed.cpp                  |    89 +-
 runtime/render/native_modern_spv.inc            | 34491 ++++++++----------
 runtime/render/native_renderer.cpp              |  3643 +-
 runtime/render/native_renderer.h                |    66 +-
 runtime/render/native_shaders.hlsl              |    52 +
 runtime/render/native_shaders_spv.inc           |  2986 +-
 runtime/render/native_sun_cascades.hlsl         |  2236 +-
 runtime/render/native_sun_cascades_spv.inc      | 10128 +++++-
 runtime/render/plume_scene.cpp                  |    76 +-
 runtime/render/plume_scene.h                    |     7 +-
 runtime/render/sun_cascades.h                   |   260 +-
 runtime/vu/vif.cpp                              |     1 +
 src/agent_mcp.cpp                               |   219 +-
 src/battle_bots.cpp                             |    32 +
 src/hle_hud.cpp                                 |    11 +
 src/hle_lod.cpp                                 |    15 +
 src/live_link.cpp                               |  1376 +-
 src/live_link.h                                 |     6 +
 src/mutator_native_bridge.cpp                   |   136 +
 src/native_shadows_flares.cpp                   |    42 +-
 src/native_world.cpp                            |     2 +
 src/render_queue.cpp                            |    39 +-
 src/session_start.cpp                           |    33 +
 src/session_start.h                             |     4 +
 tests/live_link_test.cpp                        |    11 +
 tests/phase4c_culling_shadows_textures_test.cpp |   117 +
 tools/build_hdri_pack.py                        |    81 +
 tools/build_native_shaders.py                   |    15 +-
 tools/classify_asset_remaster_manifest.py       |   453 +
 tools/fetch_pbr.py                              |   312 +
 tools/hdri_prefilter.cpp                        |   480 +
 tools/pbr_audit.py                              |  1207 +
 tools/pbr_pack.py                               |   411 +
 tools/pbr_pack_fast.cpp                         |   870 +
 tools/pbr_vertical_slice_manifest.json          | 41127 ++++++++++++++++++++++
 tools/tests/hud_edge_test.cpp                   |     1 +
 tools/third_party/bc7enc.cpp                    |  2580 ++
 tools/third_party/bc7enc.h                      |   123 +
 49 files changed, 88405 insertions(+), 23096 deletions(-)
```
