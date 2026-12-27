---
id: "08-mods-liveries-and-saves"
title: "Proprietary Format: `.eodmod` v2, `.eodlivery` / Skin Wire Codec & `.eodsave`"
sidebar_position: 8
description: "Exact binary and JSON specifications for the three player-facing package formats created or supported natively by `eod-recomp`: deterministic `.eodmod` USTAR v2 mod packages, `paint_network_raster` QOI-style online car s"
tags: ["authored-code-verified", "formats"]
---

# Proprietary Format: `.eodmod` v2, `.eodlivery` / Skin Wire Codec & `.eodsave`

> **What this page is:** Exact binary and JSON specifications for the three player-facing package formats created or supported natively by `eod-recomp`: deterministic `.eodmod` USTAR v2 mod packages, `paint_network_raster` QOI-style online car skins + `.eodlivery` shares, and `.eodsave` (`HSCM` v3) PS2 Memory Card saves.
> **Applies to:** `eod-recomp` (`main`) & `catsandsoup/eod-mods`.
> **Primary source files:** `runtime/mods/mod_types.h`, `runtime/mods/mod_package.h`, `src/paint_network_raster.h`, `src/netplay_livery.h`, `src/netplay_design_offer.h`, `runtime/core/eodsave.h`.

## 1. `.eodmod` Mod Package Format (Schema v2 USTAR)

Defined in `runtime/mods/mod_types.h` and `runtime/mods/mod_package.h`:
- **Archive container:** Standard POSIX USTAR `.tar` with **`mtime = 0` on every member** so identical inputs always yield byte-identical archives and identical SHA-256 package fingerprints.
- **Exact member ordering:**
  1. Member `0`: `mod.json` (UTF-8 manifest, `schema = 2`).
  2. Optional member `1`: `preview.png`.
  3. Sorted `content/<relative_path>` files (every file listed once in `files[]` with exact byte `size` and 64-char lowercase hex `sha256`).
- **Hard security limits:** `kMaxFiles = 100,000`, `kMaxTotalBytes = 8 GiB`; rejects `..`, absolute/drive/colon/backslash paths, symlinks, directories, or unlisted members (deletes staging dir on any validation error).
- **On-disk library layout (`runtime/mods/mod_library.h`):**
  - `library/<id>/<version>/` — read-only extracted package.
  - `library/<id>/<version>.ok` — written **last**, containing the 64-char package SHA-256 (proves atomic install).
  - `library.json` — `{"order":[ids], "enabled":{id:bool}, "use_local":bool, "allow_gameplay":bool}`.

## 2. Online Skin Wire Codec (`paint_network_raster.h`) & `.eodlivery`

Custom QOI-style lossless RGBA pixel codec designed specifically to stream baked Paint Shop car skins over UDP (`0x60..0x62`) inside strict transport budgets (`16 MiB` relay / `64 MiB` direct P2P, up to `8192×8192`):

| Byte Offset | Size | Field | Description |
| :--- | :---: | :--- | :--- |
| `0x00` | `4` | `material[4]` | Material/finish parameters (`material[0] <= 4`) |
| `0x04` | `1` | `codec_tag` | `1` = compressed pixel stream; `0` = raw RGBA fallback |
| `0x05` | variable | `stream` | Sequence of 1-byte opcodes below |

### Compressed Pixel Stream Opcodes (`codec_tag == 1`)

| Byte Range | Opcode | Decoding Rule |
| :---: | :--- | :--- |
| `0..63` | **Color Cache Hit** | Emits `cache[tag]` (`slot = (3*r + 5*g + 7*b + 11*a) & 63`) |
| `64..127` | **2-Bit RGB Delta** | `dr = ((tag >> 4) & 3) - 2`, `dg = ((tag >> 2) & 3) - 2`, `db = (tag & 3) - 2` (alpha unchanged) |
| `128..191` | **Run-Length Repeat** | Repeats `last` pixel `(tag - 128) + 1` times (`1..64` pixels) |
| `192` | **RGB Literal** | Followed by `3` bytes (`R, G, B`; alpha unchanged) |
| `193` | **RGBA Literal** | Followed by `4` bytes (`R, G, B, A`) |

Validation without allocation: `paint_network_raster::decode(bytes, width, height, nullptr)` verifies stream integrity in-place.

## 3. PS2 Memory Card Save Format (`.eodsave` / `HSCM` v3)

Defined in `runtime/core/eodsave.h` (`BASLUS-20910DRIVEN/BASLUS-20910DRIVEN`):
- **Header (`0x90` bytes):** Magic `"HSCM"`, version `3`, header size, payload size, checksum (recomputed automatically on write), section count, followed by `(tag, version, size)` directory entries.
- **Ordered sections:**
  - `OPTs` — Named game settings (`EodSaveOption{name, group, type 0..4, value}`).
  - `Idnt` — Player profile names.
  - `Chmp` — Championship progress.
  - `Rep0` — Reputation points.
  - `Feat` — Unlocked Feats.
  - `MVid` — Unlocked movies/videos.
  - `Crer` — Career state (money at `+0x84`, upgrades copy from `+0x80`, standings from `+0xCE8`).
  - `CCar` — Owned career car slots & per-slot upgrades.
  - `Pant` — Saved retail paint jobs.

## Track 4 Conclusion — Where To Go Next

You now have exact byte-level specifications for every proprietary retail, cooked, PBR, mod, skin, audio, and save format in the project.

- **Browse every annotated file in the codebase →** [Track 5: `src/` File Directory](../05-reference/01-src-file-directory.md)
- **Look up a specific `SLUS_209.10` symbol or HLE hook →** [Decompiled Modules, Symbols & HLE](../05-reference/05-decomp-modules-and-symbols.md)
