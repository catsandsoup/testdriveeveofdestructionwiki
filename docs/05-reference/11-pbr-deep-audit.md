---
id: "11-pbr-deep-audit"
title: "Wreckfest 2\u2013Grade Plume C++ Remaster: Deep Adversarial Audit, Pre-VU1/GS Delivery Boundary Spec & Execution Blueprint"
sidebar_position: 11
description: "Six parallel, code-backed adversarial audits of `pbr-layer2a` (`99e34e8` + working tree) against all 14 retail `.TRK` archives, 37 `.CAR` archives, `RACE.RES` / `PART.RES` / `HOBBY"
tags: ["code-audit-and-roadmap", "reference"]
---

# Wreckfest 2–Grade Plume C++ Remaster: Deep Adversarial Audit, Pre-VU1/GS Delivery Boundary Spec & Execution Blueprint

- **Repository:** `[local path omitted]` (main repo `[local path omitted]` strictly untouched)
- **Branch / Audited Baseline:** `pbr-layer2a` @ `99e34e8` (+ audited uncommitted working-tree diff)
- **Companion Asset Manifest:** [`docs/asset_remaster_manifest.csv`](09-asset-remaster-atlas.md) — **3,961 / 3,961 (100.0%)** `runtime/render/material_table.inc` entries deterministically classified via [`tools/classify_asset_remaster_manifest.py`] (`../tools/classify_asset_remaster_manifest.py`, source checkout)
- **Rendering Target:** 2026 Wreckfest 2–level **100% raster/compute** rendering in Plume C++ (Vulkan / Metal / D3D12) at **>= 60 FPS native Retina** — deferred multi-scattering GGX PBR + dual-lobe clearcoat, 4K prefiltered HDRI IBL + SSGI/probes, roughness-aware SSR, CSM + PCSS soft penumbras + screen-space contact shadows + analytical under-car AO, planar water reflections + caustics/foam, thin-foliage SSS/transmission, Fresnel rim lighting, volumetric floodlight cones, native GPU compute FX (zero PS2 sprites), and AgX + Reprojection TAA. **Zero hardware RT shadows, zero UE5 VSM, zero PS2 rendering quality compromises, zero renderer guessing.**

---

## Executive Summary: Why Closing the Pre-VU1/GS Delivery Boundary Comes First

Six parallel, code-backed adversarial audits of `pbr-layer2a` (`99e34e8` + working tree) against all 14 retail `.TRK` archives, 37 `.CAR` archives, `RACE.RES` / `PART.RES` / `HOBBYSET.RES` / `CT.RES`, `SLUS_209.10`, `src/cooker/`, and `runtime/render/` revealed one unifying truth:

> **Almost every visual defect observed in live captures — Anoka's missing skyline, dropped radar blips, unlit stadium walls, un-aimed floodlights, pink mud fringes, flat `PASS_TRACK` dirt, missing track `.tm0` textures, bright sky leaking into car cabins, and unlit cockpits/sirens — is a delivery-mechanism or offline-cooking gap, NOT a missing shader feature.**

### Top 10 Critical Findings Uncovered by Code Inspection

1. **0 / 779 (0.0%) High-Res Track `.tm0` Textures Packed in `99e34e8`:** `tools/world_export.py:84` checks `(name, stem + ".tm0")` in that order, always matching low-res `.tex` and never auditing or BC7-packing `.tm0` track textures. At `Detail = Maximum`, all 779 high-res track `.tm0` keys miss `assets/pbr_pack/manifest.tsv`.
2. **Dropped Radar Blips Root Cause (`src/native_effects_imm.cpp:935`):** Demo Derby radar & blips (`f_0013EEF0` / `f_0013EDA0` → queue `0x00438070` → flush `f_0011C2F8` at `RA = 0x0011C444`) and race minimap (`RA = 0x00297458`, `0x00381FE8`) are missing from the 2-entry `saved_ra` HUD allowlist (`0x11E834 || 0x29E488`). They are misclassified as `PASS_PARTICLE` and shunted into `g_r.deferred_fx` *after* `ViewportRenderFinish` has already drained it!
3. **Anoka Missing Skyline Root Cause (`native_renderer.cpp:9576` + `native_sun_cascades.hlsl:1162`):** `skylin2.tex` and `skylblur.tex` remain in `ct.tex_additive` (`zwrite = 0`), leaving `comp_scene_depth == 0.0`. `ps_sun_composite` hits `if (depth_c <= 1e-5) return eval_procedural_night_sky();` *before* reaching `gb_n.w < -3.5` (`:1407`), overwriting the skyline with stars. Meanwhile `src/cooker/cook.cpp:1289` skips GRAF `Sky (4)` completely.
4. **Pink Mud Fringes Root Cause (`cook.cpp:320,397`, `textures.cpp:289`, `pbr_pack.py:288`, `pbr_pack_fast.cpp:314,790`):** PS2 CLUTs store magenta `(255,0,255)` in `alpha == 0` pixels. Zero opaque-neighbor RGB dilation + straight-RGBA bicubic resize + unweighted box mips + BC7 4×4 block endpoint fitting across `a == 0` bleeds pink halos onto every cutout/blend edge.
5. **Silent Night-Tower Data Loss & Linear Drone Contamination:** EE `0x3052F0` caps `FlareSource` at 24, silently dropping **8 of 32 towers on `BAXTER`** and **5 of 29 on `GILROY`**. Meanwhile `src/cooker/geometry.cpp:580` drops ALL `FlareSource` leaves (`mod_rel == 0`), and the working-tree `fade.tex` scanner picks up **10 `Linear Drone` (subtype 23) cones on `ANOKA`** at bind origin `(1.0, 21.9, 20.2)`!
6. **Zero Per-Vertex Tangents on `PASS_TRACK` + Global Dirt Micro-Detail Bleed:** Cooked `Vertex` (`cooked_format.h:101`, 28 B) has no tangent vector; `ps_gbuf_pbr` uses `ddx`/`ddy` cotangents which collapse on >32:1 smeared PS2 UVs (`surface_check.cpp:277`). `cook.cpp:481` flips downward normals (`f[1] < -1e-4f`), forcing a full CPU normal recompute on every track load (`native_renderer.cpp:9388`), while one global rocky-dirt `world_micro_detail.htx` is applied onto concrete, wood, asphalt, grass, and hay!
7. **Post-Resolve Cockpits & Roof Sirens (`src/native_shadows_flares.cpp:620-631`):** Both first-person cockpit (`Low0.mod`, `0x219C48`) and flashing emergency roof sirens (`siren.mod` / `siren_flare.tex`, `0x219608`) execute *strictly after* `emit_viewport_finish_marker()` — getting zero G-buffer, zero CSM shadows, zero PBR/IBL, zero HDR bloom, and zero AgX/TAA.
8. **Bright Sky IBL Leaks Inside All Vehicle Cabins (`Low1.mod`):** `sky_vis_depth` only rasterizes static `cooked_world` and ignores roofs closer than `0.65m`, so every exterior car/bus cabin (`all_intr`, `BIntr`, `interior`, `steer1`, `Drvr_hlm`) receives `sky_vis == 1.0` + `veh_fill_lift = 1.42` sky IBL!
9. **World-Origin `(0,0,0)` Bug in Volumetric Dust (`native_renderer.cpp:5244-5245`):** `ee_particle_begin` submits world-space quads with identity `it.p.model` (`M[12..14] == 0`), so commit `e1d7736`'s volumetric dust lighting (Henyey-Greenstein sun scatter, 4-tower attenuation, 8 dynamic fire lights) evaluates at `(0,0,0)` instead of particle world position!
10. **Severe Material-Table & Cooker Misclassifications:**
    - `Driver*.tex` (`BUS.CAR`, `HOMEBASE.TRK`) tagged `water` / `MAT_WATER` because `"river"` is a substring of `"driver"`!
    - `KENYON.TRK` 52m water tower (`h2o-mn1/pil/top/2.tex`) tagged `MAT_WATER`!
    - `SPRING_1.TRK` haybales (`haybail1/2.tex`, 692 parts) tagged `grass_ground` — **growing 3D green grass blades on top of haybales**!
    - `76` `foliage_cutout` trees/bushes BC7-packed with Poly Haven wood planks; `Drvr_hlm.tex` (racing helmet) mapped to `0.88` matte concrete; `ANOKA#river.tex` & `AFTON#sween.tex` mapped to `sign_decal`/`concrete`; `T1684 clear.tex` (16×16 empty placeholder) packed as `concrete`; `RACE.RES#w_hay-ti.tex` (hay wagon tire) packed as `hay`.

---

## 0. Current Baseline Audit (`pbr-layer2a` @ `99e34e8` + Working Tree)

`pbr-layer2a` already has strong raster/compute foundations at `99e34e8`:
- **Committed (`0319083..99e34e8`):** Zero-heuristic `RenderPassTag` core (`PASS_TRACK`, `PASS_VEHICLE`, `PASS_PROP`, `PASS_PARTICLE`, `PASS_FLARE`, `PASS_WATER`, `PASS_SKY`, `PASS_SHADOW`, `PASS_HUD`), 2-cascade 2048² CSM + PCSS + 6-step contact shadows, 2×2 1024² 4-tower night shadow atlas, 512² `sky_vis_depth`, half-res Bent-Normal GTAO + SSGI, Filament GGX PBR + dual-lobe clearcoat, 10× 4K FP16 HDRI IBL packs (`assets/hdri_pack/*.hibl`), 1,875 hardware BC7 `EODHTX2` packs (`assets/pbr_pack/`), GPU-instanced 3D infield grass (1M+ blades with live 12-car flattening), roughness-aware SSR, True `R16G16B16A16_FLOAT` HDR + 3D depth aerial perspective + 5-mip Karis HDR bloom (`threshold - knee = 1.00`) + Troy Sobotka AgX + Reprojection TAA + RCAS.
- **Uncommitted working-tree diff (NOT modified/committed by this research pass):**
  - `runtime/render/native_renderer.cpp` (`+197/-23`) & `native_sun_cascades.hlsl` (`+185/-62`): prototypes `StadiumSpotData[16]` (8 active), `CarBoxAO[12]` (read from `0x00447458`), `w_tag == -4.0` night skyline emissive, stronger POM (`0.052`) / normal grain, and 4-step night volumetric cones in `ps_hdr_haze`.
  - `src/hle_hud.cpp` (`+3/-4`): flips `f_0013EEF0` Demo Derby radar back to enabled by default.
  - `tools/pbr_pack_fast.cpp` (`+20/-0`): neutralizes pinkish-mauve retail rubber tires (`tread3.tex`) to carbon-black.
  - `tools/pbr_all_tracks_manifest.json` (untracked 4.7 MB): 2,509-entry all-track audit.

---

## 1. Root-Cause Audit of the 5 Known Delivery-Mechanism Bugs

| Bug | Exact Root Cause (Files, Lines, EE Addresses) | Exact Authoritative Fix |
|---|---|---|
| **1. Anoka's Missing Skyline** | `skylin2.tex` & `skylblur.tex` (`ANOKA.TRK`, `subtype 0`) remain in `ct.tex_additive[i] = 1` (`native_renderer.cpp:9576`) → drawn with `pipe_add` (`zwrite=0`, `:9977`) → `comp_scene_depth == 0.0` → `ps_sun_composite` (`hlsl:1162`) returns `eval_procedural_night_sky()` **before** reaching `gb_n.w < -3.5` (`:1407`). Also `cook.cpp:1289` skips GRAF `Sky (4)` (`0x223858`) and `emit_pass_item` (`:8033`) drops opaque `PASS_SKY` cards tagged `"sky"`. | Remove `skylin2.tex`/`skylblur.tex` from `ct.tex_additive`, key alpha + emissive window mask offline into `MAT_NIGHT_SKYLINE` (`v9`), cook GRAF `Sky (4)` into `Section::SkyDome` separating sky dome tiles from horizon landmark cards. |
| **2. Dropped Radar Blips** | Demo Derby radar (`f_0013EEF0`) & blips (`f_0013EDA0`) queue 20 B rects at EE `0x00438070` (count `0x003C41B8`), flushed by `f_0011C2F8` via `f_0034DB70 → 0x35CAA0` at **`RA = 0x0011C444`**; race minimap uses **`RA = 0x00297458`** & **`0x00381FE8`**. `src/native_effects_imm.cpp:935` only whitelists `0x11E834 \|\| 0x29E488` → blips get tagged `PASS_PARTICLE` and shunted to `deferred_fx` *after* `ViewportRenderFinish` drained it! | Replace `saved_ra` allowlist with authoritative EE 2D-pass flags (`*(0x004CD364) != 0 \|\| *(0x004CD468) >= 2`, set by `Begin2DTexture 0x34D9A8` / `Begin2DOverlay 0x34F830`, excluding `ee_in_flare()`/`ee_in_water()`), then submit `f_0011C2F8`/`f_0013EEF0`/`f_002972C0` directly as typed `HudQuad`s. |
| **3. Unlit Stadium Walls** | `select_night_towers` (`sun_cascades.h:111-165`) aims 4 towers at `camera + fwd*12m` (`kNightTowerRadius=38m`); `hlsl:1600-1620` uses camera-parallel `L_tw = -tw.axis_z` + `wall_soft = lerp(0.72, 1.0, abs(N.y))` (28% vertical wall penalty); blended sponsor banners skip G-buffer and hit `non_gbuf_hdr_passthrough` (`0.28x`). Working-tree `spot_scale = lerp(0.14, 1.28, is_vert_wall)` band-aids this by starving the track floor. | Cook real aimed `Section::LightEmitters` (Section 4.2) with per-light frustum aim, inner/outer cone, and inverse-square attenuation across all 16 UBO slots; remove `wall_soft` and `spot_scale` hacks; include cutout/decal sponsor walls in G-buffer. |
| **4. Un-Aimed Floodlights** | `src/cooker/geometry.cpp:580` (`if (mod_rel != 0u)`) drops every GRAF `FlareSource (26)`. EE `0x3052F0` caps `0x3DBB48` at 24 (dropping 8 Baxter & 5 Gilroy towers). `FlareSource` has only `(pos, size, intensity)` — real aim lives in `Cross Fader (25)` `fade.tex` cone frustums + bulb-rack normals. Runtime ignores `ee_point_lights()`, raw-`memcpy`s `0x3DBB48` at 3 sites (`:3940,4051,4931`), includes 10 Anoka `Linear Drone (23)` cones, and falls back to world origin `(0,0,0)` (`:4944`). | Cook all GRAF `FlareSource (26)` records + strictly `Simple Model (0) / Cross Fader (25)` `fade.tex` cones + bulb-rack normals into `Section::LightEmitters` (fallback: SCOL centroid, never `(0,0,0)`). Use true perspective spotlight shadow frustums for the 4 nearest towers; delete all 3 raw `g_ram` peeks. |
| **5. Pink Mud Fringes** | PS2 4/8-bit CLUTs store magenta `(255,0,255)` in `alpha == 0` pixels. `cook_texture` (`cook.cpp:397`), `build_mips` (`cook.cpp:320`), `downsample_rgba_box` (`textures.cpp:289`), `pbr_pack.py:288` (straight-RGBA bicubic resize), and `pbr_pack_fast.cpp:314,790` (unmasked mean color match + unweighted box mips + BC7 4×4 block fit) never dilate opaque RGB into `a == 0`. Also `textures.cpp:105` tags `HASTINGS#mud2.tex` (`alpha_min=242`) as `Blend`. | Add mandatory opaque-neighbor RGB dilation into `a == 0` before any resize/mip/BC7 encode + alpha-weighted mip downsampling + alpha-masked mean color matching across `cook.cpp`, `textures.cpp`, `pbr_pack.py`, `pbr_pack_fast.cpp`. Fix `classify_and_avg()` to mark `alpha_min >= 240` as `Opaque`. |

---

## 2. "Real Hook vs. Guessing" & Pre-VU1/GS Boundary Specification

### 2.1 Genuine Decompiled EE Hooks vs. Remaining Heuristics (`H1–H16`)

**Authoritative Decompiled Hooks Already in Place:**
- **Render Queue & Pass Tags:** `src/render_queue.cpp:277-588` (`0x34C9C0`, `0x34BDA8`, `0x34B140`, `0x34AF98`), `src/hle_lod.cpp:260-292` (`0x218E68` `VisualCarDrawAll` → `PASS_VEHICLE` RAII scope), `src/native_world.cpp:223-1084` (`0x358BD0` `PASS_TRACK`, `0x223858` `PASS_SKY`, `0x325728` `PASS_WATER`), `src/native_shadows_flares.cpp:536-646` (`0x20F2D8` `ViewportRenderFinish` + `0x304D50` `PASS_FLARE`), `src/native_effects_imm.cpp` (`0x363B98`/`363F48`/`363D78`/`35DF10` `PASS_PARTICLE`/`PASS_HUD`), `src/hle_hud.cpp` (`0x119888`, `0x119F40`, `0x11DC30`, `0x381D40`, `0x382228`, `0x13EEF0`), `src/bone_pose.cpp` (`0x35A810` bone/dent uploads).

**Every Remaining Heuristic, Guess & On-The-Fly Patch to Eliminate (`H1–H16`):**

| ID | File & Line(s) | Exact Guess / Patch | Replacement (Zero Guessing) |
|---|---|---|---|
| **H1** | `native_renderer.cpp:3250-3268, 4855-4867` | Substring track-name matching (`"ANOKA"`, `"SPRING"`, etc.) for HDRI preset & yaw offset | Cooked `Section::EnvironmentProfile` (`hdri_id`, `sun_yaw_offset`) |
| **H2** | `native_renderer.cpp:4689-4703` | Hardcoded per-track `track_ev` magic numbers (`0.86..1.32`) | Physical auto-exposure histogram or cooked `base_ev` |
| **H3** | `sun_cascades.h:27-30`, `native_renderer.cpp:4638-4645` | Guessing Day/Night/Overcast/Dusk solely from `FOGCOL` luminance | Cooked GRAF `Sun (9)` / `Ambient (15)` / `FogColor (18)` + `tod` |
| **H4** | `native_renderer.cpp:9473-9625, 9706-9721` | **~55 hardcoded `.tex` substring checks** (`fade.tex`, `shad`, `sky`, `light`, 13 bulb-rack names, `grs`, `wall`, etc.) | Cooked `MaterialFlags` + `pbr_class` enum in `.eodtrack` v9 |
| **H5** | `native_renderer.cpp:1335-1370` | Runtime `material_table.inc` TSV parse + substring ORM fallback (`bale`, `tire`, `chrome`) | Cooked per-material PBR descriptors in v9 containers |
| **H6** | `native_renderer.cpp:9648-9660` | CPU pixel-rewriting of `skylin2.tex`/`skylblur.tex` (`-10,-10,-12`, `alpha=pk*6`) at upload | Offline alpha-keyed 4K Nano Banana skyline + emissive mask |
| **H7** | `native_renderer.cpp:9388-9424, 9454-9537` | CPU full-VB normal recomputation + `fade.tex` cone mesh scanning at every track load | Fix `smooth_normals()` + MikkTSpace + cone extraction in `src/cooker/` |
| **H8** | `native_renderer.cpp:9706-9833` | Runtime CPU scattering of 260K grass tufts on any `"grass_ground"` tri (grows grass on `SPRING_1` haybales!) | Cooked `Section::FoliageInstances` using biome mask + road/prop exclusion |
| **H9** | `native_renderer.cpp:3940,4051,4673,4931,4997,5116` | Unsynchronized cross-thread `memcpy` from `g_ram` (`0x3DBB48`, `0x4D7C90`, `0x447458`); fixed `1.15×2.65m` AO box for cars AND buses; dead sink `g_ee_floodlights` (`:10876`) | Per-frame synchronized EE→Render `FrameSceneSnapshot` with real per-vehicle AABB bounds (`car+0x25C` / `.eodcar`) |
| **H10** | `native_sun_cascades.hlsl:1404-1434` | Emissive skyline/bulb masks guessed from RGB peak (`smoothstep(0.36, 0.72, peak)`) | Dedicated offline BC4/BC7 emissive mask textures |
| **H11** | `native_sun_cascades.hlsl:1441-1454` | 1D luminance vertex-color unbaking (`pow(vlum, -0.72)`) + hard linear albedo cap `0.72` | Offline chromatic delighting + separate linear macro-AO channel |
| **H12** | `native_sun_cascades.hlsl:1028,1070,1383,1471,1531,1640,1658` | Non-physical multipliers (`0.28x` night passthrough, `1.42x` day car lift, `spot_scale = lerp(0.14,1.28)`, index-alternating `ti & 1` light colors, SSR reading unlit `albedo_copy`) | Lit prev-frame HDR SSR buffer, real cooked spotlight colors/cones, proper water/glass/cabin shading |
| **H13** | `native_renderer.cpp:3040-3078` | `observe_dynamic_light` scraping PS2 `PASS_PARTICLE` billboards & guessing color from RGB ratios | Direct EE simulation reads (`ObjectFireMan`, `ExhaustTorchMan`, `WobFxLight`, `hle_0017DA58`) |
| **H14** | `native_renderer.cpp:4552` | Hardcoded developer path `[local path omitted]` in `draw_sun_cascades` | Configurable env/MCP output path |
| **H15** | `native_renderer.cpp:8035-8043` | `PASS_SKY` tile suppression heuristic (`surface == "sky" && alpha_min >= 250`) | Cooked `Section::SkyDome` explicit tile vs horizon flag |
| **H16** | `native_sun_cascades.hlsl:1277-1373` | Single global rocky-dirt `world_micro_detail.htx` applied onto concrete, wood, asphalt, grass, hay; `x+z` vertical UV stretches at 45° walls | `Texture2DArray` per-material micro-detail slices (dirt, grass, concrete, wood, asphalt) + proper triplanar XZ/XY/ZY projection |

### 2.2 Why `PASS_TRACK` Dirt & Grass Still Read Flat — Exact Technical Root Cause

1. **Zero Per-Vertex Tangents (`cooked_format.h:101`):** `Vertex` is 28 B (`p[3]`, `uv[2]`, `n[4]`, `c[4]`). `ps_gbuf_pbr` (`hlsl:213-239`) computes screen-space `ddx`/`ddy` cotangent frames from PS2 UVs. `src/cooker/surface_check.cpp:277-292` proves PS2 track banks have `> 32:1` smeared UVs (`lo * 32 < hi`) and `< 1 texel/m` coarse stretches — causing `det <= 1e-10` fallback to flat `N_geom` and stretched normal blur.
2. **Broken Cooked Normals + Unwelded Runtime Fallback:** `src/cooker/cook.cpp:481-518` flips downward normals (`f[1] < -1e-4f`); `ensure_cooked_track_gpu` (`native_renderer.cpp:9388-9424`) discards them and recomputes per-`MeshPart` normals on CPU without welding coincident strip vertices.
3. **Missing `.tm0` Track Keys:** All 779 high-res track `.tm0` textures missed `assets/pbr_pack/manifest.tsv` in `99e34e8`!
4. **Fix:** Add 4-byte `int8_t t[4]` MikkTSpace tangents (32 B cache-aligned `Vertex`) + welded smooth normals in `src/cooker/`, pack `.tm0` + `.tex` in BC7/BC5, flag `MAT_TRIPLANAR` on smeared terrain triangles (`surface_check`), and bind a per-material `Texture2DArray` for world-space micro-detail + POM (separate dirt, grass, asphalt, concrete, wood slices — never rocky dirt on concrete/wood!).

### 2.3 Pre-VU1/GS Boundary: 100% High-ROI Decompile vs. Permanent Zero-ROI Silence

| Boundary Category | Current Native/Cooked % | Remaining Items to Reach 100% Native Struct Submission |
|---|---:|---|
| **`.TRK` Static World & Collision** | ~85% | Cook remaining GRAF display subtypes (`Sky 4`, `Facing 1/2/5/33`, `Rotator 7`, `Crowd 8/10/11`, `Anim 12`, `Drones 23/31`, `Fabric 32`); add `MaterialFlags`, MikkTSpace tangents, BC7/BC5, and `Barrier::surface_type` to `.eodtrack` v9. |
| **`SkyDraw` + Horizon Cards** | ~25% | Remove `cook.cpp:1289` skip; cook `Section::SkyDome` (32 cones + sky vs horizon flags). |
| **Vehicle LODs, Bones & Dents** | ~45% | Cook `Bone.mvl` + per-vertex `[bone0,bone1,w0,w1]` + LOD thresholds into `.eodcar`; bind `.eodcar` VBs directly at runtime & upload `car+0x4B8` dent/bone SSBO (retires runtime `vif_mesh.cpp`!). |
| **Destructible Props & Debris** | ~50% | Expose cooked `OBJ_DYNO` / `OBJ_EVENT_MEMBER` / `shared.eodpak` prop & wheel/panel meshes to `RenderQueueSubmitModel` by `model_id`. |
| **Water Planes** | ~60% | Cook GRAF `Water (28)` into `Section::WaterSurfaces`; feed `WaterSimulate (0x325E40)` heights directly into Plume water pass (skip immediate VIF1). |
| **Lighting & FX Triggers** | ~60% | Cook GRAF `9/15/16/17/18/26/27/29` into `TrackEnvironment` / `LightEmitters` / `EffectEmitters`; decompile `ContactApply (0x17B818)` & read `ObjectFireMan` / `ExhaustTorchMan` / `CarObject` / `WheelSet` directly into Plume GPU compute FX. |
| **2D HUD / Radar / Fonts / Menus** | ~45% | Replace `saved_ra` allowlist (`native_effects_imm.cpp:935`) with `0x4CD364`/`0x4CD468` 2D scope; submit `HudQuad` directly; cook UI/font atlases into `shared.eodpak`. |
| **Archives / Audio / FMV** | ~70% | Keep native SPU2/ADPCM HLE (optionally cook `.eodbnk` for Creation Kit); hook `MoviePlay (0x3670C8)` to host PSS/MPEG-2 → Plume texture (silences IPU DMA ch 3/4). |

**PERMANENTLY SKIP / LEAVE SILENCED (ZERO ROI — No Gameplay or Artistic Intent):**
1. **EE VIF1 / DMA Chain Packing:** DMA CNT/REF tags (`0x10000000`/`0x30000000`), `STCYCL`/`STMOD`/`STROW`/`ITOP` double-buffering, 60-vertex/33-sprite chunking, `0x70000000` scratchpad byte tables (`render_queue.cpp`, `bone_pose.cpp:47`, `native_effects_imm.cpp`).
2. **VIF1 Parser & VU1 Microprograms:** `runtime/vu/vif.cpp`, `runtime/vu/vu.cpp` (all microprograms `0x0000..0x25F0`), `runtime/render/vif_mesh.cpp` (retired once `.eodcar`/`.eodpak` bind directly), and `native_feed.cpp` DMA-tag correlation (`g_tags`).
3. **4 MB GS VRAM Swizzling, Paging & Software Rasterizer:** `native_texture_upload.cpp` (`0x35FC40`), `native_material_state.cpp` (`TEX0`/`MIPTBP`/`TEST`/`ALPHA` packing), `runtime/gs/gs_mem.cpp` (PSMT4/PSMT8/CSM1 swizzling), `gs_draw.cpp`, and `.tm0` mip0 VRAM pinning hacks (`hle_lod.cpp:114`).

---

## 3. Offline Cooker (`src/cooker/`, Schema v8 → v9) Roadmap

Unify `tools/pbr_audit.py` + `tools/pbr_pack_fast.cpp` directly into `src/cooker/` (Schema **v9**) so the retail disc AND Creation Kit / standalone mods ingest through **one deterministic offline pipeline**:

1. **Texture Ingestion & Compression (`src/cooker/textures.cpp`, `cook.cpp`):**
   - Alpha-edge RGB dilation (`a == 0`) + alpha-weighted mip generation + Lab/Linear chromatic delighting + Material Bible luminance clamping + rubber mauve neutralization.
   - Activate `TexFormat::BC7` (`BC7_SRGB` albedo, `BC7_UNORM` linear ORM) and add `TexFormat::BC5` (`BC5_UNORM` 2-channel OpenGL `+Y` normals with Toksvig roughness-lengthened mips) + `BC4_UNORM` emissive masks directly inside `.eodtrack`/`.eodcar`/`shared.eodpak` — eliminating duplicate RGBA8 + 1.9 GB sidecar `assets/pbr_pack/`.
2. **Geometry & Tangents (`src/cooker/geometry.cpp`, `cook.cpp`):**
   - Expand `Vertex` `28 B → 32 B` (`+ int8_t t[4]` MikkTSpace tangent + handedness), fix `smooth_normals()` (remove `f[1] < -1e-4f` flip, weld coincident strip positions by crease angle), flag `MAT_TRIPLANAR` on smeared/coarse triangles via `surface_check.cpp`, and cook `Bone.mvl` + skin/dent weights into `.eodcar`.
3. **New v9 Sections (`src/assets/cooked_format.h`):**
   - Expanded `Material` (`albedo_tex`, `normal_tex`, `orm_tex`, `emissive_tex`, `emissive_nits`, `pbr_class`, `micro_detail_slice`, `MaterialFlags`, `uv_clamp`).
   - `Section::TrackEnvironment` (HDRI ID, sun/ambient/fog, base EV, day/night/dusk/overcast), `Section::LightEmitters` (aimed floodlights + cones + bulbs), `Section::SkyDome` (32 cones + sky vs horizon), `Section::WaterSurfaces`, `Section::EffectEmitters`, `Section::FoliageInstances` (pre-scattered grass/foliage respecting biome + road/haybale exclusion), and an offline `assets/remaster_meshes/` override table (keyed by `Model::geometry_hash` / `MODL` stem) for 3D tree/prop/hero replacements.

---

## 4. Complete Lighting, Reflections, Material & Vehicle Interior Audit (All 14 Tracks)

### 4.1 Stadium Floodlights Deep-Dive (All 6 Night Tracks)

- **Retail GRAF `FlareSource` (`subtype 26`, `0x2224C0`, `0x4C`B stride):** stores **ONLY** `{pos[3] @ +0x2C, size @ +0x38, intensity @ +0x3C}` — zero color, aim, radius, or cone angle!
- **EE Runtime `PointLightFlare[24]` (`0x3DBB48`, count `0x3DBF68`, stride `0x2C`):** hard 24-entry cap in `0x3052F0` silently drops **8 of 32 towers on `BAXTER`** and **5 of 29 on `GILROY`**!
- **All 6 Night Tracks:** `ANOKA` (19 `FlareSrc` / 30 `fade.tex`: 20 `Cross Fader` + **10 `Linear Drone` bug**; missed `ma-lite3.tex`), `BAXTER` (32 `FlareSrc` / 48 `fade.tex`; carnival `ride3/stand3/chair2` excluded), `BEMIDJI` (10 `FlareSrc` / 26 `fade.tex`), `GILROY` (29 `FlareSrc` / 40 `fade.tex`; missed `ma-lite3.tex`), `HASTINGS` (14 `FlareSrc` / 43 `fade.tex`; `in-lite.tex` excluded), `KENYON` (19 `FlareSrc` / 50 `fade.tex`; `in-lite.tex` excluded; distant cones at Y=80m).
- **Target Architecture:**
  1. **Cook all `FlareSource` + strictly `subtype 0/25` `fade.tex` cones + bulb-rack normals** into `Section::LightEmitters` (recovers dropped Baxter/Gilroy towers, eliminates Anoka Linear Drone cones).
  2. **HDR Bulbs (`15–40` linear):** Add `ma-lite3.tex` & `in-lite.tex` with offline emissive masks isolating filaments from metal brackets → feeds Karis 5-mip bloom + AgX halos.
  3. **Aimed PBR Spotlights (all 16 UBO slots):** Upgrade the 4 nearest towers in `Pass 1` (`depth[0]` 2×2 1024²) from camera-centered ortho to **perspective spotlight shadow frustums** matching `(apex, aim, outer_cos)`; drop `spot_scale = lerp(0.14, 1.28)` & `ti & 1` color-flip hacks.
  4. **Volumetric Light Cones:** Rasterize cooked `fade.tex` 3D cone bounding frustums (`CullMode=FRONT`, depth-clamped `min(scene_depth, t_exit) - max(near_z, t_entry)`) with 8–12 IGN-jittered steps sampled against the 4-tower shadow atlas (real moving car shadow shafts inside floodlight beams!) at `< 0.4 ms` GPU.

### 4.2 Vehicle LOD0 Interiors Audit (Path A Cockpit vs. Path B Exterior Cabin)

- **Path A — First-Person Cockpit (`Low0.mod` 182–542 tris + `steer3.mod` + `SLight.mod` + `dashshad.mod` + `siren.mod`/`siren_flare.tex`):** Drawn by `f_00219560 → f_00219C48` / `f_00219608` **strictly AFTER `emit_viewport_finish_marker()`** (`src/native_shadows_flares.cpp:620-631`) with near projection `[0.1m, 20.0m]` and zero `VehiclePassScope`. Gets **zero G-buffer, zero shadows, zero PBR/IBL, zero HDR bloom, zero AgX/TAA**.
  - **Fix:** Move `f_00219608` (roof sirens) *before* `emit_viewport_finish_marker()` into `PASS_FLARE`/`PASS_VEHICLE` so beacons bloom in HDR and inject real rotating red/blue point lights; render `Low0.mod` cockpit with a dedicated forward PBR pass sharing `GiShadowUBO` + near CSM + HDRI IBL + cabin `sky_vis` + AgX!
- **Path B — Exterior Cabins (`Low1.mod` `all_intr`/`BIntr`/`interior`/`casket` + `driver01.mod` `Drvr_hlm` + `steer1`):** Currently in G-buffer & CSM shadows, **but 4 concrete defects:**
  1. **Sky IBL leak:** `sky_vis_depth` ignores dynamic car roofs and `dh < 0.65m`, leaving `sky_vis = 1.0` + `veh_fill_lift = 1.42` inside every cabin! **Fix:** Tag `car_interior` with dedicated cabin enclosure `sky_vis` gating (`~0.22–0.32`, `spec_sky_vis = 0`) + analytical car-roof box occlusion using real per-vehicle bounds.
  2. **Clearcoat conflation:** `observe_sun_caster` tags every `PASS_VEHICLE` sub-mesh `is_car_body = true` (`w_tag = -2.0`). Separate `CAR_BODY` from `CAR_INTERIOR`/`CAR_CHASSIS`/`CAR_TIRE` cleanly.
  3. **Missing interior normals & helmet misclassification:** `all_intr`, `bintr`, `steer1`, `drvr_hlm` have `-` normal maps in `manifest.tsv`, and `Drvr_hlm.tex` is mapped to `0.88` matte concrete instead of glossy painted polycarbonate (`r=0.22–0.32, coat=0.5`).
  4. **SSR unlit feedback:** Upgrade `trace_ssr_reflection` (`hlsl:1098`) from sampling unlit `albedo_copy` to sampling **previous-frame lit HDR color** (`hdr_prev`, already allocated for Reprojection TAA!) so car chrome and paint reflect real shadows, floodlights, and fires.

### 4.3 Complete 14-Track Retail Feature & Optical Applicability Matrix

| # | `.TRK` Stem | Display Name | Regime / `.hibl` | Real Water Bodies | Covered Roofs / Bridges (`sky_vis`) | Night Floodlights (`FlareSrc` / `fade`) | Fire / Barrels / Haybales / Fireworks | Foliage / Trees / Grass / Notes |
|---:|---|---|---|---|---|---|---|---|
| 1 | `AFTON` | **Woodly** | Day Clear (`afton_day`) | **YES (Dynamic `Water 28` `h2o` + static `sween` [misclass!])** | Minimal | 0 | 159 `bbl_burn`, 978 haybales, 7 efx | 217 facing; **0** `grass_ground` matched (fix 3D grass!) |
| 2 | `ANOKA` | **Anoka** | **Night** (`anoka_night`) | **YES (Static `river.tex` [misclass!])** | Bridge, Pole Barn, Shed (47) | **19** / 30 (10 LinearDrone bug) | 101 `bbl_burn`, 607 haybales, fireworks | 303 facing, 241 trees, **Minneapolis skyline** + `neonred` |
| 3 | `BAXTER` | **Baxter** | **Night** (`baxter_night`) | None | Grandstands & Tents (22) | **32 (8 dropped!)** / 48 | 304 `bbl_burn`, 1092 haybales, 4 fireworks | Carnival rides (`ride3/stand3/chair2` need emissives) |
| 4 | `BEMIDJI` | **Hampton** | **Night** (`baxter_night`) | **YES (Night pond `waterb1/2` — verify mesh vs barrel!)** | Open | **10** / 26 | 163 `bbl_burn`, 584 haybales, 6 fireworks | 92 facing, 100 trees; `ko-drt1.tm0` missing from `material_table.inc` |
| 5 | `DENNISON` | **Dennison** | Day Overcast/Dusk (`dennison_day`) | None | Barn + Sheds (`barn-1`, `shed`) | 0 | 287 `bbl_burn` + **track `fire.tex`**, 1062 haybales | Low-sun dusk grazing test (`el 35.7°`) |
| 6 | `DUNDAS` | **Dundas** | Day Overcast (`dundas_day`) | None | Shed (`roofrust`, `shed_1`) | 0 | 85 `bbl_burn`, 821 haybales, `blacksmoke` | **287 dynos** (highest destructible prop stress!) |
| 7 | `EAGAN` | **Eagan** | Day Midday (`eagan_day`) | **YES (Static `water1.tex` Y=4.8m)** | Bridges & Roofs (57 + 15 stands) | 0 | 94 `bbl_burn`, 1065 haybales, `bigsmoke` | High-albedo midday anti-blowout test |
| 8 | `GILROY` | **Gilroy** | **Night** (`anoka_night`) | None | Grandstands (`stand6`), hangars | **29 (5 dropped!)** / 40 | **397 `bbl_burn` (highest!)**, 1343 haybales | **3,656 models** (worst-case night geometry/FPS!) |
| 9 | `HASTINGS` | **Hastings** | **Night** (`hastings_night`) | None | Sheds & Tents (5) | **14** / 43 (`in-lite` excluded) | **386 `bbl_burn`, 1879 haybales, live `fire1`/`fire-burst`** | **Primary live-fire night arena** (`EV 1.32`) |
| 10 | `HOMEBASE` | **Home** | Day Clear (`afton_day`) | **FALSE POSITIVE (`Driver1-3.tex`!)** | Garage/Barn (`m-roof1`) | 0 | Metal drums `j-drum1/2`, 15 efx | 298 trees/bushes; **no `No-Rules Race` in arcade** |
| 11 | `KENYON` | **Kenyon** | **Night** (`kenyon_night`) | **FALSE POSITIVE (52m `h2o-*` tower!)** | Underpass/Overpass | **19** / 50 (`in-lite` excluded) | 53 `bbl_burn`, 897 haybales, 13 efx | Darkest night arena (`EV 1.32`), School Bus cabin test |
| 12 | `MANKATO` | **Mankato** | Day Midday (`mankato_day`) | **YES (Static `we-h2o2.tex` Y=-10..-4m)** | Roofs/Bleachers (`nc-roof1`) | 0 | 290 `bbl_burn`, 1264 haybales | **8,715 objects (highest object count!)** |
| 13 | `SPRING_1` | **Ashland** | Day Clear (`spring1_day`) | None | Farm Barns (`farm1`, `farmb-*`) | 0 | **1,674 haybales (`haybail1/2` grow 3D grass BUG!)** | Primary haybale SSS & dirt oval stress test |
| 14 | `WELCH` | **Welch** | Day Clear (`afton_day`) | **YES (Static `h20.tex` + waterfall `fall.tex`)** | **Iconic Covered Wooden Bridge** | 0 | 4 efx (`bigsmoke`, `bigblurred1-3`) | **364 facing trees (highest!)**, **canonical `sky_vis` test** |

**Missing Optical Features to Implement:**
- **Dedicated `PASS_WATER` PBR Pass (5 real water tracks: `AFTON`, `ANOKA`, `EAGAN`, `MANKATO`, `WELCH`):** Currently raw PS2 passthrough! Build dual-scroll animated normal ripples, Schlick `F0 = 0.02` Fresnel, half-res mirrored **Planar Reflection RT** (on `AFTON` flat pond + `EAGAN`/`MANKATO`/`WELCH` flat water planes) with SSR + 4K HDRI fallback, Beer-Lambert depth absorption + dual-layer animated underwater caustics (using `scene_depth - water_depth`), and depth-difference shoreline + `WaterSimulate` splash foam.
- **Thin-Surface SSS / Transmission & Fresnel Rim:** Port foliage/haybale/cloth wrap-SSS (`pow(saturate(dot(-V, L)), 3.0)`) from legacy `native_modern.hlsl:934` into `native_sun_cascades.hlsl` for replacement 3D trees, `foliage_cutout`, haybales (`SPRING_1` / `W_haybl`), and cloth banners; add grazing retroreflective Fresnel on night highway/sponsor signs.

---

## 5. Full-Game Texture Classification (`material_table.inc`: 3,961 / 3,961 Rows)

Generated and verified 100.0% deterministically by [`tools/classify_asset_remaster_manifest.py`] (`../tools/classify_asset_remaster_manifest.py`, source checkout) into [`docs/asset_remaster_manifest.csv`](09-asset-remaster-atlas.md) (`3,962` lines = header + **3,961** rows, 0 unclassified).

### 5.1 Exact Reconciliation of Counts Across All Repo Files
- **`3,961`** data rows in `runtime/render/material_table.inc` (`3,522` `T####` + `439` `A####` across 35 surface tags).
- **`3,927`** bound rows (`34` unbound `indexKey == "-"` census/direct-color rows), **100% present on retail disc**.
- **`3,924`** unique `(ik, pk, w, h)` keys in `material_table.inc` (`3` duplicate pairs: `T0418/T0987`, `T0536/T0956`, `T1167/T1188` — note `T1167 dirt` must override `T1188 wood` for `HASTINGS#rd-1.tex`).
- **`3,925`** unique indexed `(ik, pk, w, h)` keys on retail disc (**1 missing key**: `BEMIDJI.TRK#ko-drt1.tm0` `b9610d79724928a7/ecf51198d63682f2 256×256` dropped by `material_runtime.py` Pass 3 `(ik,w,h)` dedup without `paletteKey`).
- **`2,509`** entries (`2,123` unique keys) in `tools/pbr_all_tracks_manifest.json` → **`1,875`** BC7 packs in `assets/pbr_pack/manifest.tsv` (`99e34e8`), which missed **all 779 high-res track `.tm0` counterparts**!

### 5.2 Four-Pipeline Master Distribution (All 3,961 Entries)

| Target Pipeline | Rows | % | Packed in `99e34e8` | Needs Emissive Mask | Needs Rough/Metal Mask | Alpha Cutout | Key Subcategories & Action Plan |
|---|---:|---:|---:|---:|---:|---:|---|
| **`CC0_PBR_TILING`** | **1,420** | **35.85%** | 862 | 21 | 418 | 301 | `dirt` (288), `metal_painted` (217), `concrete` (193), `wood_bark` (171), `metal_bare` (111), `grass_turf` (96, **+3D infield grass overlay**), `metal_rusty` (81), `asphalt` (63), `rubber_tire` (62, **rescued `w_hay-ti`**), `brick` (35), `rock` (30), `gravel` (23), `hay_bale` (14, **rescued from foliage/grass**), `mud` (12), `water` (11, **excludes 5 `Driver*` bugs**), `glass` (9), `sand` (4). Add missing CC0 scans for `brick`, `rock`, `mud`, `sand`, `gravel`, `water` + pack ALL `.tm0` counterparts! |
| **`NANO_BANANA_BESPOKE`** | **1,363** | **34.41%** | 933 | 890 | 907 | 227 | `car_livery_playable` (573 — UV-locked 2K/4K + chrome/rust/paint R/M + headlight/taillight emissive), `sponsor_billboard_sign` (309 — 176 night emissives), `static_prop_vehicle` (125), `horizon_backdrop` (111) + `horizon_skyline_night` (6 — 4K + window emissive mask), `bespoke_prop_atlas` (108), `emissive_lamp_beacon` (36 — 100% emissive+R/M masks), `car_interior_and_parts` (33), `fabric` (18), `road_skidmark_decal` (15), `plastic` (13), `other` (9), `driver_character` (5, **rescued from `water`**), `car_damage_decal` (2). |
| **`GEOM_3D_REPLACEMENT`** | **207** | **5.23%** | 82 *(wrongly!)* | 7 | 0 | 186 | `foliage_tree` (79 — replace with 3D PBR trees + SSS), `foliage_shrub_reed` (57 — 3D shrubs/reeds), `crowd_card` (60 — 3D low-poly spectators or 2K cutout interim), `fire_flame_card` (7 — replace with 3D volumetric fire emitters), `grass_patch_cutout` (4 — 3D grass-edge tufts). **Strip wrong wood/concrete BC7 packs from `99e34e8`!** |
| **`EXCLUDED_SPECIAL`** | **971** | **24.51%** | 1 (`clear.tex` bug) | 48 (VFX) | 0 | 153 | `hud_ui_frontend` (399 — **bit-exact 0-drift bypass**), `sky_dome_hdri` (326 — 4K HDRI sky), `fake_shadow_lightpool` (101) + `fake_ground_lightpool` (9 — suppressed), `native_fx_utility` (54), `vfx_fire` (21), `vfx_smoke` (21), `vfx_spark` (6 — replaced by native GPU compute FX), `unbound` (34). |
| **TOTAL** | **3,961** | **100.00%** | **1,878** | **966** | **1,325** | **867** | **100.0% classified, 0 unclassified rows.** |

---

## 6. Decompiled Gameplay FX Audit (Zero PS2 Sprites)

### 6.1 Authoritative EE Physics-to-FX Bus & Live Simulation Structs

All gameplay FX cross from fixed-step physics into FX via two 4,104-byte ring buffers (`0x004474A8` via `f_00177328`; `0x004484B0` high-priority/weapons via `f_00177348`), drained by `f_0021CBC0` into handler table `0x00496288` (`EventInstallHandler 0x0021CD90`):
- **Type `1`** (`0x20`B → `0x002EE5B0`): continuous grind/scrape sparks (`|v|^2 > 25.0`, car vs asphalt/concrete/wall)
- **Type `2`** (`0x38`B → `0x002EE2A8`): high-impulse impact sparks + metallic debris (`(n·J)^2 > 2.5e7`, `|v|^2 > 64.0`)
- **Type `3`** (`0x14`B → `0x002EE778`): **chicken explosion** `{pos[3], radius, flag}`
- **Type `5`** (`0x10`B → `0x0030F338`): **exhaust backfire flare** (`(car[+0x1B8C] - car[+0x1B70]) > 0.2f` in `f_001877C8`)
- **Type `6`** (`0x0C`B → `0x002ED488`): **dark exhaust smoke puff** (`ExhaustSmokeMan *(0x003D945C)`)
- **Type `7`** (`0x1C`B → `0x002EA400`): **haybale smash** (`class_id == 0x6F`, `|v|^2 > 56.25`) / event dust

### 6.2 Exact Zero-PS2-Sprite Plume Replacement Blueprint (Keep Simulation, Replace Only Sprites)

Keep **all** EE simulation updates (`0x2E7278`, `0x30AEA0`, `0x17DA58`, `0x189648`, `0x1BC968`, `0x30B0F8`) running bit-identically so physics, shockwaves, haybale ignition/charring (`wob+0x44`), barrel tip-over spills (`0x30DB10`), and netplay/replays stay 100% deterministic. Suppress **only** the PS2 sprite renderers and drive native Plume GPU compute FX + real dynamic local lights directly from live EE structs:

| FX System | Exact EE Struct / C++ Hook Source (Offsets Verified) | Native Plume PBR/HDR Replacement | PS2 Sprite Render to Suppress |
|---|---|---|---|
| **Chicken Explosions** | Hook `hle_0017DA58` (`src/game_patches.cpp:383`, fires identically for live, netplay & `chicken_replay.cpp:95`, carries mutator-scaled `$f12` radius & `$f13` force). Body `0x228`B (`vtable 0x3F9538`, pos `+0x88`, state `+0x1E0..+0x1F4`). | Multi-layer HDR volumetric fireball + ground shockwave ring + 60–120 GPU compute tumbling 3D feathers/debris + decaying HDR flash point light (`r = 2.8*radius`, `18→0` over `0.45s`). **Keep `f_0030B0F8` haybale ignition!** | `0x002EE900` (`expseq.val`), `0x002EE118` feathers (`*(0x3D9474)`), blast smoke in `0x002E8A08` |
| **Exhaust Backfire Flares** | Read `ExhaustTorchMan` (`*(*(0x003DC098))`: count at `+0x1E00`, 128×`0x3C`B world-space transforms: `+0x00..+0x23` 3×3 basis, `+0x24..+0x2F` `world_tip_pos[3]`, `+0x30..+0x3B` `scale_state[3]`). | Procedural HDR blue-core→amber Mach-diamond flame cone aligned to basis + flickering `4.5m` tailpipe point light + 3–6 compute carbon embers + soot puff. | `0x0030E368` (`bfedge.tex` / `bfface.tex`) |
| **Burning Haybales & Metal Barrels** | Read `ObjectFireMan` (`*(0x003DC094)`): `ActiveObjectFire[4]` @ `+0x280C` (stride `0x38` → `FlammableObject[256]` @ `+0x0008` w/ `wob_ptr`, local AABB `+0x04..+0x1B`, `fire_flags` `+0x20`, `burn_state` `+0x24`) AND `BarrelFire[32]` @ `+0x28F0` (stride `0x24`: `wob_ptr`, `local_center[3]`, `radius`, `tipped_over`) + `GroundFireMan *(0x3DC080)` + `EngineFireMan *(0x3DC088)` + `FuelLeakMan *(0x3DC090)`. | GPU compute turbulent HDR flames + rising heat shimmer + black soot columns + sparks inside exact barrel rim / haybale AABB faces + real flickering 2200K point light (`r=12–16m`). | `0x0030AE30` (`firefull.tex` / `firebase.tex`) |
| **Glowing Night Track Signs & Beacons** | Read `WobFxLight` (`0x003DC028`, count `0x003DBFD0`, stride `0x24`: `wob_ptr`, `local_offset`, `freq`, `radius`), `PointLightFlare` (`0x003DBB48`), `LightSet` (`0x003DBFCC`), `TrackEfx` (`0x00328450`), + cooked `MAT_EMISSIVE_LAMP` centroids. | Offline HDR emissive masks (`4–40` linear) + pulsing/rotating local point lights (colored neon spill onto barriers/asphalt, rotating red/blue cop/bus sirens) + GPU compute night bugs. | `0x00304D50` PS2 flare quads, `0x00307B00`, `0x0032A640` `SpriteBegin` |
| **Dynamic Dust, Dirt Clods, Tire & Exhaust Smoke** | Read `CarObject` (`*(0x447458+i*4)`: `Wheel[4]` @ `+0x1A00` stride `0x54` w/ `ground_material_id +0x44`, `excess_slip +0x48`, `wheel_flags +0x50` [`0x02` tire smoke, `0x04` dirt dust, `0x80` detached], `wreck_state +0x1BE8`) + `WheelSet *(0x494D34)` (`groundNormal[4] +0x110`, `groundPoint[4] +0x150`) + `ScolCache *(0x494D18)` + `EfxCarInfo/Data *(0x3D9420/3C)` (exact `exhaust%d`/`engine`/`radiator` 3×4 helpers). | Native GPU compute volumetric particle system evaluating **true per-particle world position** (fixing `e1d7736`'s `(0,0,0)` bug!) against CSM shadow cascades, Henyey-Greenstein sun scatter, 4-tower floodlights, 32 dynamic local lights, and soft depth-fade — plus ballistic 3D dirt clods & golden haybale straw! | `0x002E8A08`, `0x002F0078`, `0x002EE118` clods |
| **Collision Sparks & Haybale Smash** | Hook `CarApplySolvedContact` (`0x00189648`, `src/decomp_vehicle_control.cpp:912`) + Event Types `1`, `2`, `7` on `f_00177328`. | 15–80 ballistic HDR velocity-stretched spark streaks (`emissive=8..16`, gravity, ground bounce `e=0.45`) + `0.08s` contact flash point light; golden straw + dust burst on haybale smash. | `0x002FA5F8` (`spark.tex`), `0x002EA400` (`haydust.tex`) |
| **Dynamic Local Light List** | Replace sprite-scraping `observe_dynamic_light` (`native_renderer.cpp:3019`) with direct gather from all structs above, expanding `ubo.dyn_lights` from 8 → 32 clustered/tile lights. | Deterministic, zero-PS2-sprite local illumination across explosions, barrels, haybales, backfires, sirens, and night signs. | Delete `observe_dynamic_light` billboard scraper |

---

## 7. Adversarial MCP Test Plan Across All 14 Retail Maps

### 7.1 Existing MCP Inventory & Immediate Harness Bugs to Fix First

`src/agent_mcp.cpp` currently exposes **39 MCP tools** backed by **52 `live_link` commands** (`src/live_link.cpp`). Before running the 14-map suite, fix 4 concrete bugs surfaced by our audit:
1. **Cooker `MAT_WATER` False Positives (`src/cooker/cook.cpp:374`):** Exclude `"driver"` (HomeBase `Driver1-3.tex`) and `"h2o-pil"`/`"h2o-top"`/`"h2o-mn"` (Kenyon 52m water tower) and reject vertical span `> 3.5m`.
2. **`puppet_render` Debug Mode Clamp (`src/agent_mcp.cpp:1897`):** Raise `debug_mode` max from `7` → `10` (exposing Mode `8` HDR Bloom audit, Mode `9` Haze/`sky_vis` audit, Mode `10` `dbg_pbr_missing`) and expose `classic_sky`.
3. **`puppet_car` Strips Velocity (`src/agent_mcp.cpp:1844-1848`):** Forward `vel` and `angvel` to `car.pose` (already supported in `live_link.cpp:941`).
4. **Track Alias Normalization (`src/live_link.cpp:2976`, `src/session_start.cpp:243-252`, `src/agent_mcp.cpp:1772`):** `"Woodly"` IS `AFTON.TRK` (similarly `"Hampton"`=`BEMIDJI`, `"Ashland"`=`SPRING_1`, `"Home"`=`HOMEBASE`). Return BOTH `track` (cooked stem) and `track_display_name` in `render.telemetry`, add `"hampton"`/`"ashland"`/`"home"` to `kTrackAliases`, and resolve aliases before transition polling.

### 7.2 Seven New Deterministic MCP Simulation Hooks Needed (`src/live_link.cpp` + `src/agent_mcp.cpp`)

| # | `live_link` Cmd (`MCP Tool`) | Key JSON Parameters | Exact C++ / EE Hook Mechanism |
|---|---|---|---|
| 1 | `fx.chicken` (`puppet_chicken`) | `mode: detonate_at\|launch_from_car\|rain_burst`, `slot`, `pos`, `forward_dist`, `radius`, `force`, `scorch`, `arm_cheat` | Arms `0x3C4190 \|= 0x09`; invokes `f_00212600` (scorch) + `f_00177348(3, desc, 0x14)` + `f_0017DA58` shockwave (or `chicken_launch_native` via `kWeaponRegistry 0x3CE3F8`). |
| 2 | `fx.fire_prop` (`puppet_fire`) | `op: list\|ignite\|engine_fire`, `kind: barrel\|haybale\|trkefx\|any`, `slot`, `pos`, `smoke_level` | Lists `bbl_burn`/`haybail`/`fire1` + live EE wobble props (`0x447404`, vtable `0x3FC6C8`); ignites via `f_0030FFE0` (`IgniteInRadius`) / `f_00177348(3)` / `EngineSmokeUpdate (0x2E8D20, level=10)`. |
| 3 | `physics.collide` (`puppet_collide`) | `mode: car_to_car\|car_to_wall\|direct_spark_contact`, `slot_a`, `slot_b`, `speed_mps`, `separation_m`, `angle_deg`, `pause_on_impact` | Unfreezes cars, sets opposing `vel` on `car+0x104` + rigid body `*(0x494D30)`, steps ticks and auto-pauses on exact frame damage jumps or spark draws (`0x2FA5F8`) trigger — or calls `f_0017B918` directly above `741.67` impulse. |
| 4 | `cam.cabin` (`puppet_cabin`) | `slot`, `mode: retail_cockpit\|freecam_interior`, `seat_offset`, `force_lod0` | Switches player 0 to `Cockpit` (`0x3C411C=0`, `0x48CB90=0`) OR places freecam inside `car+0x64` driver headbox (removing `distance >= 0.5m` clamp) and verifies visual car `+0x54C == 0` (`Low0`). |
| 5 | `water.inspect` (`puppet_water`) | `op: query\|stage_view\|spawn_test_surface`, `body_index`, `view_pitch_deg` | Queries live EE `WaterSurface *(0x3DC134)` + filtered `MAT_WATER` bounds (flagging false positives!), stages grazing Fresnel + caustics camera, or invokes `WaterCreate (0x326188)` on dry tracks. |
| 6 | `lights.floodlights` (`puppet_floodlights`) | `op: query\|aim_at_tower`, `tower_index`, `camera_dist_m` | Exposes cooked `LightEmitters` / `stadium_cones` + 4 active `night_towers` + 16 `stadium_spots` via `ShadowLabStats`; stages camera viewing bulb core (`15–40` HDR) + volumetric cone + ground pool simultaneously. |
| 7 | `env.indoor_probe` (`puppet_indoor`) | `op: query\|stage_transition`, `roof_index`, `phase: outdoor\|threshold\|indoor` | Upward BVH raycast (`raycast_collision`) + `sky_vis_depth` probe; stages `outdoor (12m out) → threshold (0.5m edge) → indoor (roof center)` transition on Welch/Anoka/Eagan/Dennison/HomeBase. |

Also extend `ShadowLabStats` (`runtime/render/native_renderer.h`) & `render.telemetry` with: `track_display_name`, `dyn_light_count`, `stadium_spot_count`, `taa_active`, `sky_vis_active`, `hud_trace` counters (`fresh_hudless`, `redraw_hudless`, `redraw_hud_partial`), and optional `audit_hdr: true` GPU histogram (`hdr_p50_luma`, `hdr_p99_luma`, `hdr_max_luma`, `nan_inf_pixels`, `sdr_bloom_leak_pixels`).

### 7.3 Quantitative Pass/Fail Acceptance Gates (`G1–G10`, Enforced Across All 14 Maps)

| Gate | Pass Criterion | Hard Auto-Fail |
|---|---|---|
| **G1: Native Retina FPS** | `fps_median >= 60.0`, `mean_ms <= 16.67`, `p95_ms <= 20.0`, `shadow.cpu_ms <= 3.5` (including worst-case 48-car `GILROY` & 8,715-object `MANKATO`) | `fps_median < 60.0` or `p95_ms > 22.0` |
| **G2: Zero PBR Reverts** | `pbr_executed_last == true`, **`revert_frames == 0`** across 30s AI soak, collisions, & all 14 track switches | Any `revert_frames > 0` |
| **G3: Bit-Exact HUD** | `hud_trace`: `fresh_hudless == 0`, `redraw_hudless == 0`, `redraw_hud_partial == 0`; A/B HUD diff (`mode 0` vs `mode 3`) **`max_channel_diff == 0`** + Demo Derby radar blips visible | Any HUD pixel drift or dropped radar blip |
| **G4: HDR & Bloom Bounds** | `nan_inf_pixels == 0`, **`sdr_bloom_leak_pixels == 0`** (`mode 8`); Day `p50 ∈ [0.18,0.55]`; Night `p50 ∈ [0.02,0.16]`, bulbs `max ∈ [15.0,40.0]` | Any NaN/Inf or SDR diffuse/dirt/cloud bloom |
| **G5: Indoor `sky_vis` & Spec** | Under roof (`WELCH`, `ANOKA`, `EAGAN`, `DENNISON`, `HOMEBASE`, `KENYON`): `sky_vis <= 0.22`, **`spec_sky_vis == 0.0`**, `mode 7` hood mean luma `<= 0.03`; open sky `sky_vis >= 0.95` | Sky reflection leak indoors (`mode 7 > 0.05`) |
| **G6: Water & False-Pos Check** | All 5 water tracks (`AFTON`, `ANOKA`, `EAGAN`, `MANKATO`, `WELCH`): Fresnel planar/SSR reflection + animated caustics (`t=0` vs `t+10` diff `> 0.005`) + shore foam; `HOMEBASE` & `KENYON` = `0` water | Flat passthrough water, frozen caustics, or driver/tower tagged as water |
| **G7: Native FX & Dyn Lights** | On `fx.chicken`, `fx.fire_prop`, `physics.collide`: `dyn_light_count >= 1`, ground ROI `Δluma >= +0.06`, zero PS2 sprite quads drawn | `dyn_light_count == 0` or PS2 sprites still visible |
| **G8: TAA Stability** | `taa_active == true`, zero >2px ghost trail at 30 m/s, static fence RMS temporal diff `< 0.015`, clean cut-invalidation on freecam jump | Multi-frame ghost trails or shimmer |
| **G9: Night Floodlights** | All 6 night tracks: `night_tower_count ∈ [1,4]`, `stadium_spot_count ∈ [4,16]`, HDR bulb bloom + depth-occluded volumetric cones + even wall/dirt pools (no `BAXTER` 4× overexposure, no dropped towers) | Dropped towers, un-aimed cones, or cones piercing solid walls |
| **G10: LOD0 Cabin & Cockpit** | Both `retail_cockpit` (`Low0`) & `freecam_interior` (`Low1` incl. School Bus on `KENYON`): `lod == 0`, PBR+CSM+AgX active, cabin `sky_vis <= 0.32`, zero sky-IBL blowout on dash/seats, glossy helmet `Drvr_hlm` | Unlit PS2 cockpit, sky-lit cabin interior, or matte concrete helmet |

---

## 8. Prioritized Execution Roadmap & Guardrails (Feeding Directly Off `pbr-layer2a` @ `433a2b2`)

### Mandatory Execution Guardrails
1. **Clean Baseline First:** Stash all pre-Phase-A working-tree band-aids (`spot_scale`, runtime `fade.tex` Linear Drone scanner, fixed `1.15×2.65m` AO box) before starting Phase A so permanent fixes never sit on top of hacks.
2. **Split Phase B into B1 & B2:** Ship **B1** (Static `.eodtrack` v9 schema migration: MikkTSpace tangents, BC7/BC5, `LightEmitters`, `SkyDome`, `TrackEnvironment`) and verify all 14 tracks BEFORE starting **B2** (Vehicle `.eodcar` / `Bone.mvl` SSBO denting + retiring `vif_mesh.cpp`).
3. **Lit SSR Water Before Planar RT (Phase D):** Test `PASS_WATER` with Phase C's lit `hdr_prev` SSR + 4K HDRI fallback + animated caustics/foam first; only add a mirrored half-res planar RT if SSR artifacts on `AFTON`'s pond actually distract in motion (avoids doubling draw calls on 8,715-object `MANKATO`).
4. **Pull MCP Harness Fixes Forward:** Land the 4 MCP harness fixes (`debug_mode` max `7 → 10` + `classic_sky`, `puppet_car` velocity forwarding, track alias normalization, `MAT_WATER` false positives) inside **Phase A**, and build each new MCP simulation hook (`lights.floodlights`, `fx.chicken`, `fx.fire_prop`, etc.) in the exact phase that implements that system.
5. **Gate Nano Banana Rollout (Phase F):** Run a **~20-asset pilot batch** first (6 Anoka 4K night skylines + window masks, 1–2 hero car liveries, handful of sponsor billboards) and verify UV lock + text legibility before scaling to all 573 car liveries / 1,363 bespoke rows.
6. **Parallelism Discipline:** One phase at a time with build + independent read-only Verifier sub-agent + commit gate between phases. Parallel sub-agents are allowed ONLY on strictly disjoint files (e.g., Phase A 3-way split; Phase F asset groups; Implementer + separate Read-Only Verifier). Stick to a single agent for tightly coupled C++/HLSL UBO boundaries (Phase B1, B2, C, E).

| Phase | Scope & Exact Deliverables | Key Gates Verified |
|---|---|---|
| **Phase A — Delivery-Boundary Regressions + 4 MCP Harness Fixes + `.tm0` Unlock (Safe 3-Way Split)** | **A1 (Render/HUD):** Fix `src/native_effects_imm.cpp:935` 2D HUD/radar scope (`0x4CD364`/`0x4CD468` + `0x11C444`/`0x297458`/`0x381FE8`) + restore Demo Derby radar default-on (`src/hle_hud.cpp`); remove `skylin2`/`skylblur` from `ct.tex_additive` & preserve skyline luminance (`native_renderer.cpp:9576`); exclude `hay`/`bale`/`straw` from 3D infield grass (`SPRING_1`).&lt;br>**A2 (Cooker/Packing):** Alpha-0 opaque RGB dilation + alpha-weighted mips + `alpha_min >= 240` opaque (`cook.cpp`, `textures.cpp`, `pbr_pack.py`, `pbr_pack_fast.cpp`, rubber mauve fix); fix `cook.cpp:374` `MAT_WATER` false positives (`driver`, `h2o-*` water tower); unlock ALL 779 high-res track `.tm0` textures (`world_export.py`, `pbr_audit.py`, `pbr_pack.py`) and strip the 82 wrongly-packed foliage/fire/clear rows + rescue `w_hay-ti.tex`.&lt;br>**A3 (MCP & Table):** `puppet_render` `debug_mode` max `7 → 10` + `classic_sky`, `puppet_car` `vel`/`angvel` forwarding, `render.telemetry` `track_display_name` + `kTrackAliases` (`hampton`/`ashland`/`home`), and `material_runtime.py` (`\briver\b` word boundary + `(ik,pk,w,h)` dedup for `ko-drt1.tm0`). | **G2, G3** (bit-exact HUD + Demo Derby radar blips), Anoka skyline visible, zero pink fringes, 100% `.tm0` track coverage, 0 `MAT_WATER` false positives, 0 grass on `SPRING_1` haybales |
| **Phase B1 — Static `.eodtrack` Schema v9 (Single Agent)** | Expand `Vertex` (`28→32 B` MikkTSpace tangents + fixed welded `smooth_normals()`), `Material` (`MaterialFlags`, PBR class, emissive nits, micro-detail slice, `MAT_TRIPLANAR`); embed BC7/BC5 + Toksvig mips + chromatic delighting + emissive masks directly in `src/cooker/`; cook `Section::TrackEnvironment`, `Section::LightEmitters` (all `FlareSource 26` + strictly `subtype 0/25` `fade.tex` cones + bulb-rack normals — recovers dropped Baxter/Gilroy towers & fixes Anoka Linear Drone bug), `Section::SkyDome` (`Sky 4`), `Section::WaterSurfaces`, `Section::EffectEmitters`, `Section::FoliageInstances`. Delete ~55 runtime `.tex` heuristics `H1–H16`. | **G1, G2** across all 14 cooked `.eodtrack` v9 maps; zero `.tex` string heuristics; crisp MikkTSpace + triplanar `PASS_TRACK` relief |
| **Phase B2 — Vehicle `.eodcar` / `Bone.mvl` SSBO & Retiring `vif_mesh.cpp` (Single Agent)** | Cook `Bone.mvl` dent-bone tables + per-vertex `[bone0,bone1,w0,w1]` + LOD thresholds into `.eodcar` and props/debris/fonts into `shared.eodpak`; bind `.eodcar` GPU buffers directly at runtime with live `car+0x4B8` SSBO upload; retire runtime `vif_mesh.cpp` & all 3 raw `g_ram` peeks. | **G1, G2, G10** across all 37 cars + 12-car derby denting soak |
| **Phase C — Aimed Stadium Floodlights, Volumetric Cones, Cabins, Cockpits & Lit SSR (Single Agent + MCP Hooks)** | Perspective spotlight shadow frustums (4 nearest towers) + all 16 `stadium_spots` active from v9 `LightEmitters`; depth-clamped 3D cone frustum volumetric scattering + 15–40 linear HDR bulb racks (`ma-lite3`, `in-lite`, carnival rides); move `f_00219608` sirens pre-resolve; forward PBR+CSM+AgX pass for `Low0` cockpit (`0x219C48`); cabin `sky_vis` gating & per-vehicle `CarBoxAO` bounds for `Low1` interiors; upgrade SSR to sample `hdr_prev` + per-material `Texture2DArray` micro-detail/POM. Add `lights.floodlights`, `cam.cabin`, `env.indoor_probe` MCP hooks. | **G4, G5, G8, G9, G10** across all 6 night tracks + Welch + School Bus cabin |
| **Phase D — Dedicated PBR Water (Lit SSR First) & Thin-Surface SSS (Single Agent + MCP Hook)** | Dedicated `PASS_WATER` pass across all 5 real water tracks (`AFTON`, `ANOKA`, `EAGAN`, `MANKATO`, `WELCH`): dual-scroll normal ripples, Schlick Fresnel, Phase C lit `hdr_prev` SSR + 4K HDRI fallback (evaluate before adding any planar RT!), Beer-Lambert depth absorption, animated underwater caustics, shoreline + `WaterSimulate` splash foam. Port foliage/haybale/cloth wrap-SSS & night sign Fresnel rim. Add `water.inspect` MCP hook. | **G6** across all 5 water tracks + 0 false positives on HomeBase/Kenyon |
| **Phase E — Native GPU Compute Gameplay FX (Zero PS2 Sprites, Single Agent + MCP Hooks)** | Fix `e1d7736`'s `(0,0,0)` world-origin bug with unified Plume GPU compute particle engine lit per-particle against CSM, 4-tower floodlights, Henyey-Greenstein scatter, and **32 simulation-driven dynamic local lights** (`ObjectFireMan` 32 barrels + 4 haybales, `ExhaustTorchMan`, `hle_0017DA58` chicken blasts, `WobFxLight`, `CarObject`/`WheelSet`/`EfxCarData`, `CarApplySolvedContact`). Suppress only PS2 sprite renderers while keeping 100% deterministic EE sim. Add `fx.chicken`, `fx.fire_prop`, `physics.collide` MCP hooks. | **G1, G4, G7, G8** (`>= 60 FPS` during 12-car pileups + chicken blasts + barrel fires, zero PS2 sprites) |
| **Phase F — Asset Remaster Rollout (3-Way Parallel + 20-Asset Nano Banana Pilot Gate)** | **F1 (CC0 Tiling, 1,420 rows):** Add missing CC0 scans (`brick`, `rock`, `mud`, `sand`, `gravel`, `water`) & cook all 1,420 tiling rows into v9 BC7/BC5.&lt;br>**F2 (Nano Banana Pilot → Rollout, 1,363 rows):** Pilot **~20 assets first** (6 Anoka 4K skylines + window masks, 1–2 hero car liveries + R/M & light masks, sample sponsor billboards) → verify UV lock & text legibility → scale to all 573 car liveries & remaining bespoke rows.&lt;br>**F3 (3D Mesh Replacements, 207 rows):** Swap 79 trees + 57 shrubs/reeds + 7 static flame cards + 4 grass cutouts (+ 60 crowd cards) via cooker `assets/remaster_meshes/`. | 100% of 3,961 entries upgraded with zero UV drift & lean BC7/BC5 footprint |
| **Phase G — Full 14-Map Adversarial MCP Suite & Creation Kit Parity** | Run automated 14-map verification across **G1–G10** with `ShadowLabStats`/`hud_trace`/HDR histogram assertions; expose v9 cooker writer cleanly to `world_editor/` / Creation Kit; hook `MoviePlay (0x3670C8)` to native host video. | **100% PASS on G1–G10 across all 14 retail maps** |
