---
id: "09-asset-remaster-atlas"
title: "3,961-Asset Material Atlas & `pbr-layer2a` Commit Log"
sidebar_position: 9
description: "Statistical breakdown of all 3,961 textures/materials in `eod-recomp-shadows/docs/asset_remaster_manifest.csv` plus the implemented `pbr-layer2a` milestone commits ahead of `main`. Full JSON at [`/asset-remaster-manifest"
tags: ["generated-from-csv", "reference"]
---

# 3,961-Asset Material Atlas & `pbr-layer2a` Commit Log

> **What this page is:** Statistical breakdown of all 3,961 textures/materials in `eod-recomp-shadows/docs/asset_remaster_manifest.csv` plus the implemented `pbr-layer2a` milestone commits ahead of `main`. Full JSON at [`/asset-remaster-manifest.json`](pathname:///asset-remaster-manifest.json).
> **Applies to:** `eod-recomp-shadows` (`pbr-layer2a`).
> **Related:** [PBR & Shadows Rendering System](../03-systems/03-rendering-pbr-and-shadows.md) · [Wreckfest 2 Deep Audit](11-pbr-deep-audit.md)

## Implemented `pbr-layer2a` Milestones

| Commit | Date | Milestone |
| :--- | :--- | :--- |

## Material Atlas Distribution (3,961 Entries, 1,878 BC7 Packed)

| Target Pipeline | Entries | Share |
| :--- | ---: | ---: |
| `CC0_PBR_TILING` | 1,420 | 35.8% |
| `NANO_BANANA_BESPOKE` | 1,363 | 34.4% |
| `EXCLUDED_SPECIAL` | 971 | 24.5% |
| `GEOM_3D_REPLACEMENT` | 207 | 5.2% |

## Distribution by Subcategory

| Pipeline | Subcategory | Entries |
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

## Per-Archive Coverage (14 Tracks, 37 Vehicles & Shared `.RES`)

| Primary Archive | Total | BC7 Packed (`99e34e8`) | Bespoke |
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

## Querying the 3,961-Row JSON Manifest

```sh
jq '.entries[] | select(.subcategory == "NB_CAR_LIVERY_PLAYABLE") | {id, primary_archive, samples, target_res}' static/asset-remaster-manifest.json
```
