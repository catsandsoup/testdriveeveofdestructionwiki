---
id: "ASSET_REMASTER_ATLAS"
title: "3,961-Asset Remaster Material Atlas"
tags: ["generated-from-csv", "material-atlas", "remaster"]
---

# 3,961-Asset Remaster Material Atlas

Complete statistical summary of every retail texture/material entry classified in `eod-recomp-shadows/docs/asset_remaster_manifest.csv` (matching all rows in `runtime/render/material_table.inc`).

The full 3,961-row dataset is published in machine-readable JSON at [`/asset-remaster-manifest.json`](pathname:///asset-remaster-manifest.json) for automated pipelines and LLM queries.

## Corpus Totals

| Metric | Count |
| :--- | ---: |
| Total `material_table.inc` entries | 3,961 |
| Unique runtime keys (`is_duplicate_runtime_key == 0`) | 3,955 |
| Already Hardware BC7 packed (`99e34e8`) | 1,878 (47.4%) |
| Requiring HDR emissive masks | 966 |
| Requiring alpha-cutout masks | 867 |
| Distinct primary archives | 39 |

## Distribution by Target Pipeline

| Target Pipeline | Entries | Share |
| :--- | ---: | ---: |
| `CC0_PBR_TILING` | 1,420 | 35.8% |
| `NANO_BANANA_BESPOKE` | 1,363 | 34.4% |
| `EXCLUDED_SPECIAL` | 971 | 24.5% |
| `GEOM_3D_REPLACEMENT` | 207 | 5.2% |

## Distribution by Subcategory

| Target Pipeline | Asset Subcategory | Entries |
| :--- | :--- | ---: |
| `NANO_BANANA_BESPOKE` | `NB_CAR_LIVERY_PLAYABLE` | 573 |
| `EXCLUDED_SPECIAL` | `EXCL_HUD_UI_FRONTEND` | 399 |
| `EXCLUDED_SPECIAL` | `EXCL_SKY_DOME_HDRI` | 326 |
| `NANO_BANANA_BESPOKE` | `NB_SPONSOR_BILLBOARD_SIGN` | 309 |
| `CC0_PBR_TILING` | `CC0_DIRT` | 288 |
| `CC0_PBR_TILING` | `CC0_METAL_PAINTED` | 217 |
| `CC0_PBR_TILING` | `CC0_CONCRETE` | 193 |
| `CC0_PBR_TILING` | `CC0_WOOD_BARK` | 171 |
| `NANO_BANANA_BESPOKE` | `NB_STATIC_PROP_VEHICLE` | 125 |
| `NANO_BANANA_BESPOKE` | `NB_HORIZON_BACKDROP` | 111 |
| `CC0_PBR_TILING` | `CC0_METAL_BARE` | 111 |
| `NANO_BANANA_BESPOKE` | `NB_BESPOKE_PROP_ATLAS` | 108 |
| `EXCLUDED_SPECIAL` | `EXCL_FAKE_SHADOW_LIGHTPOOL` | 101 |
| `CC0_PBR_TILING` | `CC0_GRASS_TURF` | 96 |
| `CC0_PBR_TILING` | `CC0_METAL_RUSTY` | 81 |
| `GEOM_3D_REPLACEMENT` | `GEOM_3D_FOLIAGE_TREE` | 79 |
| `CC0_PBR_TILING` | `CC0_ASPHALT` | 63 |
| `CC0_PBR_TILING` | `CC0_RUBBER_TIRE` | 62 |
| `GEOM_3D_REPLACEMENT` | `GEOM_3D_CROWD_CARD` | 60 |
| `GEOM_3D_REPLACEMENT` | `GEOM_3D_FOLIAGE_SHRUB_REED` | 57 |
| `EXCLUDED_SPECIAL` | `EXCL_NATIVE_FX_UTILITY` | 54 |
| `NANO_BANANA_BESPOKE` | `NB_EMISSIVE_LAMP_BEACON` | 36 |
| `CC0_PBR_TILING` | `CC0_BRICK` | 35 |
| `EXCLUDED_SPECIAL` | `EXCL_UNBOUND_NO_RUNTIME_KEY` | 34 |
| `NANO_BANANA_BESPOKE` | `NB_CAR_INTERIOR_AND_PARTS` | 33 |
| `CC0_PBR_TILING` | `CC0_ROCK` | 30 |
| `CC0_PBR_TILING` | `CC0_GRAVEL` | 23 |
| `EXCLUDED_SPECIAL` | `EXCL_NATIVE_VFX_SMOKE` | 21 |
| `EXCLUDED_SPECIAL` | `EXCL_NATIVE_VFX_FIRE` | 21 |
| `NANO_BANANA_BESPOKE` | `NB_BESPOKE_FABRIC_PROP` | 18 |
| `NANO_BANANA_BESPOKE` | `NB_ROAD_SKIDMARK_DECAL` | 15 |
| `CC0_PBR_TILING` | `CC0_HAY_BALE` | 14 |
| `NANO_BANANA_BESPOKE` | `NB_BESPOKE_PLASTIC_PROP` | 13 |
| `CC0_PBR_TILING` | `CC0_MUD` | 12 |
| `CC0_PBR_TILING` | `CC0_WATER` | 11 |
| `CC0_PBR_TILING` | `CC0_GLASS_WINDOW` | 9 |
| `NANO_BANANA_BESPOKE` | `NB_BESPOKE_OTHER_PROP` | 9 |
| `EXCLUDED_SPECIAL` | `EXCL_FAKE_GROUND_LIGHTPOOL` | 9 |
| `GEOM_3D_REPLACEMENT` | `GEOM_3D_FIRE_FLAME_CARD` | 7 |
| `NANO_BANANA_BESPOKE` | `NB_HORIZON_SKYLINE_NIGHT` | 6 |
| `EXCLUDED_SPECIAL` | `EXCL_NATIVE_VFX_SPARK` | 6 |
| `NANO_BANANA_BESPOKE` | `NB_DRIVER_CHARACTER` | 5 |
| `CC0_PBR_TILING` | `CC0_SAND` | 4 |
| `GEOM_3D_REPLACEMENT` | `GEOM_3D_GRASS_PATCH_CUTOUT` | 4 |
| `NANO_BANANA_BESPOKE` | `NB_CAR_DAMAGE_DECAL` | 2 |

## Target Resolution Breakdown

| Target Resolution / Format | Entries |
| :--- | ---: |
| `1024x1024_bc7_bc5` | 973 |
| `native` | 971 |
| `2048x2048_bc7_bc5` | 686 |
| `2048x1024_or_4k_bc7` | 570 |
| `1024x1024_bc7` | 360 |
| `3d_mesh_1k_bc7` | 200 |
| `2048x2048_bc7` | 185 |
| `4096x2048_bc7` | 9 |
| `native_gpu_vfx` | 7 |

## Retail Surface Classification (`mt_surface`)

| Surface Type | Entries |
| :--- | ---: |
| `car_paint` | 621 |
| `ui` | 356 |
| `sky` | 330 |
| `metal_painted` | 288 |
| `dirt` | 288 |
| `sign_decal` | 276 |
| `concrete` | 199 |
| `wood` | 176 |
| `mixed_atlas` | 149 |
| `foliage_cutout` | 144 |
| `fake_shadow` | 122 |
| `metal_bare` | 122 |
| `backdrop` | 118 |
| `grass_ground` | 107 |
| `metal_rusty` | 97 |
| `asphalt` | 68 |
| `rubber` | 68 |
| `fx` | 60 |
| `crowd_sprite` | 60 |
| `emissive_light` | 46 |
| `fabric` | 39 |
| `brick` | 35 |
| `rock` | 30 |
| `gravel` | 23 |
| `vfx_smoke` | 21 |
| `vfx_fire` | 21 |
| `car_interior` | 18 |
| `water` | 16 |
| `other` | 16 |
| `plastic` | 14 |
| `mud` | 12 |
| `glass` | 9 |
| `vfx_spark` | 6 |
| `sand` | 4 |
| `bark` | 2 |

## Per-Archive Coverage (Tracks, Vehicles & Shared `.RES`)

| Primary Archive | Total Entries | BC7 Packed (`99e34e8`) | Bespoke Pipeline |
| :--- | ---: | ---: | ---: |
| `AFTON.TRK` | 203 | 91 | 45 |
| `AMBULA_1.CAR` | 1 | 0 | 1 |
| `ANOKA.TRK` | 310 | 138 | 115 |
| `BAXTER.TRK` | 264 | 131 | 90 |
| `BEMIDJI.TRK` | 149 | 77 | 41 |
| `BUS.CAR` | 5 | 3 | 5 |
| `COMMON.RES` | 6 | 0 | 1 |
| `CT.RES` | 562 | 562 | 562 |
| `DENNISON.TRK` | 210 | 88 | 48 |
| `DUNDAS.TRK` | 252 | 119 | 75 |
| `EAGAN.TRK` | 165 | 73 | 40 |
| `EMPTYT_1.TRK` | 3 | 0 | 1 |
| `GENESIS.RES` | 4 | 0 | 0 |
| `GILROY.TRK` | 155 | 72 | 39 |
| `HASTINGS.TRK` | 170 | 55 | 33 |
| `HEARSE.CAR` | 2 | 2 | 2 |
| `HOBBYSET.RES` | 19 | 6 | 19 |
| `HOMEBASE.TRK` | 213 | 124 | 51 |
| `KENYON.TRK` | 143 | 61 | 32 |
| `MANKATO.TRK` | 229 | 116 | 53 |
| `OVERLAYS.RES` | 23 | 0 | 0 |
| `PAINTKIT.RES` | 25 | 0 | 0 |
| `PART.RES` | 10 | 1 | 9 |
| `RACE.RES` | 163 | 24 | 41 |
| `RACEDAY.RES` | 9 | 0 | 0 |
| `SPRING_1.TRK` | 192 | 79 | 20 |
| `TAXI.CAR` | 1 | 0 | 1 |
| `TRAILER.CAR` | 2 | 2 | 2 |
| `TRAILER2.CAR` | 2 | 2 | 2 |
| `TRAILER3.CAR` | 2 | 2 | 2 |
| `TRAILER4.CAR` | 2 | 2 | 2 |
| `TRAILER5.CAR` | 2 | 2 | 2 |
| `TRKEDIT.RES` | 8 | 0 | 0 |
| `UI3D.RES` | 2 | 0 | 0 |
| `UIACTION.RES` | 21 | 0 | 0 |
| `UICAR.RES` | 289 | 0 | 0 |
| `UIEDIT.RES` | 1 | 0 | 0 |
| `UNBOUND` | 34 | 0 | 0 |
| `WELCH.TRK` | 108 | 46 | 29 |

## JSON Query Examples

```sh
# List all playable car liveries requiring bespoke remastering
jq '.entries[] | select(.subcategory == "NB_CAR_LIVERY_PLAYABLE") | {id, primary_archive, samples, target_res}' static/asset-remaster-manifest.json

# Count entries per track archive not yet BC7 packed
jq '[.entries[] | select(.bc7_packed == false) | .primary_archive] | group_by(.) | map({archive: .[0], remaining: length})' static/asset-remaster-manifest.json
```
