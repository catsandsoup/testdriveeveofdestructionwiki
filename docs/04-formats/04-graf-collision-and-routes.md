---
id: "04-graf-collision-and-routes"
title: "Proprietary Format: `GRAF`, `SCOL`, `SOBL`, `BPPT` & `ILIN`"
sidebar_position: 4
description: "Exact binary structures for track scene graphs (`GRAF`), static ground collision meshes (`SCOL`), barrier solids (`SOBL`), optional-terrain BSP planes (`BPPT`), and AI/racing line splines (`ILIN` / `.ild`)."
tags: ["authored-code-verified", "formats"]
---

# Proprietary Format: `GRAF`, `SCOL`, `SOBL`, `BPPT` & `ILIN`

> **What this page is:** Exact binary structures for track scene graphs (`GRAF`), static ground collision meshes (`SCOL`), barrier solids (`SOBL`), optional-terrain BSP planes (`BPPT`), and AI/racing line splines (`ILIN` / `.ild`).
> **Applies to:** `SLUS_209.10`, `eod-recomp` (`main`).
> **Primary source files:** `src/cooker/geometry.cpp`, `src/cooker/formats.cpp`, `tools/world_graf.py`, `tools/world_collision.py`, `tools/trk.py`, `tools/formats/ilin.py`.

## 1. `GRAF` Scene Graph Node Tags (`src/cooker/geometry.cpp`)

| Tag Value | Constant | Meaning |
| :--- | :--- | :--- |
| `0x000` | `kNodeGroup` | Grouping / transform hierarchy branch |
| `0x004` | `kNodeLeaf` | Renderable mesh leaf (`MODL` / `4SPS` reference + material) |
| `0x101` | `kNodeCondA` | Event-conditional visibility branch A |
| `0x102` | `kNodeSphere` | Bounding sphere culling / LOD container |
| `0x103` | `kNodeCondB` | Event-conditional visibility branch B |
| `0xE3E3E3E3` | `kEmptySlot` | Empty child / table slot sentinel |

## 2. `SCOL` Static Ground Mesh (`src/cooker/formats.cpp`)

- **Record sizes:** `kGroundTri = 32` bytes per triangle; `kGroundPlane = 20` bytes per plane (`kEdgeScale = 1.0f / 32767.0f`).
- **Exact runtime ground evaluation (`src/cooker/formats.cpp`):**

```cpp
// XZ half-space inclusion test (positive inside all 3 edges) and vertical height evaluation
float tri_inside(const GroundTri &t, float x, float z) {
    float m = std::numeric_limits<float>::max();
    for (const auto &e : t.edges) m = std::min(m, e[0] * x + e[1] * z + e[2]);
    return m;
}

float tri_height(const GroundTri &t, float x, float z) {
    return -(t.plane[0] * x + t.plane[2] * z + t.plane[3]) / t.plane[1];
}
```

## 3. `SOBL` Solids / Barriers & `BPPT` Optional-Terrain Planes

- **`SOBL` layout (`src/cooker/formats.cpp`):** `kSolidHeader = 0x14` bytes followed by fixed-size `kSolidRecord = 0x108` byte barrier/wall records (including gate solids toggled per event).
- **`BPPT` layout:** Partition planes stored into `EODCOOK` `Section::BpptPlanes` to toggle optional-terrain collision branches across events.

## 4. `ILIN` (`.ild`) Racing & Battle Navigation Splines

- **Header:** `kRouteHeader = 48` bytes (`src/cooker/formats.cpp`, `tools/formats/ilin.py`).
- **Node record:** `kRouteNode = 60` bytes per waypoint node (world position, tangent/direction, target AI speed, track width/margin).
- Used for primary racing lines (`track.ild`), alternate side lines, converted NASCAR `GHOSTCAR.RES` `.gcf` laps, and Battle mode waypoint pursuit (`src/battle_navigation.cpp`).

## 5. CLI Inspection & Export Tools

```sh
python3 tools/world_graf.py --help
python3 tools/world_collision.py --help
python3 tools/trk.py --help
python3 extract_all.py /path/to/DATA/TRK/ANOKA.TRK ./out_anoka
```

## Next Steps

- **Continue Track 4 →** [Textures: PS2 `.tex`/`.tm0`, `IMAG`, `PIC8` & `EODHTX2` BC7](05-textures-ps2-and-eodhtx2.md)
- **How tracks are cooked & queried at runtime →** [Tracks, World & Collision](../03-systems/05-tracks-world-and-collision.md)
