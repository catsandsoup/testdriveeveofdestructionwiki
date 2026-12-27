---
id: "09-nascar-runtime-extensions"
title: "NASCAR Runtime Extensions (Class 4, Fast Wheels & ESFX Audio)"
sidebar_position: 9
description: "How the runtime HLE extensions in `eod-recomp` lift PlayStation 2 `SLUS_209.10` class, livery, wheel, and engine-audio limits so converted *NASCAR: Dirt to Daytona* vehicle packs (and custom community car mods) behave au"
tags: ["authored-code-verified", "systems"]
---

# NASCAR Runtime Extensions (Class 4, Fast Wheels & ESFX Audio)

> **What this page is:** How the runtime HLE extensions in `eod-recomp` lift PlayStation 2 `SLUS_209.10` class, livery, wheel, and engine-audio limits so converted *NASCAR: Dirt to Daytona* vehicle packs (and custom community car mods) behave authentically in-game.
> **Applies to:** `eod-recomp` (`main`).
> **Primary source files:** `src/hle_nascar_class.{h,cpp}`, `src/hle_nascar_wheels.cpp`, `src/hle_nascar_audio.{h,cpp}`, `src/nascar_engine_audio.h`, `src/mod_cars.{h,cpp}`, `src/mod_tracks.{h,cpp}`.
> **Prerequisites:** [Guide: Physical NASCAR ISO → EOD Pipeline](../02-guides/05-nascar-iso-to-eod-pipeline.md).

## 1. Unbounded Class 4 & Livery/Wheel Registry (`src/hle_nascar_class.{h,cpp}`)

Retail `SLUS_209.10` hardcoded **4 vehicle classes** (`0 = Compact`, `1 = Midsize`, `2 = Muscle`, `3 = Special`), **10 paints per chassis**, and **8 wheel classes**. `eod::nascar::VehicleClassRegistry` lifts all three caps cleanly:
- Adds standalone **NASCAR Class 4** (plus arbitrary mod-defined classes) read from `mod_cars.val` inside `DATA/RES/N?.RES`.
- Supports unbounded driver numbers, paint sheets (`<num>.tm0`/`.tex`), and menu portraits (`<num>.pic` `PIC8`) per chassis without colliding with retail car IDs.
- Registers custom wheel prefixes (`cup`, `truck`, `modified`, `dirt`, `pace`, and user-defined prefixes) for fast-wheel resolution.
- Verified by `ctest`: `NascarClass4` (`tools/tests/nascar_class_test.cpp`).

## 2. Fast / Spinning Wheel Mesh Substitution (`src/hle_nascar_wheels.cpp`)

Retail EOD swaps to a blurred/fast wheel model at speed. `src/hle_nascar_wheels.cpp` extends that exact native path to NASCAR and custom wheel prefixes with zero extra draw calls:

```cpp
// src/hle_nascar_wheels.cpp — wrap on 0x0034CEF0 (model load)
extern "C" void f_0034CEF0() {
    const uint32_t address = arg_u32(0);
    // Only intercept the second (fast) wheel handle call site (21f6d4 jal 34cef0 -> ra == 0x21f6dc)
    if (g_ee.r[31].uw[0] != 0x0021f6dc || address >= EE_RAM_SIZE - 16) {
        f_0034CEF0_orig();
        return;
    }
    // Resolve fast mesh name via VehicleClassRegistry, confirm resident via 0x001326F8
    // (preserving full EEState), fall back cleanly to slow mesh if absent.
}
```

- Verified by `ctest`: `NascarWheelHook` (`tools/tests/nascar_wheel_hook_test.cpp`). Enable runtime diagnostics with `EOD_WHEEL_TRACE=1`.

## 3. Multi-Gear ESFX Engine Audio & Track-Class Transmissions (`src/hle_nascar_audio.{h,cpp}`)

Hooks `SLUS_209.10` engine audio and transmission addresses **`0x0023C400`**, **`0x0023C8D0`**, and **`0x00186DC8`**:
- **5 `TrackClass` transmission profiles (`GarTransmissionPreset`, up to 6 gears + final drive):** `ShortDirt (0)`, `ShortAsphalt (1)`, `RoadCourse (2)`, `Speedway (3)`, `Superspeedway (4)`—matching per-track gearing tables from `mod_cars.val`.
- **Piecewise quadratic `EngineTorqueCurve`:** Models high/low RPM curves (`a/b/c_hi`, `a/b/c_lo`, `drag_k`, `rev_start`, `rev_slope`, `min_torque`, `split_rpm`) alongside `GearShiftEntry` upshift/downshift RPM thresholds.
- **`NascarEngineVoiceState`:** Drives native multi-sample ESFX playback (`ns*.ens` / `.sfx`) bound to each car's live RPM and throttle state.
- Verified by `ctest`: `NascarAudioGear` (`tools/tests/nascar_audio_gear_test.cpp`).

## Track 3 Conclusion — Where To Go Next

You now have the complete systems manual for how every part of the engine works from disk cooking to Plume/PBR rendering, physics/damage, gameplay modes, online streaming, Unified UI/Paint Shop, and NASCAR runtime hooks.

- **Need exact byte-by-byte binary format specs? →** [Track 4: `0TSR` Archive Format](../04-formats/01-0tsr-archives.md)
- **Need to locate a specific source file or symbol? →** [Track 5: `src/` File Directory](../05-reference/01-src-file-directory.md)
