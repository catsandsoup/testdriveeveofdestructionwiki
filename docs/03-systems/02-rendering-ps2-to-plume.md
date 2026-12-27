---
id: "02-rendering-ps2-to-plume"
title: "Rendering: Legacy PS2 GS/VU to Native Plume Classic (`main`)"
sidebar_position: 2
description: "How `eod-recomp` (`main`) intercepts the PlayStation 2's Emotion Engine draw queue, bypasses VIF1/VU1 microprogram execution completely, and renders the full world natively at up to 5K with Plume (Vulkan 1.3 / D3D12 / Me"
tags: ["authored-code-verified", "systems"]
---

# Rendering: Legacy PS2 GS/VU to Native Plume Classic (`main`)

> **What this page is:** How `eod-recomp` (`main`) intercepts the PlayStation 2's Emotion Engine draw queue, bypasses VIF1/VU1 microprogram execution completely, and renders the full world natively at up to 5K with Plume (Vulkan 1.3 / D3D12 / Metal).
> **Applies to:** `eod-recomp` (`main` — Native Plume Classic).
> **Primary source files:** `runtime/render/native_renderer.{h,cpp}`, `runtime/render/scene_tap.{h,cpp}`, `runtime/render/plume_scene.{h,cpp}`, `runtime/render/plume_device.{h,cpp}`, `runtime/render/world_visibility.h`, `runtime/render/native_scene_types.h`, `src/render_queue.cpp`, `src/native_world.cpp`.
> **Prerequisites:** [Core Engine, Memory & Cooker](01-core-memory-and-cooker.md).

## How the PS2 Pipeline Is Bypassed & Replaced

```text
  [Legacy PS2 Path — being deleted]              [Native Plume Classic Path (main)]
  EE builds DMA chain                            EE thread (src/render_queue.cpp, 0x34AF98)
     |                                              |-> scene_tap::object(batch, matrix, material, tex, layer)
     v                                              |-> native::ee_object(batch) decodes & caches mesh once
  DMAC -> VIF1 UNPACK ----------------------------> DMAC REF hook: native::dma_batch_ref(tag, addr, qwc)
     | (skipped when bypassed!)                     |  returns true -> SKIPS VIF1 UNPACK & VU1 completely!
     v                                              v
  VU1 microprograms (0x2E0, 0x318)               Plume Render Thread (runtime/render/plume_scene.cpp)
     |                                              |-> 28-byte native::scene::Vertex batches (<600 draws/f)
     v                                              |-> SIMD frustum cull (NEON/SSE2, world_visibility.h)
  GIF PATH1/2/3 -> GS packet replay                 |-> Vulkan 1.3 / D3D12 / Metal native swapchain (up to 5K)
  (runtime/gs/ — HUD/transitional only)             +-> Widescreen/5K HUD anchoring (src/hle_hud.cpp)
```

## 1. Per-Frame Scene Capture (`runtime/render/scene_tap.h`)

As the decompiled draw queue (`src/render_queue.cpp`) flushes objects in authentic game order, `scene_tap` captures exact camera and object state directly from EE memory—never guessed from VU1 registers:

```cpp
// runtime/render/scene_tap.h
struct Object {
    uint32_t batch;            // guest mesh key (static VIF data at +0x38)
    uint32_t matrix_packet;    // guest matrix packet (0 = identity)
    uint32_t material_packet;  // guest material packet (0xFFFFFFFF = none)
    int32_t texture_key;       // texture slot in *(0x4D2D30), -1 = none
    int32_t layer;             // flush layer (0..9, -1 = immediate)
    uint32_t clip;             // frustum partial-clip flag
    float model[12];           // row-major 3x4 transform (matrix packet +0x10)
    float colour_a[4];         // TOPS+4 rgb * 128/255
    float colour_b[4];         // TOPS+5 rgb * 128/255, w = shadow size
    float light[4];            // TOPS+6 light direction xyz, w = -*(0x3DD648)
    uint64_t livery_id = 0;    // live Paint Shop / online Plume texture id (0 = retail)
};
```

Camera view state (`scene_tap::View`) captures split-screen viewport index (`0x3D1A78`), rotation (`0x3E57A8`), translation (`0x3E57CC`), viewport rect (`0x4D7C20..2C`), `near_z`/`far_z` (`0x4D7C10`/`14`), `fov_scale` (`0x4D7C1C`), and `aspect` (`0x3DD658`).

## 2. 28-Byte Native Vertex Layout & Budget (`native_scene_types.h`, `plume_budget.h`)

```cpp
// runtime/render/native_scene_types.h
struct Vertex {
    float p[3];     // model/world position
    float uv[2];    // GS-convention UVs
    int8_t n[4];    // byte - 128 normal; n[3] = 1 when normal present
    uint8_t c[4];   // vertex colour (0x80 = 1.0)
};
static_assert(sizeof(Vertex) == 28, "vertex layout");
```

- **Target budget:** `<600` draws/frame and `<35%` CPU busy (profiled with Tracy via `runtime/core/eod_tracy.h`).
- **Full-world resident VRAM:** Modern baseline (8 GB VRAM) holds the entire active track, every vehicle, prop, and texture at full resolution—legacy PS2 cell culling, PVS splits, distance pop-in, and VRAM paging are eliminated.
- **SIMD Frustum Culling (`runtime/render/world_visibility.h`):** Uses `ARM NEON` on Apple Silicon and `SSE2` on x86-64 while honoring PS2 VU FMAC saturation semantics (`ee_fspecial` / `ee_fclamp`).
- **Viewport Clears (`SceneClearTarget`):** Handles `ColorAndDepth`, `Depth`, `Bootstrap`, `RectColorDepth`, `RectDepth`, and `ViewDepth` (per-viewport split-screen depth reset before 1st-person cockpit draw).
- **Widescreen, 5K & Uncapped Pacing:** Native OS resolution detection with live restart-free switching, live FOV scaling (`detail_fov_policy.h`) with zero HUD/minimap drift (`hle_hud.cpp`), and deterministic frame pacing (`runtime/core/frame_pacing.h`).

## File Ownership Map

| File | Responsibility | Key Symbols |
| :--- | :--- | :--- |
| `runtime/render/native_renderer.{h,cpp}` | EE/VIF1/Plume render bridge & DMA bypass | `ee_object`, `dma_batch_ref`, `SceneClearTarget` |
| `runtime/render/scene_tap.{h,cpp}` | Per-view camera and draw-queue object recorder | `scene_tap::Object`, `scene_tap::View`, `Frame` |
| `runtime/render/plume_device.{h,cpp}` | Plume Vulkan 1.3 / D3D12 / Metal device & swapchain | `plume_device` |
| `runtime/render/plume_scene.{h,cpp}` | Batched scene pipelines & shader submission | `plume_scene`, `native_shaders.hlsl` |
| `runtime/render/world_visibility.h` | NEON/SSE2 frustum culling with PS2 float parity | `world_visibility::Frustum`, `clip()` |
| `src/render_queue.cpp` | Decompiled draw-queue flush (`0x34AF98`) | `RenderQueueBeginFrame` (`0x34C9C0`) |
| `src/native_world.cpp` | Track static/world leaf submission into Plume | World leaves, water, sky hooks |

## Next Steps

- **Continue Track 3 →** [Rendering: Next-Gen PBR, HDR & Shadows (`pbr-layer2a`)](03-rendering-pbr-and-shadows.md)
- **Full `runtime/render/` file directory →** [`runtime/` File Directory](../05-reference/02-runtime-file-directory.md)
