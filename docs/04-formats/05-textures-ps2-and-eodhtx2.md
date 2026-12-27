---
id: "05-textures-ps2-and-eodhtx2"
title: "Proprietary Format: PS2 `.tex`/`.tm0`, `IMAG`, `PIC8` & `EODHTX2` BC7"
sidebar_position: 5
description: "Exact binary layouts for retail PS2 swizzled textures (`.tex`/`.tm0`), track map bitmaps (`IMAG`), NASCAR car portraits (`PIC8`), and the `pbr-layer2a` multi-threaded Hardware BC7 container (`EODHTX2`)."
tags: ["authored-code-verified", "formats"]
---

# Proprietary Format: PS2 `.tex`/`.tm0`, `IMAG`, `PIC8` & `EODHTX2` BC7

> **What this page is:** Exact binary layouts for retail PS2 swizzled textures (`.tex`/`.tm0`), track map bitmaps (`IMAG`), NASCAR car portraits (`PIC8`), and the `pbr-layer2a` multi-threaded Hardware BC7 container (`EODHTX2`).
> **Applies to:** `SLUS_209.10`, `eod-recomp` (`main`), `eod-recomp-shadows` (`pbr-layer2a`).
> **Primary source files:** `src/cooker/textures.cpp`, `tools/tex.py`, `tools/formats/imag.py`, `src/cooker/nascar_car.h`, `eod-recomp-shadows/tools/pbr_pack_fast.cpp`.

## 1. Retail PS2 `.tex` / `.tm0` Indexed & Direct Textures

Verified from `src/cooker/textures.cpp` and `tools/tex.py`:
- **Dimensions:** Powers of two from `16` to `1024`, with height at most `2×` width. `.tm0` typically carries the higher-resolution mip/livery counterpart of a `.tex` asset.
- **Pixel formats:** 4-bit indexed (16-color CLUT), 8-bit indexed (256-color CLUT, most common), and 32-bit direct RGBA8.
- **PS2 GS VRAM swizzle:** Pixel blocks are stored in native GS upload order and unswizzled using `kBlockTable8[4][8]` + `kColumnTable8[16][16]` (8-bit), `kBlockTable4[8][4]` + `kColumnTable4[16][32]` (4-bit), and `kBlockTable32[4][8]` + `kColumnTable32[8][8]` (32-bit).
- **Alpha scaling:** PS2 GS alpha uses `0x80` = opaque (`1.0`); the cooker rescales `0..0x80 → 0..255`.
- **Runtime material lookup key:** Each retail texture is uniquely identified by `(index_key, palette_key)` (64-bit hashes matching all 3,961 rows of `runtime/render/material_table.inc` and `asset_remaster_manifest.csv`).

## 2. `IMAG` Menu Bitmaps & `PIC8` Portraits

- **`IMAG` (`src/cooker/nascar_track.h`, `tools/formats/imag.py`):** Retail menu/track preview images (`512×512`, 256-color palette). Converted to RGB PNGs via `eod::cooker::menu_picture_png()`.
- **`PIC8` (`src/cooker/nascar_car.h`):** Compact NASCAR driver menu portrait format stored inside `DATA/RES/N?.RES` as `<number>.pic`:

| Offset | Size | Type | Field |
| :--- | :---: | :--- | :--- |
| `0x00` | `4` | `char[4]` | Magic `"PIC8"` |
| `0x04` | `2` | `uint16` | `width` |
| `0x06` | `2` | `uint16` | `height` |
| `0x08` | `1024` | `uint8[256][4]` | 256-entry RGBA8 palette |
| `0x408` | `width * height` | `uint8[]` | Palette indices |

## 3. `EODHTX2` Hardware BC7 PBR Texture Container (`pbr-layer2a`)

Defined in `eod-recomp-shadows/tools/pbr_pack_fast.cpp` (`write_htx_bc7`)—delivers **4× smaller disk and VRAM footprint** with native hardware BC7 decompression on Apple Silicon Metal, Windows D3D12/Vulkan, and Linux Vulkan:

| Offset | Size | Type | Field | Description |
| :--- | :---: | :--- | :--- | :--- |
| `0x00` | `8` | `uint8[8]` | `magic_ver` | `{'E','O','D','H','T','X','2', 1}` |
| `0x08` | `2` | `uint16` | `width` | Mip 0 width (little-endian) |
| `0x0A` | `2` | `uint16` | `height` | Mip 0 height (little-endian) |
| `0x0C` | `1` | `uint8` | `mip_count` | Number of contiguous mip levels |
| `0x0D` | `3` | `uint8[3]` | `reserved` | Zero padding |
| `0x10` | variable | `BC7Block[]` | `mip_data` | For each mip `l = 0..mip_count-1`: `ceil(lw/4) * ceil(lh/4) * 16` bytes of 4×4 BC7 blocks |

```cpp
// Self-contained EODHTX2 header construction (eod-recomp-shadows/tools/pbr_pack_fast.cpp)
uint8_t hdr[16] = {'E','O','D','H','T','X','2', 1, 0,0,0,0,0,0,0,0};
hdr[8]  = uint8_t(w & 255u);        hdr[9]  = uint8_t((w >> 8) & 255u);
hdr[10] = uint8_t(h & 255u);        hdr[11] = uint8_t((h >> 8) & 255u);
hdr[12] = uint8_t(mips.size());
// Followed by multi-threaded bc7enc_compress_block() output (m_max_partitions = 16;
// perceptual weights for albedo/emissive, linear weights for normal/ORM maps).
```

## 4. CLI Tools

```sh
python3 tools/tex.py --help
python3 tools/texture_export.py --help
python3 tools/pbr_audit.py --help        # on pbr-layer2a
```

## Next Steps

- **Continue Track 4 →** [`VALT` Tuning Tables & `LAYT`/`LANG`/`SETU`](06-valt-and-ui-tables.md)
- **Inspect all 3,961 classified textures →** [3,961-Asset Material Atlas](../05-reference/09-asset-remaster-atlas.md)
