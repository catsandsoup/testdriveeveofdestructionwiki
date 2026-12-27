---
id: "04-tracks-and-cars-in-blender"
title: "Guide: Extracting & Editing Tracks and Cars in Blender & World Editor"
sidebar_position: 4
description: "Step-by-step workflow for extracting retail `.TRK` tracks and `.CAR` vehicles into OBJ/FBX, using the Blender 4.2+ **EOD World Studio Bridge**, validating dependency-free binary FBX 7.4 exports, and compiling custom maps"
tags: ["authored-code-verified", "guides"]
---

# Guide: Extracting & Editing Tracks and Cars in Blender & World Editor

> **What this page is:** Step-by-step workflow for extracting retail `.TRK` tracks and `.CAR` vehicles into OBJ/FBX, using the Blender 4.2+ **EOD World Studio Bridge**, validating dependency-free binary FBX 7.4 exports, and compiling custom maps with `tools/native_kit/`.
> **Applies to:** `eod-recomp` (`main`).
> **Primary source files:** `extract_all.py`, `extract_layers.py`, `fbx_writer.py`, `fbx_inspect.py`, `blender_build_fbx.py`, `tools/eod_blender_addon/`, `tools/vehicle_export.py`, `tools/vehicle_import.py`, `tools/native_kit/eodmap_compiler.cpp`, `src/editor/`.
> **Prerequisites:** [Quick-Start Build](../01-start-here/04-quick-start-build.md).

## 1. One-Shot Track Extraction (`extract_all.py` & `extract_layers.py`)

Extract an entire retail `.TRK` archive into Blender/FBX-ready visual, collision, and road folders:

```sh
# Extract all layers (GRAF visuals + PNG textures + placements.json + SCOL/SOBL collision + ILIN roads)
python3 extract_all.py /path/to/DATA/TRK/ANOKA.TRK ./out_tracks

# Or extract specific layers only (e.g., static world + SCOL ground + ILIN roads) as OBJ or binary FBX 7.4
python3 extract_layers.py /path/to/DATA/TRK/ANOKA.TRK ./out_layers --format fbx
```

### Output Folder Layout
```text
out_tracks/ANOKA/
├── layers.json              # Layer manifest grouping render/collision/road collections
├── visual/
│   ├── anoka_world.obj/.mtl # Decoded GRAF geometry
│   ├── placements.json      # Object world transforms, model IDs & visibility masks
│   └── textures/*.png       # Decoded PS2 .tex/.tm0 PNGs
├── collision/               # SCOL drivable ground mesh + SOBL boundary barriers
└── roads/                   # ILIN racing lines & Battle mode waypoint splines
```

### Combine into a Multi-Collection FBX via Blender Headless
```sh
# Combine all collections (or pass a comma list like Visual_static,Collision_terrain,Roads)
blender --background --python blender_build_fbx.py -- ./out_tracks/ANOKA ./anoka_complete.fbx all
```

### Validate Dependency-Free Binary FBX 7.4 Exports
`fbx_writer.py` writes Blender/Unity/Unreal-compatible binary FBX 7.4 with zero Autodesk SDK or Blender dependency. Always verify generated FBXs with the independent reader:

```sh
python3 fbx_inspect.py ./anoka_complete.fbx
# Prints structural bounds, mesh/material/UV counts, and exits non-zero on any malformed node
```

## 2. Two-Way Editing in Blender 4.2+ (`EOD World Studio Bridge`)

Install the bundled add-on located at `tools/eod_blender_addon/` (`blender_manifest.toml`, `id = "eod_world_studio"`, Blender `>= 4.2.0`):
1. In Blender 4.2+, open **Edit → Preferences → Add-ons → Install from Disk** and select `tools/eod_blender_addon/` (or zip the folder).
2. Enable **EOD World Studio Bridge** (`eod_bridge.py`).
3. Import `.TRK`, `.eodworld`, or `.CAR` assets directly with preserved textures, materials, UV layouts, and collection layers, edit geometry/placements, and export back through the bridge.

## 3. Extracting & Modifying Vehicles (`tools/vehicle_*.py`)

```sh
# Export a retail .CAR archive (body meshes, UV maps, materials, textures)
python3 tools/vehicle_export.py /path/to/DATA/CAR/BUS.CAR ./out_bus

# Preview Bone.mvl dent weights & deformation before importing
python3 tools/dent_preview.py /path/to/DATA/CAR/BUS.CAR

# Re-import modified mesh/textures or scaffold a custom vehicle package
python3 tools/vehicle_import.py ./out_bus /path/to/custom_bus.car
python3 tools/create_custom_car.py --help
```

## 4. Native C++20 Creation Kit & World Editor (`src/editor/`, `tools/native_kit/`)

The legacy PySide6/Qt World Editor (`tools/world_editor/`) is frozen and replaced by the pure C++20 in-engine editor (`src/editor/`) and native kit (`tools/native_kit/`):
- **Core modules:** `asset_library.cpp`, `asset_search.cpp`, `eodmap_compiler.cpp` (compiles `.eodmap` arenas with `CustomMapCollision` BVH), `map_geometry.cpp`, `gizmo_geometry.cpp`, `scatter_brush.cpp`, `navigation_checks.cpp`.
- **Play-in-Editor:** Streams live frames and input directly into the freshly built `build/eod` (`runtime/core/editor_frame_stream.cpp`, `editor_input.cpp`), so every edit tests immediately against real physics and rendering.

## Next Steps

- **Want to convert NASCAR: Dirt to Daytona tracks & cars? →** [Guide: NASCAR ISO → EOD Pipeline](05-nascar-iso-to-eod-pipeline.md)
- **Deep dive on track layers & `GRAF`/`SCOL`/`ILIN` formats →** [GRAF, Collision & Routes Format](../04-formats/04-graf-collision-and-routes.md)
