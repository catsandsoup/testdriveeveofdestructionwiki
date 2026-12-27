---
id: "PS2_VS_PLUME_ARCHITECTURE"
title: "PS2 Hardware Pipeline vs Native Plume Classic (`main`) vs PBR Plume (`pbr-layer2a`)"
tags: ["code-verified-architecture", "engine", "rendering-and-plume"]
---

# PS2 Hardware Pipeline vs Native Plume Classic (`main`) vs PBR Plume (`pbr-layer2a`)

Complete side-by-side architectural reference comparing the original PlayStation 2 `SLUS_209.10` rendering & runtime stack, the shipped **Native Plume Classic** renderer on `eod-recomp` (`main`), and the next-gen **PBR/HDR/Shadows Plume** renderer on `eod-recomp-shadows` (`pbr-layer2a`).

## 1. Three-Tier Architecture Comparison

| Subsystem | Legacy PS2 Recomp Scaffolding (`runtime/gs/`, `runtime/vu/`, `gen/`) | Native Plume Classic (`eod-recomp` `main`) | PBR / Shadows Plume (`eod-recomp-shadows` `pbr-layer2a`) |
| :--- | :--- | :--- | :--- |
| **Game Logic & Math** | Statically lifted MIPS R5900 C (`gen/rec_*.c`, 13,890 functions) | Incrementally replaced by 34+ portable C++20 `src/decomp_*` modules verified bit-exact via `EOD_DIFF=1` | Same C++20 core + expanded EE-to-renderer telemetry hooks (`live_link.cpp`, `mutator_native_bridge.cpp`) |
| **Scene Submission** | EE builds DMA chains → VIF1 UNPACK → VU1 microprograms (`0x2E0`, `0x318`, etc.) → GIF PATH1/2/3 → GS | **`scene_tap` → `native_feed` → `native_renderer` → `plume_scene` → `plume_device`**; `dma_batch_ref` bypasses VIF1/VU1 for native batches & track leaves (`EOD_DMA_BATCH_SKIP`, `EOD_DMA_WORLD_SKIP`) | Compile-time non-defaulted **`RenderPassTag` (`PASS_TRACK`..`PASS_HUD`, 9 explicit passes)** eliminating heuristic pass detection; pre-VU1/GS delivery boundary spec |
| **GPU Backend** | Software GS / Vulkan GS / D3D11 GS packet replay (`runtime/gs/`) | **Plume** (`plume_vulkan.cpp` / D3D12 / Metal via MoltenVK), native resolution up to 5K, zero letterboxing | Plume HDR render graph (True HDR target, AgX tonemapping, 5-mip Karis bloom, Reprojection TAA) |
| **Vertex & Mesh Format** | Quantized PS2 VIF strips, VU1 qword buffers, per-chunk draws | 28-byte `native::scene::Vertex` (`pos[3], uv[2], int8 n[4], uint8 c[4]`), cached decoded batches (`vif_mesh.cpp`), `draw_batcher.h` (`<600` draws/frame budget) | Same 28-byte geometry + GPU-instanced 3D grass (1M blades), volumetric dust/smoke particles, planned 3D prop/foliage replacements |
| **Visibility & Culling** | PS2 cell culling, PVS splits, aggressive LOD drop-offs, distance fog & pop-in | Full-world resident VRAM, far-clip full detail, SIMD NEON/SSE2 frustum culling (`world_visibility.h`), native draw-distance override (`hle_draw_distance.cpp`, `native_lod.cpp`) | Full-world visibility + shadow-caster culling (`phase4c_culling_shadows_textures_test.cpp`) |
| **Lighting & Shadows** | Baked PS2 vertex colors + dark blob/projected shadow volumes (`PASS_SHADOW`) | Classic retail lighting look (`native_shaders.hlsl`) with optional sun cascades (`sun_cascades.h`) and clean shadows/flares (`native_shadows_flares.cpp`) | **Decoupled GI + 2048² 2-Cascade Sun CSM** (`kNearRadius=24m`, `kFarRadius=156m`) + **4-Tower Night Stadium Atlas** (`kNightTowerRadius=38m`) + **512² Sky-Vis AO** + **4K CC0 HDRI IBL** |
| **Materials & Textures** | 4/8-bit CLUT VRAM paging, `TEX0` register uploads | Full-resolution resident RGBA8 textures (`native_texture_upload.cpp`, `native_material_state.cpp`), live Paint Shop liveries (`livery_id`), 4K/8K mod texture support | **Hardware BC7 (`EODHTX2`, 4× smaller)** rolled out across all 14 tracks & 37 vehicles (`99e34e8`), 8-step `PASS_TRACK` POM, roughness-aware SSR, dual-lobe vehicle clearcoat |
| **HUD, Menus & UI** | Retail 2D GS sprites & legacy PS2 menus | **Unified Play Hub** (`runtime/ui/`, Dear ImGui + custom crisp UI), complete legacy menu elimination, widescreen HUD edge anchoring (`hle_hud.cpp`), live FOV scaling without HUD shift | Same Unified UI + **strict zero-diff `PASS_HUD` bypass** (2D HUD/menus never touched by HDR bloom, haze, or TAA) |
| **Audio & Input** | IOP `padman` libpad 4.x + SPU2 ADPCM (`runtime/iop/`) | SDL3 native input (Xbox, DualShock, DualSense, keyboard/mouse), custom soundtrack (MP3/AAC/FLAC/WAV), 48 kHz Opus online voice mixer, NASCAR ESFX audio hooks | Identical audio/input stack |

## 2. How Native Plume Classic Intercepts & Replaces the PS2 Pipeline (`main`)

Documented directly from `runtime/render/native_renderer.h` and `runtime/render/scene_tap.h`:

### Three-Thread Execution Handoff (Transitional Path)
1. **EE Thread (`src/render_queue.cpp`, `src/native_world.cpp`):**
   - `RenderQueueBeginFrame` (`0x34C9C0`) calls `scene_tap::begin_view()` and `native::ee_frame_begin()`, capturing camera rotation (`0x3E57A8`), position (`0x3E57CC`), viewport (`0x4D7C20..2C`), `near_z`/`far_z` (`0x4D7C10`/`14`), `fov_scale` (`0x4D7C1C`), and `aspect` (`0x3DD658`).
   - As draw-queue flush (`0x34AF98`) iterates records, `scene_tap::object()` records each object's `batch`, `matrix_packet`, `material_packet`, `texture_key`, `layer` (0..9), 3×4 model matrix, `colour_a`/`colour_b`, light vector, and `livery_id`.
   - `native::ee_object()` decodes each batch mesh once (cached by guest address and content hash) and tags the reserved DMA packet (`ee_packet_reserved`).
2. **VIF1 / DMAC Bypass (`runtime/hw/hw.cpp` → `native::dma_batch_ref`):**
   - When the DMAC encounters a `REF` tag belonging to a bypassed draw-queue batch or track world leaf, `native::dma_batch_ref(tag, addr, qwc)` starts the native Plume draw directly and returns `true`, **skipping VIF UNPACK parsing and VU1 microprogram execution completely**.
3. **GS / Plume Render Thread (`runtime/render/plume_scene.cpp`, `plume_device.cpp`):**
   - Drops shadowed legacy PATH1 primitives while preserving register state, aligns viewport clears (`SceneClearTarget`: `ColorAndDepth`, `Depth`, `Bootstrap`, `RectColorDepth`, `RectDepth`, `ViewDepth`), and submits batched Plume draw calls directly into the native swapchain/depth targets.
   - `plume_budget.h` caps shadow target scaling (`compute_shadow_target_extent`) to avoid subpixel drift or wasted multi-million-pixel blur passes at 4K–5K.

### World Visibility (`runtime/render/world_visibility.h`)
- Implements SIMD-accelerated (`ARM NEON` on Apple Silicon, `SSE2` on x86-64) frustum culling matching PS2 VU FMAC saturation semantics (`ee_fspecial` / `ee_fclamp` / `fmul_ps2` / `fadd_ps2`) so bit-exact parity is preserved while eliminating legacy PVS/cell pop-in.

## 3. Explicit `RenderPassTag` & PBR Render Graph (`pbr-layer2a`)

On `eod-recomp-shadows`, `native::ee_object(uint32_t batch, RenderPassTag pass_tag)` enforces a **compile-time non-defaulted pass contract** (plus `ee_set_submit_pass_override` for callers like `SkyDraw`):

| `RenderPassTag` | Value | Source Producer | PBR Pipeline Treatment |
| :--- | :---: | :--- | :--- |
| `PASS_TRACK` | `0` | `src/native_world.cpp` | CC0 photogrammetry BC7 PBR, 8-step Parallax Occlusion Mapping (POM), dual-octave micro-detail, grazing rut roughness, CSM + 4-tower shadows |
| `PASS_VEHICLE` | `1` | `src/render_queue.cpp` | UV-safe delighting, roughness-aware SSR, dual-lobe clearcoat, live denting, per-instance Paint Shop liveries |
| `PASS_PROP` | `2` | `src/render_queue.cpp` | Dynamic/breakable props, barriers, hay bales with PBR shading & shadow casting |
| `PASS_WATER` | `3` | `WaterDraw` (`0x325728`, `src/native_world.cpp`) | Animated reflective water surface |
| `PASS_SKY` | `4` | `src/native_world.cpp` | Option 1 4K CC0 HDRI sky dome + horizon alignment |
| `PASS_SHADOW` | `5` | Legacy PS2 shadow volume | **Suppressed** when Plume GI + real-time CSM/4-tower shadows are active (`suppressed_ps2_shadows` telemetry counter) |
| `PASS_PARTICLE` | `6` | `src/native_effects_imm.cpp` | Volumetric lit dust/smoke (daytime backlit + night floodlight/fire illumination); slated for zero-PS2-sprite EE-bus replacement |
| `PASS_FLARE` | `7` | `src/native_shadows_flares.cpp` | HDR stadium, sun, and vehicle light flares feeding 5-mip Karis bloom |
| `PASS_HUD` | `8` | `src/native_effects_imm.cpp` | Strict bit-exact SDR bypass after AgX tonemapping (zero bloom/haze/TAA bleed) |

### Shadow & GI Geometry Parameters (`eod-recomp-shadows/runtime/render/sun_cascades.h`)
- **Directional Sun CSM:** `kResolution = 2048`, Near cascade `24.0 m` (blend `18–24 m`), Far cascade `156.0 m` (fade `122–152 m`).
- **Night Stadium Floodlight Atlas:** Up to `kMaxNightTowers = 4` towers per track, `kNightTowerRadius = 38.0 m`, `kNightTowerHalfDepth = 115.0 m`.
- **Sky-Visibility Ambient Occlusion:** `kSkyVisResolution = 512`, `kSkyVisRadius = 120.0 m` (`+75 m` above / `-45 m` below).
- **Live QA & Telemetry (`ShadowLabStats`):** Tracks `debug_mode` (`0=Final PBR+GI`, `1=Cascade/AO`, `2=Indirect GI`, `3=Stock PS2 A/B`, `4=Normals`, `5=Roughness`, `6=Metallic`, `7=Specular`), `pbr_frames`, `revert_frames` (must stay `0`), per-pass draw counts, and `suppressed_ps2_shadows`.

For the deep adversarial audit of remaining pre-VU1/GS delivery boundary work (`H1–H16` heuristics, zero-PS2-sprite FX bus, and `G1–G10` acceptance gates), see [Wreckfest 2 Deep Audit & Plan](../remaster/WRECKFEST2_DEEP_AUDIT_AND_PLAN.md).
