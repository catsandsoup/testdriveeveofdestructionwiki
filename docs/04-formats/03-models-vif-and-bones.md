---
id: "03-models-vif-and-bones"
title: "Proprietary Format: `MODL` v9, `4SPS`, VIF Streams & `Bone.mvl`"
sidebar_position: 3
description: "Exact binary structure of retail 3D models (`MODL` v9 / `.mod`), `4SPS` mesh parts, PS2 VIF vertex/skinning unpack streams (`0x2E0` cars, `0x318` drivers), and `Bone.mvl` deformation tables."
tags: ["authored-code-verified", "formats"]
---

# Proprietary Format: `MODL` v9, `4SPS`, VIF Streams & `Bone.mvl`

> **What this page is:** Exact binary structure of retail 3D models (`MODL` v9 / `.mod`), `4SPS` mesh parts, PS2 VIF vertex/skinning unpack streams (`0x2E0` cars, `0x318` drivers), and `Bone.mvl` deformation tables.
> **Applies to:** `SLUS_209.10`, `eod-recomp` (`main`).
> **Primary source files:** `runtime/render/vif_mesh.{h,cpp}`, `src/cooker/geometry.cpp`, `src/cooker/retail_formats.h`, `src/car_damage.cpp`, `tools/modl.py`, `tools/vif_mesh.py`.

## 1. `MODL` v9 Header (`0x58` Bytes)

Verified from `tools/modl.py` (`parse_modl`) and `src/cooker/geometry.cpp`:

| Offset | Size | Type | Field | Description |
| :--- | :---: | :--- | :--- | :--- |
| `0x00` | `4` | `uint32` | `sub_ver` | Model sub-version |
| `0x04` | `4` | `uint32` | `hdr_size` | Header size in bytes (`>= 0x58`) |
| `0x08` | `4` | `uint32` | `unk1` | Flags / model metadata |
| `0x0C` | `4` | `uint32` | `data_sz` | Mesh payload size |
| `0x10` | `4` | `uint32` | `part_slots` | Number of `4SPS` mesh part slots |
| `0x14` | `4` | `uint32` | `unk3` | Reserved |
| `0x18` | `16` | `float[4]` | `radius, cx, cy, cz` | Bounding sphere radius and center |

## 2. Decoded VIF Vertex & Skinning Layout (`runtime/render/vif_mesh.h`)

PS2 VIF packets embed vertex strips targeting VU1 microprograms `0x2E0` (`MSCAL 0x5C`, vehicle denting) and `0x318` (`MSCAL 0x63`, skeletal matrix skinning for drivers/pedestrians). `vif_mesh.cpp` and `src/cooker/geometry.cpp` decode every batch once into:

```cpp
// runtime/render/vif_mesh.h
struct Vertex {
    float    pos[3];     // model space (world space for track geometry)
    float    pos_w;      // position qword w lane (translation weight for skinned programs)
    float    normal[3];  // (byte - 128) / 127 (VU1 uses /128)
    float    uv[2];      // GS convention (t points downward)
    uint8_t  color[4];   // PS2 scale: 0x80 = 1.0 (normal-lit defaults to 0x80,0x80,0x80,0x80)
    uint16_t bone[2];    // VU1 qword base (dents: bone+143; matrices: columns bone+144..147)
    float    weight[2];  // (skin_word.z/.w - 32768) / 256
    uint8_t  aux[4];     // raw per-vertex bytes at VU1 qword 150+
    uint32_t flags;      // bit 4 = kHasAux, bit 5 = kNoAttr
};

// Parallel deformation record retained during cooking (src/cooker/retail_formats.h)
struct DentBinding {
    uint16_t bone[2] = {};
    float    weight[2] = {};
    bool     valid = false;
};
```

## 3. `Bone.mvl` Collision Deformation & Detachable Panel Table

Loaded into the vehicle's damage model pointer (`car + 0x25C`, `src/car_damage.cpp`):

| Offset in `M` | Stride | Layout |
| :--- | :---: | :--- |
| `M + 0x1C` | `4` | `uint32 bone_count` |
| `M + 0x20 + 0x34 * i` | `0x34` | Per-bone record: `[0]` dent slot index, `[1..3]` dent min `xyz`, `[4..6]` dent max `xyz`, `[7..9]` rest position `xyz`, `[10]` full-dent length, `[12]` `fixed` flag (`1` = never bends, e.g., roll cage/driver) |
| `M + 0x2150 + 0x18 * bit` | `0x18` | Detachable panel bounding box (`min[3]`, `max[3]`) for each of the 8 detachable panels |

At runtime, deformed bone translations live at `car + 0x4B8` (`12` bytes/slot: `float x, y, z`, where the **low byte of `z`** encodes the dent shading byte `0x20..0x80` read by the `0x2E0` shader).

## 4. CLI Inspection Tools

```sh
python3 tools/modl.py inspect /path/to/model.mod
python3 tools/vif_mesh.py --help
python3 tools/dent_preview.py /path/to/DATA/CAR/BUS.CAR
```

## Next Steps

- **Continue Track 4 →** [GRAF Scene Graph, Collision (`SCOL`/`SOBL`/`BPPT`) & Routes (`ILIN`)](04-graf-collision-and-routes.md)
- **How collision damage mutates `Bone.mvl` →** [Vehicles, Physics & Damage](../03-systems/04-vehicles-physics-and-damage.md)
