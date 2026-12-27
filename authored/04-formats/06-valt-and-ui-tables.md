# Proprietary Format: `VALT` Key/Value Tables & `LAYT`/`LANG`/`SETU`

> **What this page is:** Complete specification of Monster Games' nested `VALT` (`.val`) configuration/physics/track tables—including exact `SLUS_209.10` lookup/inheritance semantics (`0x00135C80`), companion UI table formats (`LAYT`, `LANG`, `SETU`), and the full auto-extracted catalog of traced `VALT` physics and game keys.  
> **Applies to:** `SLUS_209.10`, `eod-recomp` (`main`).  
> **Primary source files:** `src/cooker/formats.cpp`, `tools/valt.py`, `tools/formats/valt_schema.py`, `tools/formats/valt_schema_rules.py`, `tools/formats/{layt,lang,setu}.py`.

## 1. `VALT` Structure & Exact Runtime Lookup Contract (`0x00135C80`)

A `VALT` member (`.val` inside `.TRK`, `.CAR`, or `.RES`) is a nested text/structured key-value table made of named `[Section]` blocks that can inherit from a parent section:

- **Case-insensitive lookup (`0x00135C80`):** Section and key names compare without regard to ASCII case.
- **First-match wins:** If a key appears multiple times inside one section, the first pair wins.
- **Parent inheritance:** If a key is absent from a section, `SLUS_209.10` walks up to the section's declared parent.
- **Modding use:** Vehicle handling, suspension (`[Front]`/`[Rear]` rate, bump, rebound, camber, toe, sway), tires, engine torque, gear ratios, damage tuning, track metadata, and NASCAR series rosters (`mod_cars.val`) are all driven by `VALT` tables.

## 2. Companion Table Formats (`tools/formats/`)

| Format | Parser Module | Purpose |
| :--- | :--- | :--- |
| **`LAYT`** | `tools/formats/layt.py` | Retail PS2 UI screen layout coordinates, widget hierarchy, and anchors |
| **`LANG`** | `tools/formats/lang.py` | Localized string tables resolved by event/menu display helpers |
| **`SETU`** (`.gar`) | `tools/formats/setu.py` | Garage setup presets (tyre pressures, gear ratios, final drive, fuel). **Note:** Retail `SLUS_209.10` never calls `ResourceGet` (`0x00132638`) for `SETU`; `eod-recomp`'s NASCAR audio/transmission hook (`src/hle_nascar_audio.h`) reads track-class gearing directly from `mod_cars.val`. |

```sh
# Rebuild VALT schema database against a retail disc or inspect a .val file
python3 tools/valt.py --help
python3 tools/formats/valt_schema.py --help
```

<!-- AUTO:VALT_RULES -->

## Next Steps

- **Continue Track 4 →** [Audio: PS2 SPU2 ADPCM, `SFX0`, `SPEECH.BNK`, `.pss` & ESFX](07-audio-spu2-and-esfx.md)
