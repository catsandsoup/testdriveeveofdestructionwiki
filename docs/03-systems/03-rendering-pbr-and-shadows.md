---
id: "03-rendering-pbr-and-shadows"
title: "Rendering: Next-Gen PBR, HDR & Shadows (`pbr-layer2a`)"
sidebar_position: 3
description: "Complete architecture of the Wreckfest 2\u2013grade graphics remaster branch (`eod-recomp-shadows` `pbr-layer2a`): explicit `RenderPassTag` contracts, CSM + 4-tower night stadium shadows, Layer 7 HDR + AgX + Karis bloom, 4K H"
tags: ["authored-code-verified", "systems"]
---

# Rendering: Next-Gen PBR, HDR & Shadows (`pbr-layer2a`)

> **What this page is:** Complete architecture of the Wreckfest 2–grade graphics remaster branch (`eod-recomp-shadows` `pbr-layer2a`): explicit `RenderPassTag` contracts, CSM + 4-tower night stadium shadows, Layer 7 HDR + AgX + Karis bloom, 4K HDRI IBL, 1M-blade GPU 3D infield grass, volumetric dust/smoke, SSR + clearcoat, TAA, Hardware BC7 (`EODHTX2`) rollout, and the pre-VU1/GS delivery boundary roadmap.
> **Applies to:** `eod-recomp-shadows` (`pbr-layer2a` @ `433a2b2`).
> **Primary source files:** `eod-recomp-shadows/runtime/render/{native_renderer.h,sun_cascades.h,native_shaders.hlsl,plume_scene.cpp}`, `tools/{pbr_pack_fast.cpp,hdri_prefilter.cpp,pbr_audit.py,classify_asset_remaster_manifest.py}`, `docs/wreckfest2_deep_audit_and_plan.md`, `docs/asset_remaster_manifest.csv`.
> **Prerequisites:** [Rendering: PS2 to Plume Classic](02-rendering-ps2-to-plume.md).

## Explicit `RenderPassTag` Pipeline (Zero Heuristic Guessing)

On `pbr-layer2a`, `native::ee_object(uint32_t batch, RenderPassTag pass_tag)` enforces a **compile-time non-defaulted pass tag** (plus `ee_set_submit_pass_override` for caller scopes like `SkyDraw`), replacing legacy pass-detection heuristics:

```cpp
// eod-recomp-shadows/runtime/render/native_renderer.h
enum class RenderPassTag : uint32_t {
    PASS_TRACK    = 0,  // Track terrain, cooked world, static env (src/native_world.cpp)
    PASS_VEHICLE  = 1,  // Player & AI cars, wheels, deformed bodies (src/render_queue.cpp)
    PASS_PROP     = 2,  // Breakable track props, hay bales, barriers (src/render_queue.cpp)
    PASS_WATER    = 3,  // WaterDraw 0x325728 (src/native_world.cpp)
    PASS_SKY      = 4,  // 4K CC0 HDRI sky dome / horizon backdrop (src/native_world.cpp)
    PASS_SHADOW   = 5,  // Legacy PS2 shadow volume (suppressed when Plume GI+PBR runs)
    PASS_PARTICLE = 6,  // Dust, smoke, sparks (src/native_effects_imm.cpp)
    PASS_FLARE    = 7,  // Stadium, sun & vehicle HDR flares (src/native_shadows_flares.cpp)
    PASS_HUD      = 8,  // 2D HUD, cockpit, menus — strict zero-diff SDR bypass
    PASS_COUNT    = 9
};
```

## Implemented Graphics Features (`pbr-layer2a` @ `99e34e8`–`433a2b2`)

| Feature | Exact Spec / Implementation | Measured Target |
| :--- | :--- | :--- |
| **Directional Sun CSM** (`sun_cascades.h`) | `2048×2048` 2-cascade shadow map (`kNearRadius = 24 m`, blend `18–24 m`; `kFarRadius = 156 m`, fade `122–152 m`) | Real-time directional shadows |
| **Night Stadium Floodlight Atlas** | Up to `4` towers (`kMaxNightTowers = 4`, `kNightTowerRadius = 38 m`, `kNightTowerHalfDepth = 115 m`) | All 6 night tracks |
| **Sky-Visibility AO & Decoupled GI** | `512×512` sky-vis heightfield (`kSkyVisRadius = 120 m`, `+75 m / -45 m`) + Welch warm indoor bounce (`0.0` spec) | Eliminates flat PS2 ambient |
| **Layer 7 HDR & Post-Processing** | True HDR render target, 3D depth haze, 5-mip Karis bloom, AgX tonemapping, strict zero-diff `PASS_HUD` composition | 87.7 FPS Retina, 0 reverts |
| **Per-Track 4K CC0 HDRI IBL** (`tools/hdri_prefilter.cpp`) | Pre-filtered irradiance + GGX specular env maps calibrated per track + Option 1 sky domes | 95 FPS Retina calibrated |
| **Surface Detail & Car Shading** | `PASS_TRACK` 8-step POM + dual-octave micro-detail + grazing rut roughness; vehicles get UV-safe delighting, roughness-aware SSR & dual-lobe clearcoat | 87 FPS Retina |
| **GPU-Instanced 3D Infield Grass** (Phase 2) | Up to **1,000,000 instanced blades** with live 12-car flattening, CSM/4-tower shadow reception & backlit translucency | 83 FPS Retina |
| **Volumetric Lit Dust & Smoke** (Phase 3A/3B) | Daytime backlit dust plumes + night floodlight/fire-lit smoke | 87 FPS Retina |
| **Hardware BC7 (`EODHTX2`) & Reprojection TAA** (Phase 4A–4C) | Multi-threaded `bc7enc` (`tools/pbr_pack_fast.cpp`, 4× smaller VRAM/disk) rolled out across all 14 tracks & 37 vehicles (`1,878 / 3,961` entries packed at `99e34e8`) + anti-ghosting TAA | Verified by `phase4c_culling_shadows_textures_test.cpp` |

## Live Telemetry & Debug Visualization (`ShadowLabStats`)

`native::shadow_debug_set(mode)` and `puppet_render` expose 8 real-time visualization buffers (`0=Final PBR+GI`, `1=Cascade/AO Mask`, `2=Indirect GI Only`, `3=Stock PS2 A/B`, `4=Normals`, `5=Roughness`, `6=Metallic`, `7=Specular Only`) while `ShadowLabStats` verifies `revert_frames == 0` and counts `suppressed_ps2_shadows`.

## Audited Roadmap (Pre-VU1/GS Delivery Boundary)

The full adversarial audit in [Wreckfest 2 Deep Audit & Plan](../05-reference/11-pbr-deep-audit.md) specifies the remaining work to finish closing the pre-VU1/GS delivery boundary:
1. Replace remaining heuristics `H1–H16` with authoritative decompiled EE hooks (eliminating flat `PASS_TRACK` reading where PS2 vertex colors/splits interfere).
2. Advance offline cooker schema (`v9 → v10`) for pre-baked PBR material bindings and stadium floodlight anchors across all 14 tracks.
3. Replace remaining PS2 sprite particles with zero-PS2-sprite native Plume FX driven directly from the decompiled EE physics-to-FX bus.
4. Remaster all **3,961 entries** across the 4 pipelines (`CC0_PBR_TILING`: 1,420; `NANO_BANANA_BESPOKE`: 1,363; `EXCLUDED_SPECIAL`: 971; `GEOM_3D_REPLACEMENT`: 207) and enforce quantitative `G1–G10` MCP acceptance gates across all 14 retail maps.

## Next Steps

- **Continue Track 3 →** [Vehicles, Physics & Damage](04-vehicles-physics-and-damage.md)
- **Inspect all 3,961 asset classifications →** [3,961-Asset Material Atlas](../05-reference/09-asset-remaster-atlas.md)
- **Read the full 56 KB adversarial PBR audit →** [Wreckfest 2 Deep Audit](../05-reference/11-pbr-deep-audit.md)
