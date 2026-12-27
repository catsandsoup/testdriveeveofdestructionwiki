---
id: "02-eodcook-native-assets"
title: "Proprietary Format: `EODCOOK` v9 / `EODMANI` Native Cooked Assets"
sidebar_position: 2
description: "Exact binary contract shared between `eod_cooker` (writer) and `eod_core` (zero-decode `mmap` reader) for `.eodtrack`, `.eodcar`, `.eodpak`, and `manifest.bin`."
tags: ["authored-code-verified", "formats"]
---

# Proprietary Format: `EODCOOK` v9 / `EODMANI` Native Cooked Assets

> **What this page is:** Exact binary contract shared between `eod_cooker` (writer) and `eod_core` (zero-decode `mmap` reader) for `.eodtrack`, `.eodcar`, `.eodpak`, and `manifest.bin`.
> **Applies to:** `eod-recomp` (`main`) & `eod-recomp-shadows` (`pbr-layer2a`).
> **Primary source files:** `src/assets/cooked_format.h`, `src/cooker/cook.cpp`, `src/core/track_world.h`.

## Overview & Design Guarantees

- **Output files:** `cooked/manifest.bin` (`EODMANI\0`), `cooked/tracks/<NAME>.eodtrack`, `cooked/cars/<NAME>.eodcar`, `cooked/shared.eodpak`.
- **Current schema:** `kAssetSchemaVersion = 9` (`v7` coplanar surface layers; `v8` feet of leaning walls; `v9` subtype 33 Facing Test signs).
- **Zero-decode `mmap` contract:** Little-endian only. Every section payload starts at an absolute file offset aligned to **`kSectionAlign = 128` bytes** (arm64 cache-line pair, divisible by x86-64 64-byte cache line) and holds a flat array of `count` elements of `stride` bytes.
- **String table:** All strings live in `Section::Strings` (NUL-terminated; offset `0` is always the empty string `""`, because byte `0` is `\0`).

## 1. `FileHeader` Layout (Exactly 128 Bytes)

```cpp
// src/assets/cooked_format.h
inline constexpr uint32_t kAssetSchemaVersion = 9;
inline constexpr uint32_t kSectionAlign = 128;
inline constexpr char kFileMagic[8]     = {'E','O','D','C','O','O','K','\0'};
inline constexpr char kManifestMagic[8] = {'E','O','D','M','A','N','I','\0'};
inline constexpr uint32_t kInvalid      = 0xFFFFFFFFu;

enum class FileKind  : uint32_t { Track = 'KCRT', Car = ' RAC', SharedPak = ' KAP' }; // little-endian FourCC
enum class TexFormat : uint32_t { RGBA8 = 1, BC7 = 2, ASTC4x4 = 3 };

struct alignas(kSectionAlign) FileHeader {
    char     magic[8];          // "EODCOOK\0"
    uint32_t schema_version;    // kAssetSchemaVersion (9)
    FileKind kind;              // 'TRCK', 'CAR ', or 'PAK '
    uint32_t section_count;     // number of SectionEntry records immediately following
    uint32_t header_bytes;      // sizeof(FileHeader) + section_count * sizeof(SectionEntry), 128B-aligned
    uint64_t file_bytes;        // total file size (truncation guard)
    uint8_t  source_sha256[32]; // SHA-256 of retail source file(s)
    char     name[32];          // e.g. "ANOKA" (NUL-padded)
    uint32_t flags;             // reserved (0)
    uint32_t reserved[3];
};
static_assert(sizeof(FileHeader) == 128);
```

## 2. All 29 `eod::assets::Section` Payloads (SoA Layout)

| Enum ID | Section | Element Type / Layout |
| :---: | :--- | :--- |
| `1` | `Strings` | `char[]` NUL-terminated string table (`0` = empty string) |
| `2` | `Vertices` | `Vertex[]` (`native::scene::Vertex`, 28 bytes/vertex) |
| `3` | `Indices` | `uint32_t[]` relative to `MeshPart::base_vertex` |
| `4` | `MeshParts` | `MeshPart[]` (opaque/cutout sorted first, alpha-blend last per model) |
| `5` | `Models` | `Model[]` |
| `6` | `Materials` | `Material[]` |
| `7` | `Textures` | `TextureDesc[]` |
| `8` | `TexelData` | `uint8_t[]` mip chains, each mip level 128-byte aligned |
| `9` | `ObjWorldMatrices` | `float[16][]` hot SoA column-major transform per world object |
| `10` | `ObjPositions` | `float[3][]` hot world positions |
| `11` | `ObjRotHpr` | `float[3][]` hot degrees (heading, pitch, roll) |
| `12` | `ObjScales` | `float[3][]` hot scales |
| `13` | `ObjWorldAabbs` | `Aabb[]` hot axis-aligned bounding boxes |
| `14` | `ObjModelIds` | `uint32_t[]` index into `Models` |
| `15` | `ObjVisibilityMasks` | `uint32_t[]` bit `i` = visible in `EventTemplate i` (`0xFFFFFFFF` = always) |
| `16` | `ObjGroupIds` | `uint32_t[]` index into `CompoundGroups` or `kInvalid` |
| `17` | `ObjCold` | `ObjectCold[]` cold metadata (names, flags) |
| `18` | `CompoundGroups` | `CompoundGroup[]` precomputed ramp+cap, fence/LOD twins, building+shadow |
| `19` | `GroupMembers` | `uint32_t[]` object index ranges owned by `CompoundGroup` |
| `20` | `EventTemplates` | `EventTemplate[]` per-track event visibility & route bindings |
| `21` | `CollisionTris` | `CollisionTri[]` world-space `SCOL` ground & wall triangles |
| `22` | `Barriers` | `Barrier[]` `SOBL` solid segments |
| `23` | `BpptPlanes` | `BpptPlane[]` optional-terrain BSP split planes |
| `24` | `SpatialGrid` | `GridHeader` followed by CSR `uint32_t cell_start[cells_x * cells_z + 1]` |
| `25` | `GridItems` | `GridItem[]` payload ranges referenced by `SpatialGrid` |
| `26` | `BvhNodes` | `BvhNode[]` BVH over `CollisionTris` (root at index `0`) |
| `27` | `BvhTriIndices` | `uint32_t[]` leaf triangle ranges into `CollisionTris` |
| `28` | `RouteLines` | `RouteLine[]` `ILIN` routes (`track.ild`, side lines, battle lines) |
| `29` | `RouteNodes` | `RouteNode[]` 60-byte waypoint nodes |

## Next Steps

- **Continue Track 4 →** [Models (`MODL` v9), `4SPS`, VIF & `Bone.mvl`](03-models-vif-and-bones.md)
- **How `eod_core` mmaps these sections →** [Core Engine, Memory & Cooker](../03-systems/01-core-memory-and-cooker.md)
