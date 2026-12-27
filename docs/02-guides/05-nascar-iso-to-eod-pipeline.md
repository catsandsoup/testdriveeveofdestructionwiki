---
id: "05-nascar-iso-to-eod-pipeline"
title: "Guide: Physical NASCAR ISO \u2192 EOD Asset Conversion Pipeline"
sidebar_position: 5
description: "Complete, zero-ambiguity physical workflow showing how *NASCAR: Dirt to Daytona* (PS2) tracks and cars are extracted from a source disc/ISO, converted natively in C++20 (`eod_kit_cli` + `src/cooker/nascar_*`) into EOD `0"
tags: ["authored-code-verified", "guides"]
---

# Guide: Physical NASCAR ISO → EOD Asset Conversion Pipeline

> **What this page is:** Complete, zero-ambiguity physical workflow showing how *NASCAR: Dirt to Daytona* (PS2) tracks and cars are extracted from a source disc/ISO, converted natively in C++20 (`eod_kit_cli` + `src/cooker/nascar_*`) into EOD `0TSR` v6 archives, packaged as `.eodmod` v2 Workshop mods, tested with `eod --mcp`, and published to `catsandsoup/eod-mods`.
> **Applies to:** `eod-recomp` (`main`) & `catsandsoup/eod-mods`.
> **Primary source files:** `src/cooker/nascar_track.{h,cpp}`, `src/cooker/nascar_car.{h,cpp}`, `src/cooker/retail_writer.{h,cpp}`, `tools/native_kit/eod_kit_cli.cpp`, `src/hle_nascar_class.{h,cpp}`, `src/hle_nascar_wheels.cpp`, `src/hle_nascar_audio.{h,cpp}`.
> **Prerequisites:** [Quick-Start Build](../01-start-here/04-quick-start-build.md) · [Creating & Publishing Mods](03-creating-and-publishing-mods.md).

## Why This Works (Shared Monster Games Engine Lineage)

*NASCAR: Dirt to Daytona* (2002, PS2) and *Test Drive: Eve of Destruction* (2004, PS2) were both built by Monster Games on the same proprietary `0TSR` / `GRAF` / `MODL` / `SCOL` / `SOBL` / `ILIN` / `VALT` engine:
- **NASCAR uses `0TSR` v2 archives** (`read_source_archive` in `src/cooker/nascar_track.cpp`).
- **EOD uses `0TSR` v6 archives** (`Archive` in `src/cooker/archive.cpp`, written by `src/cooker/retail_writer.cpp`).
- Conversion runs **offline once** on a developer machine with both discs; the shipped game (`eod.exe` / `Eve of Destruction.app`) never touches a NASCAR ISO—it only mounts the resulting `.eodmod` packages through `LayeredVfs` and `src/mod_tracks.cpp` / `src/mod_cars.cpp`.

## End-to-End Physical Conversion Flow

```text
  [NASCAR: Dirt to Daytona PS2 Disc / Extracted Root]   [Retail EOD PS2 Disc / Extracted Root]
  - DATA/TRK/*.TRK  (0TSR v2 track archives)             - DATA/TRK/WELCH.TRK (donor EOD tables)
  - DATA/RES/GHOSTCAR.RES (<track>.gcf AI laps)          - Donor EOD .CAR (shared EOD car tables)
  - DATA/VAL/tracks.val (track metadata)
  - DATA/CAR/*.CAR + DATA/RES/*.RES (5 vehicle series)
                         |                                              |
                         +----------------------+-----------------------+
                                                v
                       build/tools/native_kit/eod_kit_cli (C++20)
                 +------------------------------+------------------------------+
                 | nascar-tracks                                               | nascar-cars
                 v                                                             v
    src/cooker/nascar_track.cpp                                   src/cooker/nascar_car.cpp
    - Unpack 0TSR v2 -> convert GRAF/MODL/SCOL/SOBL               - Convert 5 series in parallel:
    - Convert GHOSTCAR.RES .gcf -> EOD ILIN AI spline               cup, truck, modified, dirt, pace
    - Merge donor WELCH.TRK shared tables                         - Assign per-series 8-panel damage boxes
    - Auto-detect flat infield arena & Red Rover bounds           - Protect fixed_part() (cage/driver/engine)
    - Assign <=8-char mod_stem (e.g. NTALLADE)                    - Pack DATA/CAR/<CHASSIS>.CAR + DATA/RES/N?.RES
    - Decode IMAG (512x512) -> RGB PNG preview                    - Emit mod_cars.val, PIC8 portraits, n*.mod wheels,
    - Write EOD 0TSR v6 .TRK -> pack .eodmod v2                     ns*.ens/.sfx ESFX audio -> pack .eodmod v2
                 |                                                             |
                 +------------------------------+------------------------------+
                                                v
                           Test in build/eod via eod --mcp
                           (track_check + 32-car race soak)
                                                |
                                                v
                    eod_kit_cli workshop <eod-mods> <date> <note> *.eodmod
                  -> git push catsandsoup/eod-mods -> publish.yml -> GitHub Release
```

## Step 1: Prepare Inputs & Build `eod_kit_cli`

Extract both PS2 discs (or point directly to the extracted disc root directories containing `DATA/`):
- `<nascar_disc>`: NTSC-U *NASCAR: Dirt to Daytona* root containing `DATA/TRK/`, `DATA/CAR/`, `DATA/RES/GHOSTCAR.RES`, and `tracks.val`.
- `<retail_disc>`: NTSC-U *Test Drive: Eve of Destruction* (`SLUS_209.10`) root containing `DATA/TRK/WELCH.TRK` and retail donor car archives.

```sh
cmake --build build --target eod_kit_cli eod
```

> **Version bump rule:** Whenever the converter (`nascar_track.cpp`, `nascar_car.cpp`, or `retail_writer.cpp`) changes, bump `m.version` for tracks or cars in `tools/native_kit/eod_kit_cli.cpp` BEFORE converting, otherwise installed player copies will never auto-update.

## Step 2: Convert All 32 NASCAR Tracks (`nascar-tracks`)

```sh
./build/tools/native_kit/eod_kit_cli nascar-tracks <nascar_disc> <retail_disc> ./out_nascar_tracks
```

### What `convert_source_track()` Physically Does (`src/cooker/nascar_track.cpp`)
1. **Reads `tracks.val` (`source_track_names`):** Produces `SourceTrackName{slug, disc_stem, mod_stem, name, longname, place}` (e.g., `Talladega` / `TALLAD_1` → `mod_stem = "NTALLADE"`, strictly `<= 8` chars so it never collides with retail EOD track names).
2. **Unpacks `0TSR` v2 `.TRK` (`read_source_archive`):** Reads all members (`GRAF`, `MODL`, `SCOL`, `SOBL`, textures, lights). Any texture referenced by name that lives in another disc archive is resolved via `find_texture()` (`borrowed_textures` logged in `TrackConvertReport`).
3. **Builds Native EOD AI Racing Lines (`ILIN`):** Reads the track's `<track>.gcf` recorded lap from `GHOSTCAR.RES` and compiles it into EOD 60-byte `ILIN` spline nodes with calibrated speeds (`race_line_speed[2]`), so 128 AI cars hold the racing groove around banked superspeedways and road courses.
4. **Shifts World Origin & Detects Demolition Arenas:** Centers bounds (`shift[2]`, `extent[4]`) and scans `SCOL` triangles for open flat infield ground to compute `arena[3]` (`center_x, center_z, radius`) and `rover[2]` (`length, width`), enabling **every EOD derby, Battle, Red Rover, and Mutator party mode** on all 32 NASCAR tracks.
5. **Merges Donor Tables & Writes `0TSR` v6:** Copies EOD-only table templates from retail `WELCH.TRK`, converts the `IMAG` (`512×512`, 256-color) track map into PNG preview artwork (`menu_picture_png`), writes a CRC32-verified `0TSR` v6 `.TRK` (`retail_writer.cpp`), and wraps it into a deterministic `.eodmod` v2 USTAR package.

## Step 3: Convert All 5 NASCAR Vehicle Series (`nascar-cars`)

```sh
./build/tools/native_kit/eod_kit_cli nascar-cars <nascar_disc> <retail_disc> ./out_nascar_cars
```

### What `convert_source_cars()` Physically Does (`src/cooker/nascar_car.cpp`)
Runs in parallel (`ParallelFor`) across 5 series (`cup`, `truck`, `modified`, `dirt`/hobby, and `pace`), producing one `CarPack` `.eodmod` per series:
1. **Body & Deformation Setup:** Converts each chassis mesh into `DATA/CAR/<CHASSIS>.CAR` (`0TSR` v6), assigns each series' 8 explicit detachable-panel bounding boxes (hood, trunk, fenders, bumpers, doors) and enforces `fixed_part()` so structural textures (`rollwht.tex`, `airhose.tex`, `nsuit.tex`, `padding.tex`, `swindnet.tex`, `rollbar.tex`, `windcage.tex`, etc.) stay rigid and never bend or detach.
2. **Shared Resident Series Pack (`DATA/RES/N?.RES`):** Bundles everything shared across drivers in memory during a race:
   - `mod_cars.val`: series metadata, per-track gear ratios, bodies, and full driver roster.
   - `n*.mod` / `.tex` / `.val`: series-specific slow and fast/blurred wheel meshes (resolved at runtime by `src/hle_nascar_wheels.cpp`).
   - `ns*.ens` / `.sfx`: multi-gear ESFX engine sound profiles and SPU2 audio samples (driven at runtime by `src/hle_nascar_audio.cpp`).
3. **On-Demand Driver Liveries & Portraits:** Packs `<number>.tm0` (full-res) / `.tex` (half-res) driver paint jobs plus `<number>.pic` menu portraits (`"PIC8"`, `uint16 w, h`, 256 RGBA palette + indexed pixels) streamed on demand so VRAM stays lean even with huge rosters.

## Step 4: Verify in `build/eod` Before Publishing

Never publish unconverted or untested output:

```sh
# 1. Validate package structure & hashes
./build/eod --agent mod_check '{"path":"./out_nascar_tracks/<id>-v3.eodmod"}'

# 2. Run automated track validation (collision, ground, spawn, AI line)
./build/eod --agent track_check '{"mod":"./out_nascar_tracks/<id>-v3.eodmod"}'

# 3. Run a real multi-car race soak with NASCAR cars mounted
./build/eod --agent game_launch '{"mods":["./out_nascar_tracks/<id>-v3.eodmod","./out_nascar_cars/<car_id>-v2.eodmod"],"race":{"mode":"action","track":"Talladega","event":"Race","car":"Cup","ai":31,"laps":2},"ai_drives":true}'
./build/eod --agent race_measure '{"jumps":true}'
./build/eod --agent game_stop '{}'
```

## Step 5: Publish to `catsandsoup/eod-mods`

Follow Steps 3–4 of [Creating & Publishing Mods](03-creating-and-publishing-mods.md):
- Pass only the changed `.eodmod` files to `eod_kit_cli workshop /path/to/eod-mods <yyyy-mm-dd> "<plain player changelog>" <files.eodmod>`.
- Push to `catsandsoup/eod-mods` (`main`) and verify `publish.yml` uploads the new assets to the `files` release.

## Next Steps

- **How NASCAR cars, Class 4, fast wheels & ESFX audio work at runtime →** [NASCAR Runtime Extensions](../03-systems/09-nascar-runtime-extensions.md)
- **How GitHub, Oracle Relay & Supabase deliver everything to players →** [Guide: Infrastructure & Self-Hosting](06-infrastructure-and-self-hosting.md)
