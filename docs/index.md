---
slug: /
sidebar_position: 1
title: Eve of Destruction Developer & Modding Wiki
description: Structured 5-track game engineering, proprietary format, modding, and Context7 MCP documentation for Test Drive Eve of Destruction Remastered.
hide_table_of_contents: true
---

import TdeodHub from '@site/src/components/TdeodHub';

<TdeodHub />

---

## How To Read This Wiki

This site follows a **5-track progressive structure** built simultaneously for human engineers/modders and **Context7 MCP** AI coding agents:

| Track | Purpose | Best Starting Page |
| :--- | :--- | :--- |
| **1. Start Here** | Mental model, end-to-end architecture, task router, first build | [Project Overview](01-start-here/01-project-overview.md) · [Documentation Map](01-start-here/03-documentation-map.md) |
| **2. How-To Guides** | Copy-pasteable recipes (Decomp, MCP QA, Modding, Blender, NASCAR ISO conversion, Hosting) | [NASCAR ISO → EOD Pipeline](02-guides/05-nascar-iso-to-eod-pipeline.md) · [Infrastructure & Self-Hosting](02-guides/06-infrastructure-and-self-hosting.md) |
| **3. Engine Systems** | Ordered architecture manuals from Core/Cooker → PS2/Plume → PBR → Cars → Tracks → AI/Modes → Online → UI/Paint → NASCAR | [Core Engine & Cooker](03-systems/01-core-memory-and-cooker.md) · [PS2 to Plume Rendering](03-systems/02-rendering-ps2-to-plume.md) |
| **4. Proprietary Formats** | Dedicated byte-level specification for every retail, cooked, PBR, mod, skin, audio & save format | [`0TSR` Archives](04-formats/01-0tsr-archives.md) · [`EODCOOK` v9](04-formats/02-eodcook-native-assets.md) |
| **5. Codebase & Data Reference** | Auto-generated file-by-file annotated directories (`src/`, `runtime/`, `tools/`), CMake/ctests, symbols/HLE, 13,890-function census, 3,961-asset atlas | [`src/` File Directory](05-reference/01-src-file-directory.md) · [Decomp Modules & Symbols](05-reference/05-decomp-modules-and-symbols.md) |
