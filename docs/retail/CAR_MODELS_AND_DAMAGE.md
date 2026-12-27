---
id: "CAR_MODELS_AND_DAMAGE"
title: "Car Models, Bone Deformation, Interiors & 128-Car Slots"
tags: ["code-verified-architecture", "retail", "vehicles-and-damage"]
---

# Car Models, Bone Deformation, Interiors & 128-Car Slots

Complete technical specification of how vehicles are stored on the retail `SLUS_209.10` disc, decoded into native Plume meshes, deformed by collisions (`Bone.mvl`), rendered in exterior/cockpit views, and scaled from 20 to 128 simultaneous cars in `eod-recomp`.

## 1. Retail `.CAR` Archive & Mesh Pipeline

- **Container format:** `0TSR` v6 archive (`src/cooker/archive.cpp`, `src/cooker/retail_formats.h`) with MSB-first CRC32 (poly `0x04C11DB7`) per member.
- **Retail vehicle archives:** Every drivable vehicle, special vehicle (`AMBULA_1.CAR`, `BUS.CAR`, `HEARSE.CAR`, `TAXI.CAR`), and trailer (`TRAILER.CAR`..`TRAILER5.CAR`) lives in `DATA/CAR/*.CAR` (37 retail vehicles total across all classes plus trailers, classified across all 3,961 texture rows in `asset_remaster_manifest.csv`).
- **Cooked output:** `eod_cooker` (`src/cooker/cook.cpp`) compiles each `.CAR` into a 128-byte-aligned SoA `cooked/cars/<NAME>.eodcar` (`EODCOOK`, `FileKind::Car = 'CAR '`, `kAssetSchemaVersion = 9`).
- **Geometry & strip decoding (`src/cooker/geometry.cpp`, `runtime/render/vif_mesh.h/.cpp`):**
  - `MODL` v9 headers (`0x58` bytes: `sub_ver`, `hdr_size`, `data_sz`, `part_slots`, bounding sphere `radius, cx, cy, cz`) wrap `4SPS` mesh parts and PS2 VIF unpack streams.
  - Each decoded vertex (`vif_mesh::Vertex`) carries model-space `pos[3]`, `pos_w` (translation weight for skinned programs), `normal[3]` (`(byte - 128) / 127`), `uv[2]` (GS convention, `t` down), PS2 vertex color `color[4]` (`0x80 = 1.0`), 2-bone skinning indices `bone[2]`, weights `weight[2]` (`(word - 32768) / 256`), and raw `aux[4]` bytes from VU1 qword 150+.
  - Parallel `DentBinding` (`uint16_t bone[2]`, `float weight[2]`, `bool valid`) is retained directly from VIF program `0x2E0` so runtime deformation runs natively on the GPU/CPU without re-running VU1.

### VU1 Vehicle Skinning Programs (`runtime/render/vif_mesh.h`)

| `Skin` Mode | VU1 Program / `MSCAL` | Target Meshes | Equation |
| :--- | :--- | :--- | :--- |
| `Skin::None` | Rigid static | Track geometry, rigid props, wheels | `p` |
| `Skin::Offset` | `0x2E0` (`MSCAL 0x5C`) | Car bodies & deformable panels | `p + wa * D[bone_a] + wb * D[bone_b]` (dent offsets at VU1 qword `bone + 143`, uploaded to qword `0x90`) |
| `Skin::Partial` | `0x2E0` (`V1-8` unpack) | Single-bone deformable strips | VIF broadcasts 1 byte across all 4 lanes (`bone_a == bone_b`) |
| `Skin::Matrix` | `0x318` (`MSCAL 0x63`) | Drivers & pedestrians | `wa * (M_a * p) + wb * (M_b * p)` (columns at `bone + 144..147`) |

## 2. Collision Damage, `Bone.mvl` Dents & Detachable Panels

Decompiled into bit-exact portable C++ (`src/car_damage.cpp`, `src/bone_pose.cpp`, `src/decomp_vehicle_interactions.{h,cpp}`) and verified via `EOD_DIFF=1`:

| `SLUS_209.10` Addr | Function | Role |
| :--- | :--- | :--- |
| `0x0017B918` | `ContactRecord` | Appends a `0x24`-byte contact record from pool `0x3CE3F0` to `obj+0x190` (16 slots, count at `obj+0x1D0`), then tail-calls `0x17B818`. |
| `0x0018AFE0` | `CarSetupDamageAndPanels` | Locates the 8 detachable panel helpers and bone indices (`car+0x13E8`), bone count (`car+0x4B4`), damage multiplier (`car+0x4B0`), and copies matrix block `car+0x14A8 -> car+0x1754`. |
| `0x0018C6B8` | `CarDentBone` | Deforms `Bone.mvl` dent vectors and propagates deformation across spring-linked neighbor bones (`0x0018C6B8..0x0018CA94`). |
| `0x0018CA98` | `CarApplyCollisionDamage` | Invoked by `0x189CD0` post-impulse: dents nearest `Bone.mvl` bones (`car+0x4B8`), detaches panels past distance table `0x44AE68` (`0x1E0DC8`), updates damage scalar & wreck state. |
| `0x0018C148` | `CarCommitVisualDentsAndPanels` | Decays dents, commits `part_vis_mask`, and computes loose-panel wobble transforms. |
| `0x0018D878` / `0x0018DA38` | `CarApplyDamageSnapshot` / `CarCaptureDamageSnapshot` | Quantized pack/unpack of damage, wreck state, bone dents, and detached panels for replays and online netplay (`K_DAMAGE_DETAIL` / `K_DAMAGE_SYNC`). |
| `0x002189C8` / `0x00218C38` | `VisualCarSubmitModel` / attached part submit | Scopes body and part render submissions to the vehicle instance's `InstanceAppearances` livery ID (`src/native_garage_appearance.h`) and uploads dent offsets (`car+0x4B8`). |

### Key `Car` Struct Offsets (`SLUS_209.10`, `src/car_damage.cpp`)

| Offset | Field / Layout |
| :--- | :--- |
| `+0x1DC` | `car_index` |
| `+0x25C` | Pointer to damage model `M`: `M+0x1C` bone count; bones at `M+0x20 + 0x34*i` (`[0]` dent slot, `[1..3]` dent min, `[4..6]` dent max, `[7..9]` rest pos, `[10]` full-dent len, `[12]` fixed flag); panel bounding boxes at `M+0x2150 + 0x18*bit` |
| `+0x260` | Controller pointer (`vtable+0x34 Impair(other)`, `vtable+0x3C IsWrecked()`) |
| `+0x4B0` / `+0x4B4` | Damage multiplier / active bone count |
| `+0x4B8` | Dent offsets array: 12 bytes/slot (`x, y, z`; low byte of `z` encodes dent shade `0x20..0x80` read by VU1 `0x2E0` / native shader) |
| `+0x13E8` | 8 panel states (`[8] x 0x18`: `[0]` node, `[1]` bone, `[5]` state `2 = loose`, `3 = detached`) |
| `+0x1A00` | 4 wheels (`[4] x 0x54`: `[0]` radius, `+0x20` hub, `+0x50` flags where `0x80 = tossed`) |
| `+0x1BE8` / `+0x1BEC` | Wreck state (`0` intact, `1..4` damaged, `10/11/12` wrecked) / normalized damage `0.0..1.0` |
| `+0x1BF4` / `+0x1C04` | Damage flash / side a wheel detached from |

## 3. Vehicle Interiors, Garage & Per-Instance Appearance

- **Cockpit vs Exterior Cabin (`runtime/render/cooked_interior.h`, `docs/remaster/WRECKFEST2_DEEP_AUDIT_AND_PLAN.md` §4.2):**
  - Path A (1st-person cockpit view): dedicated cockpit interior geometry cleared with `SceneClearTarget::ViewDepth` before drawing per split-screen viewport.
  - Path B (3rd-person exterior view): LOD0 exterior body + interior cabin meshes (`NB_CAR_INTERIOR_AND_PARTS`, 33 entries in `asset_remaster_manifest.csv`) + driver character (`NB_DRIVER_CHARACTER`, `Driver.tex`/`Driver.tm0`, `Helmet.tex`).
- **Per-Instance Livery Isolation (`src/native_garage_appearance.h`):** `InstanceAppearances` maps each `owner` vehicle instance to its own live Plume `livery_id` (`uint64_t`), so stock cars and multiple custom-painted instances of the same cooked `.eodcar` share one GPU mesh while rendering distinct liveries and finish parameters.
- **Native Garage & Mechanical Parts (`src/native_garage*.h`, `src/career_upgrades.{h,cpp}`):** Retail parts (`native_garage_retail_parts.h`) describe mechanical tuning upgrades (engine, suspension, armor, tires) read directly from disc assets rather than interchangeable body kits; Paint Shop edits the car's UV-mapped body domain (`paint_uv_domain.h`) and interior dye (`paint_interior.h`) without mutating presentation room geometry (`native_garage_scene.h`).

## 4. Scaling from 20 Cars to 128 Cars & Lifting the 7-Chassis Cap

- **Retail PS2 limits:** `CarMgrInit` (`0x002134A0`) allocated `CarMgr::info` at `0x1818` bytes (`20` records × `0x12C` + two 20-word index tables A/B), and retail session loading capped distinct chassis archetypes at 7 unique models (`src/decomp_session_eve.h`).
- **128-car native expansion (`src/car_slots.cpp`, `src/battle_layout.h`, `src/mmo_entity_pools.{h,cpp}`, `src/grid_spawn.{h,cpp}`):**
  - `0x002134A0` is replaced in `src/car_slots.cpp` to allocate `battle_layout::kCarMgrSize` sized for `kMaxCars` (128), while `tools/recomp.py` `IMM_REMAP` rewrites all immediate field offsets in `0x00212FE0..0x00213450` to match the expanded layout.
  - `src/mmo_entity_pools.cpp` and `src/guest_pool.cpp` expand dynamic entity, contact, and debris pools (`src/debris_pool.cpp`) so 32–128 simultaneous cars run without exhausting EE scratch/pool allocators.
  - All vehicle textures, meshes, and cooked parts stay resident in modern VRAM for the full race (zero VRAM paging or LOD pop-in).

## 5. Blender, FBX & Custom Vehicle Tooling

- **Export / Import CLI:** `tools/vehicle_export.py`, `tools/vehicle_import.py`, `tools/vehicle_materials.py`, `tools/create_custom_car.py`, `tools/dent_preview.py`, `tools/modl.py`, `tools/vif_mesh.py`.
- **Two-way Blender 4.2+ Bridge:** `tools/eod_blender_addon/` (`EOD World Studio Bridge`) imports and exports `.CAR` vehicle meshes, textures, and UV layouts directly.
- **NASCAR Vehicle Extensions:** `src/cooker/nascar_car.{h,cpp}`, `src/mod_cars.{h,cpp}`, `src/hle_nascar_class.{h,cpp}`, `src/hle_nascar_wheels.cpp`, and `src/hle_nascar_audio.{h,cpp}` lift the retail 4-class, 10-paint-per-chassis, and 8-wheel-class caps for custom and NASCAR vehicle packs.
