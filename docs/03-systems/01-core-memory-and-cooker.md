---
id: "01-core-memory-and-cooker"
title: "Core Engine, Memory Arenas & Offline Cooker (`src/core/` & `src/cooker/`)"
sidebar_position: 1
description: "How the pure C++20 native engine foundation (`eod_core`) and parallel offline asset cooker (`eod_cooker`) replace legacy Python tooling and PS2 runtime archive decoding with zero-decode `mmap` Struct-of-Arrays (SoA) data"
tags: ["authored-code-verified", "systems"]
---

# Core Engine, Memory Arenas & Offline Cooker (`src/core/` & `src/cooker/`)

> **What this page is:** How the pure C++20 native engine foundation (`eod_core`) and parallel offline asset cooker (`eod_cooker`) replace legacy Python tooling and PS2 runtime archive decoding with zero-decode `mmap` Struct-of-Arrays (SoA) data.
> **Applies to:** `eod-recomp` (`main`) & `eod-recomp-shadows` (`pbr-layer2a`).
> **Primary source files:** `src/core/{arena,engine,jobs,spatial,track_world}.{h,cpp}`, `src/cooker/{cook,archive,geometry,textures,formats,surface_check,retail_writer}.{h,cpp}`, `src/assets/cooked_format.h`.
> **Prerequisites:** [Architecture Walkthrough](../01-start-here/02-architecture-walkthrough.md).

## How It Works

```text
  [Retail Disc .TRK / .CAR / .RES]
                 |
                 v   (1 worker job per archive, parallel texture batching)
      eod_cooker (src/cooker/cook.cpp)
      - archive.cpp:  0TSR v6 + CRC32 (0x04C11DB7)
      - geometry.cpp: GRAF/4SPS/MODL + VIF 0x2E0 DentBinding
      - textures.cpp: 4/8-bit CLUT unswizzle -> RGBA8 mip chains
      - formats.cpp:  SCOL/SOBL/BPPT collision + ILIN splines + VALT
      - surface_check.cpp: coplanar layers (v7), leaning wall feet (v8), subtype 33 signs (v9)
                 |
                 v   (single atomic writer thread -> staging -> atomic swap)
      cooked/{manifest.bin, shared.eodpak, tracks/*.eodtrack, cars/*.eodcar}
      (EODCOOK v9: 128-byte aligned SoA sections, zero decode)
                 |
                 v   (platform::MappedFile mmap)
      eod_core (src/core/track_world.cpp + spatial.cpp + arena.cpp)
      - Zero heap allocations on hot paths (FrameArena scratch spans)
      - CSR uniform XZ spatial grid (16m cells) + BVH ray/ground queries
```

## 1. Zero-Heap Memory & Job System (`src/core/`)

- **`Arena` & `FrameArena` (`src/core/arena.{h,cpp}`):** Linear bump allocators used by spatial queries (`XzGrid`, BVH traversal, editor overlap checks) so per-frame hot paths allocate zero heap blocks.
- **`Jobs` (`src/core/jobs.{h,cpp}`):** Lightweight C++20 thread pool powering parallel cooking, texture packing, and NASCAR series conversion (`ParallelFor`).
- **`TrackWorld` (`src/core/track_world.{h,cpp}`):** Opens cooked `.eodtrack` files via `platform::MappedFile`, validates the 128-byte `FileHeader`, file size, and section bounds once at mount, and exposes typed `std::span<const T>` views straight into mapped pages with `prefetch(Section)` hints.
- **`XzGrid` Spatial Index (`src/core/spatial.{h,cpp}`):** Compressed Sparse Row (CSR) uniform XZ grid (`cell_size = 16.0f`, `kMaxCellsPerItem = 64`; oversized footprints sit in `always` tested on every query):

```cpp
// Zero-heap candidate query over a cooked or dynamic XzGrid (src/core/spatial.h)
grid.for_each_candidate(x0, z0, x1, z1, [&](const eod::assets::GridItem &item) {
    // Visits `always` overflow items + clamped cell range [ix0..ix1, iz0..iz1]
});
```

## 2. Parallel Offline Cooker (`src/cooker/`)

- **Shared retail archives cooked into `cooked/shared.eodpak`:** `HOBBYSET.RES`, `RACE.RES`, `PART.RES`, `COMMON.RES`, `GENESIS.RES`.
- **Automatic schema invalidation:** `kAssetSchemaVersion = 9` (`src/assets/cooked_format.h`). Whenever any cooked struct or layout changes, bumping `kAssetSchemaVersion` triggers an automatic clean re-cook into a staging folder followed by an atomic swap of `cooked/`.
- **Platform-native SHA-256 (`src/cooker/cook.cpp`):** Uses CommonCrypto on macOS, BCrypt on Windows, and OpenSSL EVP on Linux to embed `source_sha256[32]` inside every cooked `FileHeader` for cache validation.

## File Ownership Map

| File | Responsibility | Key Symbols |
| :--- | :--- | :--- |
| `src/assets/cooked_format.h` | Shared binary contract between `eod_cooker` and `eod_core` | `FileHeader`, `Section`, `TexFormat`, `kAssetSchemaVersion = 9` |
| `src/core/arena.{h,cpp}` | Bump & per-frame scratch allocators | `Arena`, `FrameArena` |
| `src/core/spatial.{h,cpp}` | CSR XZ grid, BVH ray/ground queries, overlap checks | `XzGrid`, `build_xz_grid`, `view_cooked_grid` |
| `src/core/track_world.{h,cpp}` | Zero-decode `mmap` cooked track loader | `TrackWorld`, `prefetch()` |
| `src/cooker/cook.cpp` | Multi-threaded cook orchestrator & atomic writer | `kSharedRes[]`, `Sha256` |
| `src/cooker/surface_check.{h,cpp}` | Coplanar layer, leaning-wall foot & sign validation | `surface_check` |

## Next Steps

- **Continue Track 3 →** [Rendering: PS2 GS/VU to Native Plume Classic](02-rendering-ps2-to-plume.md)
- **Exact byte layout of `.eodtrack`/`.eodcar` →** [EODCOOK v9 Native Asset Format](../04-formats/02-eodcook-native-assets.md)
