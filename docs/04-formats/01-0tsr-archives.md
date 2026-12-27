---
id: "01-0tsr-archives"
title: "Proprietary Format: `0TSR` Archive Containers (`.TRK`, `.CAR`, `.RES`)"
sidebar_position: 1
description: "Byte-by-byte binary specification for Monster Games' `0TSR` container format used by every retail *Eve of Destruction* (`v6`) and *NASCAR: Dirt to Daytona* (`v2`) track, vehicle, and shared resource archive."
tags: ["authored-code-verified", "formats"]
---

# Proprietary Format: `0TSR` Archive Containers (`.TRK`, `.CAR`, `.RES`)

> **What this page is:** Byte-by-byte binary specification for Monster Games' `0TSR` container format used by every retail *Eve of Destruction* (`v6`) and *NASCAR: Dirt to Daytona* (`v2`) track, vehicle, and shared resource archive.
> **Applies to:** `SLUS_209.10` (`v6`), NASCAR (`v2`), `eod-recomp` (`main`).
> **Primary source files:** `src/cooker/archive.cpp`, `src/cooker/retail_formats.h`, `src/cooker/retail_writer.cpp`, `src/cooker/nascar_track.cpp`, `tools/rst0.py`.

## Overview & Where Used

Every major retail disc asset is a `0TSR` archive (little-endian):
- `DATA/TRK/*.TRK` (14 playable tracks + `HOMEBASE.TRK` + `EMPTYT_1.TRK`)
- `DATA/CAR/*.CAR` (37 retail vehicles & trailers)
- `DATA/RES/*.RES` (`COMMON.RES`, `HOBBYSET.RES`, `RACE.RES`, `PART.RES`, `GENESIS.RES`, `PAINTKIT.RES`, UI `.RES` archives, and converted NASCAR `N?.RES` packs)

## 1. File Header Layout (`0x28` Bytes, `0TSR` v6)

Verified from `src/cooker/archive.cpp` (`Archive::open`):

| Offset | Size | Type | Field | Description |
| :--- | :---: | :--- | :--- | :--- |
| `0x00` | `4` | `char[4]` | `magic` | Exact ASCII `"0TSR"` |
| `0x04` | `4` | `uint32` | `reserved_04` | Archive flags / header metadata |
| `0x08` | `4` | `uint32` | `version` | `6` for retail EOD; `2` for *NASCAR: Dirt to Daytona* |
| `0x0C` | `8` | `bytes` | `reserved_0C` | Header fields |
| `0x14` | `4` | `uint32` | `dir_offset` | Absolute file offset to member directory (`>= 0x28`) |
| `0x18` | `4` | `uint32` | `entry_count` | Number of `0x44`-byte directory records |
| `0x1C` | `8` | `bytes` | `reserved_1C` | Header fields |
| `0x24` | `4` | `uint32` | `hdr_crc` | MSB-first CRC32 over header bytes `0x00..0x23` |

## 2. Directory Entry Layout (`0x44` Bytes per Member)

Directory spans `dir_offset` to `dir_offset + entry_count * 0x44`:

| Offset | Size | Type | Field | Description |
| :--- | :---: | :--- | :--- | :--- |
| `0x00` | `32` | `char[32]` | `name` | NUL-padded ASCII member filename (case-insensitive lookup) |
| `0x20` | `4` | `char[4]` | `fourcc_rev` | **Stored reversed on disc:** `{e[0x23], e[0x22], e[0x21], e[0x20]}` yields `"GRAF"`, `"MODL"`, `"SCOL"`, `"SOBL"`, `"ILIN"`, `"VALT"`, `"IMAG"`, etc. |
| `0x24` | `4` | `uint32` | `version` | Member format version (e.g., `9` for `MODL`) |
| `0x28` | `4` | `uint32` | `size` | Member payload size in bytes |
| `0x2C` | `4` | `uint32` | `rel_offset` | Offset **relative to `dir_offset`** (`abs_offset = dir_offset + rel_offset`) |
| `0x30` | `4` | `uint32` | `crc` | MSB-first CRC32 over member payload bytes `[abs_offset .. abs_offset + size)` |
| `0x34` | `16` | `bytes` | `reserved` | Padding / flags |

## 3. Exact `0TSR` CRC32 Algorithm (`src/cooker/archive.cpp`)

Monster Games uses an MSB-first CRC32 (polynomial `0x04C11DB7`) seeded with the bitwise NOT of the first 4 bytes in big-endian order (or `kCrcTable[0x80]` when `len < 4`):

```cpp
// Self-contained 0TSR CRC32 (src/cooker/archive.cpp)
uint32_t archive_crc32(const uint8_t *data, size_t len) {
    uint32_t c;
    size_t i = 0;
    if (len < 4) {
        c = kCrcTable[0x80];
    } else {
        const uint32_t w = (uint32_t(data[0]) << 24) | (uint32_t(data[1]) << 16) |
                           (uint32_t(data[2]) << 8)  | uint32_t(data[3]);
        c = ~w;
        i = 4;
    }
    for (; i < len; ++i) {
        const uint8_t idx = static_cast<uint8_t>((c >> 24) & 0xFFu);
        c = ((c << 8) | data[i]) ^ kCrcTable[idx];
    }
    return ~c;
}
```

## 4. Reading in C++ & Python CLI

```cpp
// Reading a 0TSR v6 archive in C++ (src/cooker/retail_formats.h)
eod::cooker::Archive arch;
std::string err;
if (arch.open("DATA/TRK/ANOKA.TRK", err, /*verify_crc=*/true)) {
    std::vector<uint8_t> graf_bytes;
    arch.read_member("anoka.grf", graf_bytes);
}
```

```sh
# Inspect or unpack/repack a 0TSR archive via Python CLI
python3 tools/rst0.py --help
```

## Next Steps

- **Continue Track 4 →** [EODCOOK v9 Native Cooked Assets](02-eodcook-native-assets.md)
- **How NASCAR `0TSR` v2 converts to EOD `0TSR` v6 →** [NASCAR ISO → EOD Pipeline](../02-guides/05-nascar-iso-to-eod-pipeline.md)
