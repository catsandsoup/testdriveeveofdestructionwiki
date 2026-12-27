---
id: "TRACK_MODELS_AND_WORLD"
title: "Track Models, Scene Graph (`GRAF`), Collision (`SCOL`/`SOBL`) & World Cooking"
tags: ["code-verified-architecture", "retail", "tracks-and-world"]
---

# Track Models, Scene Graph (`GRAF`), Collision (`SCOL`/`SOBL`) & World Cooking

Complete technical specification of how retail `.TRK` tracks, scene graphs, visibility layers, collision meshes, racing lines, and custom maps are structured, cooked into `EODCOOK` v9 `.eodtrack` files, and queried at runtime.

## 1. Retail Track Roster & Canonical Naming

All 14 playable retail tracks plus Homebase and EmptyTrack (`src/agent_mcp.cpp`, `docs/retail/RETAIL_EVENTS.md`, `asset_remaster_manifest.csv`):

| Archive Stem | In-Game Display Name | Notes |
| :--- | :--- | :--- |
| `AFTON.TRK` | **Woodly** | Daytime outdoor track |
| `ANOKA.TRK` | **Anoka** | Night floodlit oval / Figure 8 / derby arena |
| `BAXTER.TRK` | **Baxter** | Outdoor dirt/oval complex |
| `BEMIDJI.TRK` | **Hampton** | Also aliased as `BEMIDJ_1` |
| `DENNISON.TRK` | **Dennison** | Also aliased as `DENNIS_1` |
| `DUNDAS.TRK` | **Dundas** | Figure 8 / jump / stunt complex |
| `EAGAN.TRK` | **Eagan** | Large 80–128 car multi-layout facility |
| `GILROY.TRK` | **Gilroy** | Night floodlit Figure 8 / Gauntlet |
| `HASTINGS.TRK` | **Hastings** | Shortcut Race / varied terrain (`HASTIN_1`) |
| `KENYON.TRK` | **Kenyon** | School Bus Race / dirt complex |
| `MANKATO.TRK` | **Mankato** | Banked dirt oval & infield (`MANKAT_1`) |
| `SPRING_1.TRK` | **Ashland** | Springfield/Ashland (`SPRINGFIELD`) |
| `WELCH.TRK` | **Welch** | Indoor arena (warm indoor bounce lighting) |
| `HOMEBASE.TRK` | **Home** | Career free-roam hub & garages (`HOMEBA_1`) |
| `EMPTYT_1.TRK` | **EmptyTrack** | Blank track template (`EMPTYTRACK`) |

Shared global track/race archives cooked into `cooked/shared.eodpak` (`src/cooker/cook.cpp`): `HOBBYSET.RES`, `RACE.RES`, `PART.RES`, `COMMON.RES`, `GENESIS.RES`.

## 2. `.TRK` Container & `GRAF` Scene Graph

Each `.TRK` is a `0TSR` v6 archive containing the render scene (`GRAF`), mesh models (`MODL`/`4SPS`), textures (`.tex`/`.tm0`), collision (`SCOL`, `SOBL`, `BPPT`), AI/racing routes (`ILIN` / `.ild`), and configuration tables (`VALT` / `.val`).

### `GRAF` Node Hierarchy (`src/cooker/geometry.cpp`, `tools/world_graf.py`)

| Node Tag | Constant | Meaning |
| :--- | :--- | :--- |
| `0x000` | `kNodeGroup` | Transform/grouping branch node |
| `0x004` | `kNodeLeaf` | Renderable geometry leaf (references `MODL`/mesh parts + materials) |
| `0x101` | `kNodeCondA` | Conditional event/layout visibility branch A |
| `0x102` | `kNodeSphere` | Bounding sphere culling/LOD group |
| `0x103` | `kNodeCondB` | Conditional event/layout visibility branch B |
| `0xE3E3E3E3` | `kEmptySlot` | Unused directory/child slot sentinel |

### Logical World Layers (`extract_layers.py`, `src/assets/cooked_format.h`)

The cooker and World Editor classify every `GRAF` render object into explicit layers and precomputed `CompoundGroups` (such as ramp+cap pairs, fence/LOD twins, and building+shadow groups):
1. **Static World Geometry** — Baked terrain, dirt/asphalt racing surfaces, walls, grandstands.
2. **Optional Terrain** — Event-specific terrain geometry toggled via `ObjVisibilityMasks` (bit `i` = visible in `EventTemplate i`; all-ones = always visible) and `BPPT` optional-terrain BSP planes.
3. **Display Objects** — Event barriers, start/finish arches, subtype 33 Facing Test signs (added in cooker schema v9), sponsor boards.
4. **Billboards** — Camera-facing trees, crowds, and light cards (targeted for `GEOM_3D_REPLACEMENT` on `pbr-layer2a`).
5. **Dyno Props** — Breakable/dynamic hay bales, barrels, cones, trailers, and wrecks.
6. **Sky Dome** — Retail sky shell (`PASS_SKY`; replaced by Option 1 4K HDRI sky domes on `pbr-layer2a`).

## 3. Collision (`SCOL`, `SOBL`, `BPPT`) & Route Splines (`ILIN`)

Parsed natively in `src/cooker/formats.cpp` and `src/decomp_mmo_broadphase_scol.{h,cpp}`:

| Format | Record Layout | Purpose |
| :--- | :--- | :--- |
| **`SCOL` (Ground Mesh)** | `kGroundTri = 32` bytes/tri, `kGroundPlane = 20` bytes/plane (`kEdgeScale = 1/32767`) | World-space drivable ground & wall triangles with precomputed XZ half-space edge tests (`tri_inside`) and height evaluation `y = -(ax + cz + d)/b`. Queried by `ScolQueryStaticGround` (`0x00227950`) and `WheelGroundQuery` (`0x00212500`). |
| **`SOBL` (Solids / Barriers)** | `kSolidHeader = 0x14`, `kSolidRecord = 0x108` bytes/record | Rigid boundary barrier segments and gate solids (including event-conditional gate walls). |
| **`BPPT` (BSP Planes)** | Partition planes (`Section::BpptPlanes`) | Optional-terrain BSP splits controlling which alternate track sections are solid for the active event. |
| **`ILIN` (`.ild` Routes)** | `kRouteHeader = 48` bytes, `kRouteNode = 60` bytes/node | Primary racing line (`track.ild`), alternate side lines, and Battle mode AI navigation paths (`Section::RouteLines`, `Section::RouteNodes`). |

## 4. Offline Cooker (`EODCOOK` v9) & Zero-Heap Spatial Queries

- **Parallel Cook Pipeline (`src/cooker/cook.cpp`):** Runs one worker job per `.TRK` and `.CAR` archive (including texture batching and `surface_check.cpp` coplanar/wall validation), then streams finished files to a single atomic writer thread.
- **Schema Evolution (`src/assets/cooked_format.h`):**
  - **v7:** Coplanar surface layer disambiguation (eliminates Z-fighting on track decals/patches).
  - **v8:** Feet of leaning walls (accurate base placement & collision alignment).
  - **v9:** Subtype 33 Facing Test signs preserved cleanly in cooked metadata.
  - **v9 → v10 (audited on `pbr-layer2a`):** Planned extension for pre-baked PBR material IDs, terrain splat masks, and floodlight emitter anchors (`docs/remaster/WRECKFEST2_DEEP_AUDIT_AND_PLAN.md` §3).
- **Zero-Decode `mmap` Runtime (`src/core/track_world.{h,cpp}`, `src/core/spatial.{h,cpp}`):**
  - Cooked `.eodtrack` sections (`ObjWorldMatrices`, `ObjPositions`, `ObjRotHpr`, `ObjScales`, `ObjWorldAabbs`, `ObjModelIds`, `ObjVisibilityMasks`, `CollisionTris`, `Barriers`, `SpatialGrid`, `GridItems`, `BvhNodes`, `BvhTriIndices`) are read directly in-place from a memory-mapped file.
  - `eod::core::XzGrid` provides a CSR uniform XZ spatial grid (`16 m` cells, `kMaxCellsPerItem = 64` with an `always` overflow span) backed by zero-heap `FrameArena` scratch spans for object picking, overlap detection, and collision broadphase.

## 5. Custom & Portable Maps (`CustomMapCollision` & Extraction Pipeline)

- **Portable Map Physics (`src/custom_map_collision.{h,cpp}`, `src/custom_map_physics.cpp`):**
  - `eod::physics::CustomMapCollision` builds a world-space BVH (`Triangle` + `Node` array) over arbitrary mod/editor track meshes in guest world meters (Y-up).
  - Provides `ground(top, bottom, hit)` (merged into `WheelGroundQuery` `0x00212500`) and oriented-box `sweep_box(start, end, axes, half, hit)` (merged into `ChassisSweptBoxCollide` `0x001DE7B0`) so custom World Editor tracks and NASCAR tracks drive with full native suspension and wall collisions.
- **Extraction & Blender/FBX Round-Trip:**
  - `extract_all.py` exports a complete `.TRK` into `visual/` (`.obj`/`.mtl` + PNG textures + `placements.json`), `collision/`, and `roads/`.
  - `extract_layers.py` exports selective layer subsets as OBJ or dependency-free binary FBX 7.4 (`fbx_writer.py`, validated by `fbx_inspect.py`), and `blender_build_fbx.py` / `tools/eod_blender_addon/` support multi-collection Blender 4.2+ editing.
