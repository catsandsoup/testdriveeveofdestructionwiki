---
id: "05-tracks-world-and-collision"
title: "Tracks, Scene Graph (`GRAF`), Collision & Custom Maps"
sidebar_position: 5
description: "How all 14+ retail tracks (plus custom World Editor & NASCAR tracks) organize visual layers (`GRAF`), event visibility masks, static/dynamic collision (`SCOL`/`SOBL`/`BPPT`), AI route splines (`ILIN`), and portable BVH c"
tags: ["authored-code-verified", "systems"]
---

# Tracks, Scene Graph (`GRAF`), Collision & Custom Maps

> **What this page is:** How all 14+ retail tracks (plus custom World Editor & NASCAR tracks) organize visual layers (`GRAF`), event visibility masks, static/dynamic collision (`SCOL`/`SOBL`/`BPPT`), AI route splines (`ILIN`), and portable BVH collision (`CustomMapCollision`).
> **Applies to:** `SLUS_209.10`, `eod-recomp` (`main`), `eod-recomp-shadows` (`pbr-layer2a`).
> **Primary source files:** `src/cooker/{geometry,formats,cook,surface_check}.cpp`, `src/core/{track_world,spatial}.{h,cpp}`, `src/custom_map_collision.{h,cpp}`, `src/custom_map_physics.cpp`, `src/decomp_mmo_broadphase_scol.{h,cpp}`.
> **Prerequisites:** [Vehicles, Physics & Damage](04-vehicles-physics-and-damage.md).

## 1. Retail Track Inventory & Canonical Names

| Archive Stem | Display Name | Archive Stem | Display Name |
| :--- | :--- | :--- | :--- |
| `AFTON.TRK` | **Woodly** | `HASTINGS.TRK` (`HASTIN_1`) | **Hastings** |
| `ANOKA.TRK` | **Anoka** (night) | `KENYON.TRK` | **Kenyon** |
| `BAXTER.TRK` | **Baxter** | `MANKATO.TRK` (`MANKAT_1`) | **Mankato** |
| `BEMIDJI.TRK` (`BEMIDJ_1`) | **Hampton** | `SPRING_1.TRK` (`SPRINGFIELD`) | **Ashland** |
| `DENNISON.TRK` (`DENNIS_1`) | **Dennison** | `WELCH.TRK` | **Welch** (indoor) |
| `DUNDAS.TRK` | **Dundas** | `HOMEBASE.TRK` (`HOMEBA_1`) | **Home** (Career hub) |
| `EAGAN.TRK` | **Eagan** | `EMPTYT_1.TRK` (`EMPTYTRACK`) | **EmptyTrack** |
| `GILROY.TRK` | **Gilroy** (night) | — | — |

## 2. Visual Layers, Visibility Masks & `CompoundGroups`

`src/cooker/geometry.cpp` walks every track's `GRAF` tree (`0x000` Group, `0x004` Leaf, `0x101` CondA, `0x102` Sphere, `0x103` CondB) and cooks objects into flat SoA arrays in `.eodtrack`:
- **Layer categories:** Static World Geometry, Optional Terrain, Display Objects (including subtype 33 Facing Test signs added in schema v9), Billboards, Dyno Props, and Sky Dome.
- **Per-event toggling:** `Section::ObjVisibilityMasks` stores a bitmask per world object (`bit i == 1` → visible in `EventTemplate i`; all-ones → always visible), replacing dynamic scene-graph branching at draw time.
- **Precomputed `CompoundGroups`:** Groups coupled geometry (ramp+cap pairs, fence/LOD twins, building+shadow pairs) so editor moves and deletions stay structurally coherent.

## 3. Collision & Route Queries

1. **Retail Static Ground (`SCOL`):** 32-byte ground triangles and 20-byte planes queried by `ScolQueryStaticGround` (`0x00227950`) and `BroadphaseQueryCells` (`0x001D57A8`) via `tri_inside(x, z)` half-space edge checks and `y = -(ax + cz + d)/b`.
2. **Boundary Barriers (`SOBL`):** `0x108`-byte solid barrier/gate records including event-gated barrier segments.
3. **Optional-Terrain Splits (`BPPT`):** Partition planes selecting which alternate track branches are solid for the active event.
4. **AI & Racing Splines (`ILIN` / `.ild`):** 60-byte waypoint nodes for `track.ild`, alternate side lines, and Battle mode navigation (`src/battle_navigation.cpp`).

## 4. Portable Custom & Mod Map Physics (`CustomMapCollision`)

Custom maps built in the World Editor or Blender do not require authoring binary PS2 `SCOL` blocks. Instead, `src/custom_map_collision.{h,cpp}` builds a world-space BVH (`eod::physics::CustomMapCollision`) in guest world meters (Y-up) and merges it straight into the decompiled physics hooks:

```cpp
// src/custom_map_collision.h
namespace eod::physics {
struct MapContact { MapPoint point{}, normal{}; float fraction{}, penetration{}; };

class CustomMapCollision {
  public:
    bool build(const std::vector<MapPoint>& vertices, const std::vector<uint32_t>& indices);
    bool ground(const MapPoint& top, float bottom, MapContact& hit) const; // merged into 0x00212500
    bool sweep_box(const MapPoint& start, const MapPoint& end,
                   const std::array<MapPoint, 3>& axes,
                   const MapPoint& half, MapContact& hit) const;           // merged into 0x001DE7B0
};
}
```

## Next Steps

- **Continue Track 3 →** [Gameplay Modes, Battle AI, Mutators, Dares & Career](06-gameplay-ai-modes-and-career.md)
- **Exact `GRAF`/`SCOL`/`SOBL`/`ILIN` byte layouts →** [GRAF, Collision & Routes Format](../04-formats/04-graf-collision-and-routes.md)
- **Full 14-track × event availability table →** [Retail Tracks & Events Reference](../05-reference/08-retail-tracks-and-events.md)
