---
slug: /
sidebar_position: 1
title: Eve of Destruction Technical Wiki
hide_table_of_contents: true
---

import TdeodHub from '@site/src/components/TdeodHub';

<TdeodHub />

---

## Corpus Scope & Branch Provenance

This wiki is the public, evidence-backed engineering corpus for **Test Drive: Eve of Destruction** (`SLUS_209.10`), designed for human contributors, modders, **Context7 MCP**, and LLM coding agents. Every page is generated or imported directly from the source repositories with SHA-256 provenance recorded in `knowledge-manifest.json`.

| Domain | Source Repository / Branch | What It Covers |
| :--- | :--- | :--- |
| **[Retail Game Data & Formats](retail/SYMBOLS_AND_HLE.md)** | `eod-recomp` (`main`) + `SLUS_209.10` | 13,890-function census, 356 named symbols, 431 HLE hooks (+ `pbr-layer2a` deltas), 14-track × event matrix, `0TSR`/`GRAF`/`SCOL`/`ILIN`/`EODCOOK` v9/`EODHTX2`, full `VALT` key rules, `.eodmod` v2, `.eodsave` `HSCM` v3, and SPU2 audio formats. |
| **[Decompiled Subsystems](decomp/DECOMP_SUBSYSTEMS.md)** | `eod-recomp` (`main`) `src/decomp_*` | 34 portable C++ decompiled modules (physics, SCOL broadphase, rigid-body, damage, Battle AI, chicken weapons, trailers, career, MMO sim) verified via `EOD_DIFF=1`. |
| **[Native Engine, UI & Online](engine/CODEBASE_AND_BUILD_MAP.md)** | `eod-recomp` (`main`) | Complete `src/` + `runtime/` + CMake/ctest map, C++20 engine & cooker architecture, 128-car grids, Online Multiplayer, Mutator party modes, restored Dares & cut events, Unified UI, Paint Shop, Relay/Gallery/Crash services, Game MCP QA tools, and v1.0–v1.2 releases. |
| **[PBR Graphics Remaster](remaster/WRECKFEST2_DEEP_AUDIT_AND_PLAN.md)** | `eod-recomp-shadows` (`pbr-layer2a`) | Implemented HDR/AgX/Karis bloom, 4K HDRI IBL, 1M-blade 3D GPU grass, volumetric dust, TAA/SSR, Hardware BC7 rollout, pre-VU1/GS delivery boundary audit, `G1–G10` MCP gates, and the 3,961-asset material atlas. |
| **[Modding, Workshop & Editor](modding/TOOLS_AND_SCRIPTS.md)** | `eod-recomp` (`main`) + `eod-recomp-shadows` + `eod-mods` | Every tool, script, Blender 4.2+ addon, dependency-free FBX 7.4 writer, Creation Kit / World Editor, Asset MCP server, Workshop distribution, NASCAR pipelines, and live published mod catalog. |

### Evidence & Retrieval Contract

- **Branch separation is strict:** Features implemented on `eod-recomp` (`main` — Native Plume Classic) are kept explicitly separate from `eod-recomp-shadows` (`pbr-layer2a` — next-gen PBR/HDR/shadows branch) and from original retail `SLUS_209.10` behavior.
- **No binaries or copyrighted game assets:** This corpus contains documentation, schemas, symbol tables, and manifests only. Never commit game executables, disc images, extracted textures, or generated `gen/rec_*.c` dumps.
- **Context7 & LLM indexing:** `context7.json` configures clean indexing of `docs/`. Programmatic agents can query [`knowledge-index.json`](pathname:///knowledge-index.json), [`asset-remaster-manifest.json`](pathname:///asset-remaster-manifest.json), [`llms.txt`](pathname:///llms.txt), or [`llms-full.txt`](pathname:///llms-full.txt).
