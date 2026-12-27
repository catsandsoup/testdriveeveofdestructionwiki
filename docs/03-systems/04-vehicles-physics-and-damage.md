---
id: "04-vehicles-physics-and-damage"
title: "Vehicles, Physics, `Bone.mvl` Damage & 128-Car Slots"
sidebar_position: 4
description: "How all 37 retail `.CAR` vehicles work at runtime\u2014from VIF `0x2E0` mesh skinning and `Bone.mvl` collision deformation to detachable panels/wheels, cockpit interiors, per-instance liveries, and scaling from 20 to 128 simu"
tags: ["authored-code-verified", "systems"]
---

# Vehicles, Physics, `Bone.mvl` Damage & 128-Car Slots

> **What this page is:** How all 37 retail `.CAR` vehicles work at runtime—from VIF `0x2E0` mesh skinning and `Bone.mvl` collision deformation to detachable panels/wheels, cockpit interiors, per-instance liveries, and scaling from 20 to 128 simultaneous cars.
> **Applies to:** `SLUS_209.10`, `eod-recomp` (`main`), `eod-recomp-shadows` (`pbr-layer2a`).
> **Primary source files:** `src/car_damage.cpp`, `src/car_slots.cpp`, `src/bone_pose.cpp`, `src/decomp_vehicle_interactions.{h,cpp}`, `src/decomp_physics_collision.{h,cpp}`, `src/decomp_mmo_entity_physics.{h,cpp}`, `src/native_garage_appearance.h`, `runtime/render/vif_mesh.h`, `runtime/render/cooked_interior.h`.
> **Prerequisites:** [Rendering: PS2 to Plume Classic](02-rendering-ps2-to-plume.md).

## 1. Vehicle Mesh Decoding & VU1 Skinning Modes

Every `.CAR` (`0TSR` v6) is cooked by `src/cooker/geometry.cpp` into `cooked/cars/<NAME>.eodcar` (`EODCOOK` v9) while retaining exact VIF `0x2E0` `DentBinding` weights (`uint16_t bone[2]`, `float weight[2]`) so deformation runs natively without VU1:

| `vif_mesh::Skin` | PS2 VU1 Program | Target Geometry | Transform Formula |
| :--- | :--- | :--- | :--- |
| `Skin::None` | Rigid | Wheels, rigid parts | `p` |
| `Skin::Offset` | `0x2E0` (`MSCAL 0x5C`) | Car chassis & deformable panels | `p + wa * D[bone_a] + wb * D[bone_b]` (dent offsets at VU1 qword `bone + 143`) |
| `Skin::Partial` | `0x2E0` (`V1-8` unpack) | Single-bone strips | 1 byte broadcast to all 4 lanes (`bone_a == bone_b`) |
| `Skin::Matrix` | `0x318` (`MSCAL 0x63`) | Driver & pedestrian characters | `wa * (M_a * p) + wb * (M_b * p)` |

## 2. Collision Physics, `Bone.mvl` Deformation & Detachable Panels

All hot physics and damage entry points are decompiled into bit-exact C++ verified via `EOD_DIFF=1`:

| Address | Symbol / File | What It Does |
| :--- | :--- | :--- |
| `0x00177CA0` | `DynamicEntitiesPhysicsStep` (`decomp_mmo_sim.cpp`) | Core rigid-body & broadphase tick inside `WorldStepTick` (`0x00177718`) |
| `0x0019C110` / `0x0019C288` / `0x0019A030` | `SphereCollider*` (`decomp_mmo_entity_physics.cpp`) | Narrow-phase sphere-vs-sphere vehicle & wheel contacts + `RigidBodyApplyImpulseAtOffset` (`0x0017B708`) |
| `0x00212500` / `0x001DE7B0` | `WheelGroundQuery` / `ChassisSweptBoxCollide` (`decomp_physics_collision.cpp`) | Queries `SCOL` static triangles AND merges `CustomMapCollision` BVH triangles for mod/editor tracks |
| `0x0017B918` | `ContactRecord` (`car_damage.cpp`) | Appends a `0x24`-byte contact from pool `0x3CE3F0` to `obj+0x190` (16 slots) |
| `0x0018AFE0` | `CarSetupDamageAndPanels` (`car_damage.cpp`) | Binds the 8 detachable panel helpers (`car+0x13E8`), bone count (`car+0x4B4`), and damage multiplier (`car+0x4B0`) |
| `0x0018C6B8` | `CarDentBone` (`decomp_vehicle_interactions.cpp`) | Deforms `Bone.mvl` bones and propagates dents across spring links |
| `0x0018CA98` | `CarApplyCollisionDamage` (`car_damage.cpp`) | Applies impulse dents (`car+0x4B8`), detaches panels past distance table `0x44AE68`, updates wreck state |
| `0x0018C148` | `CarCommitVisualDentsAndPanels` (`decomp_vehicle_interactions.cpp`) | Decays dents, commits `part_vis_mask`, computes loose-panel wobble |
| `0x0018D878` / `0x0018DA38` | `CarApplyDamageSnapshot` / `CarCaptureDamageSnapshot` | Quantized pack/unpack of damage, wreck state, bone dents & panels for netplay (`K_DAMAGE_DETAIL` / `K_DAMAGE_SYNC`) |

### Key `Car` Memory Offsets (`SLUS_209.10`, `src/car_damage.cpp`)

| Offset | Field |
| :--- | :--- |
| `+0x1DC` | `car_index` |
| `+0x25C` | Damage model `M` (`M+0x1C` bone count; bones at `M+0x20 + 0x34*i`; panel boxes at `M+0x2150 + 0x18*bit`) |
| `+0x4B0` / `+0x4B4` | Damage multiplier / active bone count |
| `+0x4B8` | Dent offsets (12 bytes/slot: `x, y, z`; low byte of `z` encodes dent shade `0x20..0x80`) |
| `+0x13E8` | 8 panel states (`[8] × 0x18`: `[0]` node, `[1]` bone, `[5]` state `2 = loose`, `3 = detached`) |
| `+0x1A00` | 4 wheels (`[4] × 0x54`: `[0]` radius, `+0x20` hub, `+0x50` flags `0x80 = tossed`) |
| `+0x1BE8` / `+0x1BEC` | Wreck state (`0` intact, `1..4` damaged, `10/11/12` wrecked) / damage `0.0..1.0` |

## 3. Interiors & Per-Instance Liveries

- **Cockpit vs. Exterior (`runtime/render/cooked_interior.h`):** 1st-person cockpit view clears per-viewport depth via `SceneClearTarget::ViewDepth`; 3rd-person view draws LOD0 exterior cabin (`NB_CAR_INTERIOR_AND_PARTS`, 33 entries) + driver (`Driver.tex`/`Helmet.tex`).
- **Per-Instance Appearance (`src/native_garage_appearance.h`):** `InstanceAppearances::set(owner, livery_id)` lets multiple cars sharing one cooked `.eodcar` mesh each render their own custom Paint Shop or streamed online livery cleanly (`0x002189C8` / `0x00218C38`).

## 4. Expanding from 20 Cars to 128 Cars

Retail `CarMgrInit` (`0x002134A0`) allocated `0x1818` bytes (`20` records × `0x12C`) and session loading capped unique chassis archetypes at 7 (`decomp_session_eve.h`):
- `src/car_slots.cpp` replaces `0x002134A0` to allocate `battle_layout::kCarMgrSize` for `kMaxCars = 128`, while `tools/recomp.py` `IMM_REMAP` rewrites all immediate field offsets in `0x00212FE0..0x00213450`.
- `src/mmo_entity_pools.{h,cpp}`, `src/guest_pool.cpp`, `src/grid_spawn.{h,cpp}`, and `src/debris_pool.cpp` expand entity, spawn-grid, contact, and synced debris pools for 32–128 car grids.

## Next Steps

- **Continue Track 3 →** [Tracks, World Scene Graph & Collision](05-tracks-world-and-collision.md)
- **Exact `MODL` v9 / VIF / `Bone.mvl` byte layout →** [Models, VIF & Bones Format](../04-formats/03-models-vif-and-bones.md)
