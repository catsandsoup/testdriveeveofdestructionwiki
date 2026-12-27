---
id: "BINARY_FORMATS"
title: "Retail, Cooked & Remaster Binary Formats"
tags: ["extracted-from-code", "file-formats", "retail"]
---

# Retail, Cooked & Remaster Binary Formats

Authoritative binary format reference extracted from `src/cooker/retail_formats.h`, `src/assets/cooked_format.h`, `tools/formats/*.py` (`eod-recomp`), and `tools/pbr_pack_fast.cpp` (`eod-recomp-shadows`).

## 1. Retail Disc Containers & Assets (`SLUS_209.10`)

Parsed natively by `eod_cooker` (`src/cooker/`) with zero runtime PS2 archive overhead after cooking:

| Format / Tag | Source Module | Purpose & Key Structure |
| :--- | :--- | :--- |
| **`0TSR` Archive (v6)** (`.RES`, `.CAR`, `.TRK`) | `src/cooker/archive.cpp` | Track, car, and shared resource containers. Directory stores per-member FourCC, version, relative offset (from `dir_offset`), size, and MSB-first CRC32 (poly `0x04C11DB7`). |
| **`GRAF` / `4SPS` / `MODL`** | `src/cooker/geometry.cpp`, `tools/modl.py`, `tools/vif_mesh.py` | Scene graph (`GRAF`), mesh parts (`4SPS`), model containers (`MODL`), and PS2 VIF `0x2E0` vertex/strip streams including parallel 2-bone `DentBinding` deformation weights. |
| **`.tex` / `.tm0` Textures** | `src/cooker/textures.cpp`, `tools/tex.py` | Indexed 4-bit/8-bit CLUT palettes and direct-color textures with PS2 swizzle layouts. |
| **`SCOL` / `SOBL` / `BPPT`** | `src/cooker/formats.cpp`, `tools/world_collision.py` | Static collision mesh triangles (`SCOL`), barrier line segments (`SOBL`), and bounding/partition planes (`BPPT`). |
| **`ILIN` (`.ild`)** | `src/cooker/formats.cpp`, `tools/formats/ilin.py` | Track racing lines, side lines, and Battle navigation routes (60-byte waypoint nodes). |
| **`VALT` (`.val`)** | `src/cooker/formats.cpp`, `tools/formats/valt_schema.py` | Nested key/value text tables with section inheritance; case-insensitive lookup via `0x00135C80`. |
| **`IMAG` / `LAYT` / `LANG` / `SETU`** | `tools/formats/` | Retail menu images (`IMAG`), UI layouts (`LAYT`), localization tables (`LANG`), and garage setup presets (`SETU`, unused by retail `SLUS_209.10`). |

Decoded C++ reader structs in `src/cooker/retail_formats.h`: `ArchiveEntry`, `MeshVertex`, `DentBinding`, `DecodedPart`, `DecodedMarker`, `DecodedModel`, `SceneLeaf`, `DecodedScene`, `DecodedTexture`, `GroundTri`, `GroundMesh`, `SolidRecord`, `TerrainBspPlane`, `RouteNodeRaw`, `RouteLineRaw`, `KeyValueSection`.

## 2. Native Cooked Asset Format (`EODCOOK` / `EODMANI`)

- **Current Schema Version:** `kAssetSchemaVersion = 9` (EOD_ASSET_SCHEMA_VERSION (v7: coplanar surface layers, v8: feet of leaning walls, v9: subtype 33 Facing Test signs))
- **Alignment:** `kSectionAlign = 128` bytes (arm64 cache-line pair; divisible by x86-64 64-byte cache line).
- **File Magic:** `EODCOOK\0` (`FileHeader` = 128 bytes) and `EODMANI\0` (manifest).
- **File Kinds:** `TRCK` (`cooked/tracks/<NAME>.eodtrack`), `CAR ` (`cooked/cars/<NAME>.eodcar`), `PAK ` (`cooked/shared.eodpak`).
- **Design Contract:** Every section payload is a flat, 128-byte-aligned SoA array readable directly via `mmap` with zero decode. Little-endian only; all strings live in `Section::Strings` as NUL-terminated byte offsets (`0` = empty string). Texture format tags: `RGBA8 = 1`, `BC7 = 2`, `ASTC4x4 = 3`.

### Cooked Sections (`eod::assets::Section`)

| Section | Payload & Layout |
| :--- | :--- |
| `Strings` | char[] |
| `Vertices` | Vertex[]           Plume stride (native::scene::Vertex, 28 B) |
| `Indices` | uint32_t[]         relative to MeshPart::base_vertex |
| `MeshParts` | MeshPart[]         opaque/cutout first, blend last within each model |
| `Models` | Model[] |
| `Materials` | Material[] |
| `Textures` | TextureDesc[] |
| `TexelData` | uint8_t[]          mip chains, each level kSectionAlign-aligned |
| `ObjWorldMatrices` | float[16][]        hot SoA, column-major, one per object |
| `ObjPositions` | float[3][]         hot |
| `ObjRotHpr` | float[3][]         hot, degrees (heading, pitch, roll) |
| `ObjScales` | float[3][]         hot |
| `ObjWorldAabbs` | Aabb[]             hot |
| `ObjModelIds` | uint32_t[]         hot, index into Models |
| `ObjVisibilityMasks` | uint32_t[]         hot, bit i = visible in EventTemplate i (all-ones = always) |
| `ObjGroupIds` | uint32_t[]         hot, index into CompoundGroups or kInvalid |
| `ObjCold` | ObjectCold[]       cold |
| `CompoundGroups` | CompoundGroup[]    precomputed ramp+cap, fence/LOD twins, building+shadow |
| `GroupMembers` | uint32_t[]         object indices, ranges owned by CompoundGroup |
| `EventTemplates` | EventTemplate[] |
| `CollisionTris` | CollisionTri[]     SCOL ground/wall triangles, world space |
| `Barriers` | Barrier[]          SOBL segments |
| `BpptPlanes` | BpptPlane[] |
| `SpatialGrid` | GridHeader then uint32_t cell_start[cells_x*cells_z+1] |
| `GridItems` | GridItem[]         ranges referenced by SpatialGrid cell_start |
| `BvhNodes` | BvhNode[]          over CollisionTris, root at 0 |
| `BvhTriIndices` | uint32_t[]         leaf ranges into CollisionTris |
| `RouteLines` | RouteLine[]        ILIN lines (track.ild, side lines, battle lines) |
| `RouteNodes` | RouteNode[] |
| `RouteLinks` | uint32_t[]         next-node adjacency ranges owned by RouteNode |
| `Markers` | Marker[]           spawns, race grid, respawns, practice starts |
| `CarParams` | raw DATA/CAR tuning bytes (eodcar only), copied verbatim |

## 3. Hardware BC7 PBR Texture Container (`EODHTX2`)

Defined in `eod-recomp-shadows/tools/pbr_pack_fast.cpp` (branch `pbr-layer2a`, Phase 4A+):

- **Magic & Header (16 bytes):** `{'E','O','D','H','T','X','2', 1}` followed by little-endian `uint16 width` (bytes 8..9), `uint16 height` (bytes 10..11), `uint8 mip_count` (byte 12), reserved zero padding (bytes 13..15).
- **Payload:** Contiguous BC7 4×4 blocks (16 bytes per block, `ceil(lw/4) * ceil(lh/4) * 16` bytes per mip level) from mip 0 down to `mip_count - 1`.
- **Compression:** Multi-threaded `bc7enc` (`m_max_partitions = 16`, perceptual weights for albedo/emissive, linear weights for normal/ORM maps), delivering ~4× smaller disk and VRAM footprint with native GPU decompression on Apple Silicon Metal, Windows D3D12/Vulkan, and Linux Vulkan.

## 4. Python Format Module Notes (`tools/formats/`)

### `tools/formats/generic.py`

```text
Fallback view for types without a decoder: named unknown blocks, embedded text.
```

### `tools/formats/ilin.py`

```text
ILIN: racing lines (`.ild`) and ghost lap lines (`.ili`).

Contract: docs/FORMAT_VIEW_CONTRACT.md. Layout notes: docs/ILIN_RACING_LINES.md.
The node layout is the one tools/trk.py (decompile_ild) and
tools/world_export.py (racing_line) already read: 48-byte header, a pointer
fix-up table, then 60-byte nodes with the position in X/Z at +0/+4. This module
labels every byte of that layout; it does not introduce a second parser.
```

### `tools/formats/imag.py`

```text
IMAG: interface raster images (`*.img`): buttons, icons, HUD dials, backdrops.

Contract: docs/FORMAT_VIEW_CONTRACT.md. Layout and loader trace: docs/IMAG_INTERFACE_IMAGES.md.

File layout (little endian):

    0x00  u32       width in pixels (the loader panics above 512)
    0x04  u32       height in pixels (same limit)
    0x08  u32       frame count N
    0x0C  u32       pixel layout, 4 in every retail file
    0x10  u8        storage kind, 1 = 8-bit indexed in every retail file
          3 bytes   flags 0xE4 0x40 0x00, not read by the game
    0x14  u32       bytes after the 64-byte header (frames only)
    0x18  u32       build address; the loader overwrites it with the frame table address
    0x1C  u32       build address; the loader overwrites it with the frame table end
    0x20  N x u32   frame offsets from the start of the file (the loader adds the load address)
    ...   header padding up to the first frame (a copy of the offsets, 256 x N, build bytes)
    per frame: 256 x RGBA palette (1,024 bytes, already in GS order, alpha 0xFF opaque)
               width x height index bytes, row-major, top row first

Loader: ImageLoad 0x00349078 / 0x0034A0F8 (ResourceGet type 'IMAG') -> relocation
0x00349C18 -> upload 0x00349CA8, which for kind 1 calls 0x00350210 (palette copy + CT8 upload).
```

### `tools/formats/lang.py`

```text
LANG: the game's text table (`*.lng`), one entry per on-screen string.

Contract: docs/FORMAT_VIEW_CONTRACT.md. Layout and loader trace: docs/LANG_GAME_TEXT.md.

File layout (little endian):

    0x00  char[8]   language name ("English"), not read by the game
    0x08  u32       build version 0x7E4 (2020)
    0x0C  12 x u32  build-time object bookkeeping (pointers from the tool that wrote
                    the file); the game never reads them
    0x40  u32       entry count N
    0x44  N x (u32 key offset, u32 text offset)   offsets from the start of the file
    ...   string pool: 2N NUL-terminated Latin-1 strings, packed with no gaps

The game copies the whole file into memory, adds the load address to every offset
(LangLoad, 0x001342A8) and finds a string by a case-insensitive linear search of the
key column (0x001347D0, 0x00134620). Entry order is therefore not significant to the
game; it is kept exactly as shipped.
```

### `tools/formats/layt.py`

```text
LAYT: menu screen layouts (`*.lyt`): the widget tree of one menu, dialog or HUD overlay.

Contract: docs/FORMAT_VIEW_CONTRACT.md. Layout and loader trace: docs/LAYT_MENU_LAYOUTS.md.

File layout (little endian). The loader keeps the file in memory and walks it in place:

    0x00  u32        flag, 1 in 19 retail layouts, not read by the layout loader
    0x04  char[32]   window background: a `.img` picture, "dialog" (stock frame) or empty
    0x24  u8         1 = also build the shared `back.lyt` widgets
    0x25  u8         1 = play the camera track named at 0x28
    0x26  2 bytes    padding
    0x28  char[60]   camera track name ("main", "buycar", ...) or empty
    0x64  u32        build address; the loader replaces it with the address of the first widget
    0x68  widgets, 0x134 (308) bytes each, ending at the first record whose kind is 0
          the final record (the end marker) is a copy of build-tool scratch memory

Widget record (offsets inside the 0x134 bytes):

    0x00  u32  kind                      0x1C f32  text size (text kinds only)
    0x04  u32  style                     0x20 char[32] first string  (name / font)
    0x08  i32  x                         0x40 char[68] second string (text / picture)
    0x0C  i32  y                         0x84 u32  text effect
    0x10  i32  depth                     0x88 i32  page group
    0x14  i32  width                     0x8C u32  cue
    0x18  i32  height                    0x90..0xB7 colours and options, 0xB8..0x133 build defaults

Loader: LayoutLoad 0x00270F10 (ResourceGet type 'LAYT', version 5), MenuRun set-up 0x00270430,
one widget per record in 0x0026D5E8 (jump table 0x004101B0 on the kind), registration 0x0027E418.
```

### `tools/formats/setu.py`

```text
SETU: car setup sheets (`*.gar`, 196 bytes), from the game's NASCAR-derived engine.

Contract: docs/FORMAT_VIEW_CONTRACT.md. Evidence and per-mode file list:
docs/SETU_CAR_SETUP.md.

The payload is 49 little-endian float32 values with no header: the type code SETU
exists only in the archive directory entry, never in the 196 bytes. Most values
are 0-1 slider positions across the setup ranges every stock car declares in its
physics.val ([Front]/[Rear] rate, bump, rebound, camber, toe, sway; [Chassis]
wheel_lock, rspoiler_angle). Tyre pressures, gear ratios, final drive and fuel
are stored directly.

The retail executable (SLUS_209.10) never loads these files: no code requests
type SETU (ResourceGet 0x00132638 / 0x00130D90 and ResourceGetStream 0x001323E8
are always passed a literal or table type, none of them SETU), no ".gar" name or
name hash exists in the executable, and its car physics (0x00185470) reads a
reduced physics.val key set without any of the setup range keys. Field meanings
below therefore come from data patterns, not from a loader; confidence says so.
```

### `tools/formats/valt_schema.py`

```text
Human-readable schema for every VALT table on the disc.

A VALT table is nested text: sections (named, sometimes with a parent) that
hold key/value pairs. Keys are looked up by name in SLUS_209.10. This module
gives each table, section and key a label, group, unit, valid range, a plain
explanation of the in-game effect, editability and confidence, plus the game
code that reads it. Reference: docs/VALT_TABLES.md.

    describe_table(archive, member, table) -> {title, summary, family, sections, fields}
    describe_field(member, section, key)   -> spec dict

Rule data lives in valt_schema_rules.py; observed retail ranges and the
executable cross-reference live in valt_schema_data.json (rebuilt by
`python3 tools/formats/valt_schema.py build DISC OUT.json`).
```

### `tools/formats/valt_schema_rules.py`

```text
Rule data for valt_schema.py: family descriptions and one rule per key pattern.

Rule line:  family | section | key | label | group | unit | explanation | options
family, section, key are regular expressions (full match, case-insensitive); `#` matches a
number and `*` matches anything. Options: conf=high|medium|low  used=1|0|?  min=  max=  edit=0
ev=free text (no pipes). First matching rule wins, so specific rules come before general ones.
Confidence: high = the reader was traced and the effect is documented; medium = the reader was
traced or the effect is clear from the value pattern; low = inferred from the name only.
```
