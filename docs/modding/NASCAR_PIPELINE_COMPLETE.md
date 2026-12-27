---
id: "NASCAR_PIPELINE_COMPLETE"
title: "NASCAR: Dirt to Daytona Conversion & Runtime Engine"
tags: ["code-verified-architecture", "modding", "nascar-pipelines"]
---

# NASCAR: Dirt to Daytona Conversion & Runtime Engine

Complete end-to-end documentation of the native C++20 conversion pipeline and runtime HLE hooks that bring **32 NASCAR: Dirt to Daytona tracks** and **5 full vehicle series** (Cup, Trucks, Modifieds, Hobby Stocks/Dirt, Pace Car) into *Test Drive: Eve of Destruction* as standard `.eodmod` Workshop packages.

## 1. Architectural Overview (Shared Monster Games Engine Lineage)

*NASCAR: Dirt to Daytona* (PS2) was built by Monster Games on an earlier generation of the exact same `0TSR` archive / `GRAF` / `MODL` / `VALT` / `ILIN` / `SCOL` engine as *Test Drive: Eve of Destruction*.

Rather than shipping copyrighted assets in the game binary, `eod-recomp` implements a two-part architecture:
1. **Offline C++20 Converter (`src/cooker/nascar_track.{h,cpp}`, `src/cooker/nascar_car.{h,cpp}`):** Reads NASCAR `0TSR` v2 archives once to produce clean, standalone `.eodmod` packages (`catsandsoup/eod-mods`, 32 tracks + 5 vehicle packs). The runtime game only ever sees finished `.eodmod` files.
2. **Runtime HLE Extensions (`src/hle_nascar_class.{h,cpp}`, `src/hle_nascar_wheels.cpp`, `src/hle_nascar_audio.{h,cpp}`, `src/mod_tracks.{h,cpp}`, `src/mod_cars.{h,cpp}`):** Lift retail PS2 limits (4 vehicle classes, 10 paints/chassis, 8 wheel classes, fixed EOD engine audio) so NASCAR cars and tracks run seamlessly in Solo, Split-Screen, Career, and 128-car Online lobbies.

## 2. NASCAR Track Conversion Pipeline (`src/cooker/nascar_track.{h,cpp}`)

### Inputs (`TrackConvertInput`)
- **`source`:** Raw NASCAR `0TSR` v2 `.TRK` archive (`read_source_archive` unpacks `SourceMember{name, fourcc, version, data}`).
- **`tracks.val` (`source_track_names`):** Maps each NASCAR track row into `SourceTrackName{slug, disc_stem, mod_stem, name, longname, place}`. Every `mod_stem` is prefixed (e.g., `NTALLADE`, `<= 8` chars) so it never collides with retail EOD track stems.
- **`donor` (`WELCH.TRK`):** Supplies shared EOD-specific tables that *Dirt to Daytona* has no equivalent for.
- **`recorded_lap` (`GHOSTCAR.RES` `<track>.gcf`):** Converted into the EOD `ILIN` racing line that AI drivers follow cleanly around banked ovals and road courses.
- **`find_texture` callback:** Resolves shared cross-archive textures elsewhere on the source disc (`borrowed_textures` / `blank_textures` tracked in `TrackConvertReport`).

### Conversion & Verification (`TrackConvertReport`)
- Upgrades `0TSR` v2 → EOD `0TSR` v6 archive, translating `GRAF` leaves, static geometry, display objects, night-only objects, LODs, markers, textures, `SCOL` ground triangles, `SOBL` solids & gate solids, and `ILIN` spline nodes.
- Re-centers track bounds (`shift[2]`, `extent[4]`) and automatically detects flat infield arena circles (`arena[3]` = center x, z, radius) and Red Rover field dimensions (`rover[2]` = length, width) so **every EOD demolition/party mode** (Demo Derby, Battle, Red Rover, Tips, Infection, DestructionWare, Fiesta Roulette) works on NASCAR tracks!
- Extracts `IMAG` (`512×512`, 256-color) menu artwork into RGB PNGs (`menu_picture_png`) for the Unified UI track selector and Workshop tiles.

## 3. NASCAR Vehicle Conversion Pipeline (`src/cooker/nascar_car.{h,cpp}`)

Converts each NASCAR series in parallel (`ParallelFor`) into a self-contained `CarPack` (`.eodmod` of `Kind::Car`) read at runtime by `src/mod_cars.{h,cpp}`:

| Package Path | Format / Contents | Runtime Usage |
| :--- | :--- | :--- |
| `DATA/CAR/<CHASSIS>.CAR` | One converted EOD `.CAR` archive per chassis body | Loaded on demand by vehicle slot / `eod_cooker` |
| `DATA/RES/N?.RES` | Shared series resident resource archive | Kept in memory during races for wheels, sounds, and roster metadata |
| `mod_cars.val` | Series definition, per-track gear ratios, bodies, and driver entries | Parsed by `src/mod_cars.cpp` + `VehicleClassRegistry` |
| `<number>.tm0` / `.tex` | Full-resolution and half-resolution driver paint liveries | Loaded on demand per selected driver number |
| `<number>.pic` | Menu portrait (`"PIC8"`, `uint16 w, h`, 256 RGBA palette + indexed pixels) | Displayed in Unified UI & Online car pickers |
| `n*.mod` / `.tex` / `.val` | Series-specific wheel models, textures, and suspension parameters | Resolved by `hle_nascar_wheels.cpp` |
| `ns*.ens` / `.sfx` | NASCAR ESFX multi-gear engine sound profiles & SPU2 samples | Driven by `hle_nascar_audio.cpp` |

## 4. Runtime HLE Hooks & Unbounded Registries

### A. Unbounded Class 4 & Livery/Wheel Registry (`src/hle_nascar_class.{h,cpp}`)
- Retail `SLUS_209.10` hardcoded 4 classes (`0 = Compact`, `1 = Midsize`, `2 = Muscle`, `3 = Special`), max 10 paints per chassis, and 8 wheel classes.
- `eod::nascar::VehicleClassRegistry` registers standalone **NASCAR Class 4** (plus arbitrary custom mod classes), unbounded driver liveries per chassis, and custom wheel prefixes (`cup`, `truck`, `modified`, `dirt`, `pace`, plus mod-defined prefixes).
- Verified by `ctest` targets `NascarClass4` (`tools/tests/nascar_class_test.cpp`).

### B. Fast/Blurred Wheel Mesh Substitution (`src/hle_nascar_wheels.cpp`)
- Wraps `0x0034CEF0` (specifically checking return address `$ra == 0x0021F6DC` for the second/fast wheel handle load) and `0x00220788` (wheel LOD submit).
- Looks up the corresponding fast/spinning wheel mesh in `VehicleClassRegistry::resolve_fast_wheel_mesh`, verifies resident existence via native `0x001326F8` (saving/restoring full `EEState`), and transparently falls back to the slow mesh if absent—zero extra draw calls or depth hacks, and native retail classes remain 100% untouched.
- Verified by `ctest` target `NascarWheelHook` (`tools/tests/nascar_wheel_hook_test.cpp`).

### C. Multi-Gear ESFX Engine Audio & Track-Class Transmissions (`src/hle_nascar_audio.{h,cpp}`, `src/nascar_engine_audio.h`)
- Hooks `SLUS_209.10` engine audio & transmission addresses (`0x0023C400`, `0x0023C8D0`, `0x00186DC8`).
- Dynamically selects a `GarTransmissionPreset` (up to 6 gears + rear-end final drive ratio) across 5 `TrackClass` profiles (`ShortDirt`, `ShortAsphalt`, `RoadCourse`, `Speedway`, `Superspeedway`), pairing piecewise quadratic `EngineTorqueCurve` (`a/b/c_hi`, `a/b/c_lo`, `drag_k`, `rev_start`, `rev_slope`, `split_rpm`) with `GearShiftEntry` upshift/downshift RPM thresholds and `NascarEngineVoiceState` multi-sample ESFX playback.
- Verified by `ctest` target `NascarAudioGear` (`tools/tests/nascar_audio_gear_test.cpp`).

## 5. Related Specs & Published Catalog

- [NASCAR Track Mods Spec](NASCAR_TRACK_MODS_SPEC.md)
- [NASCAR Car Mods Spec](NASCAR_CAR_MODS_SPEC.md)
- [Published Workshop Mod Catalog](WORKSHOP_CATALOG.md) (all 32 NASCAR tracks + 5 car packs hosted on `catsandsoup/eod-mods`)
