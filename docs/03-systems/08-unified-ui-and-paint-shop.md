---
id: "08-unified-ui-and-paint-shop"
title: "Unified Play Hub & 3D Paint Shop (`runtime/ui/` & `src/paint_*`)"
sidebar_position: 8
description: "Clean, distilled engineering manual for the native Unified Play Hub (which eliminates 100% of legacy PS2 retail menus) and the 3D Paint Shop / Garage / Vinyl / Livery ecosystem. Replaces ~650 KB of internal sprint/resear"
tags: ["authored-code-verified", "systems"]
---

# Unified Play Hub & 3D Paint Shop (`runtime/ui/` & `src/paint_*`)

> **What this page is:** Clean, distilled engineering manual for the native Unified Play Hub (which eliminates 100% of legacy PS2 retail menus) and the 3D Paint Shop / Garage / Vinyl / Livery ecosystem. Replaces ~650 KB of internal sprint/research specs with the exact implemented architecture and verification contracts.
> **Applies to:** `eod-recomp` (`main`).
> **Primary source files:** `runtime/ui/{frontend,play_ui,menu_screens,online_screens,workshop_ui,dares_page,race_screens,results_screen,paint_place_view,overlay}.{h,cpp}`, `src/paint_{studio,library,gallery_client}.{h,cpp}`, `src/paint_{uv_domain,projection,sheet,interior,network_raster,group_store}.h`, `src/vinyl_{library,packs}.{h,cpp}`, `src/ui_menu_engine.{h,cpp}`.
> **Prerequisites:** [Online Multiplayer, Joint Play & Streaming](07-online-joint-play-and-streaming.md).

## 1. Unified Play Hub & Complete Legacy Menu Elimination

### Core Architectural Contract
- **Single source of truth:** `eod.exe` / `Eve of Destruction.app` boots directly into `runtime/ui/frontend.cpp` (`home_hub`). Legacy `eodsetup.exe` is retired.
- **Zero legacy menu fallthroughs:** Every retail PS2 menu (main menu, settings, car/track pickers, post-race, pause `0x00116558`, Career Eve list `0x003711E8`, split-screen) is replaced natively rather than hidden or puppeted. Every boundary transition (race finish, mid-match quit, disconnect, Career exit, stuck-load recovery) routes cleanly back into the Unified Play Hub.
- **Full catalog parity across modes:** Exposes 100% of original cars, tracks, eligible modes per track (including Detention, Wrangling, Red Rover, 30 Dares, 8 Feats, and cut events), plus AI difficulty across Solo, 2–4P Split-Screen, Online, and Dare Mode.
- **Accessibility & UX invariants:** Plain-English labels, dedicated Cheats tab separate from Mods, Menu Music defaulting to `10%` shuffled across all tracks with independent sliders, text scaling up to `200%`, high-contrast mode, non-color-only warnings, and full Mouse + Keyboard + DualShock/DualSense/Xbox gamepad parity.

### Key `runtime/ui/` Screen Modules

| Module | Screen / Responsibility |
| :--- | :--- |
| `frontend.{h,cpp}` & `play_ui.{h,cpp}` | Top-level Unified Play Hub shell, home cards (`home_card:*`), Solo/Quick Race setup |
| `local_play.{h,cpp}` & `quick_eve.{h,cpp}` | 2–4P Split-Screen setup and Quick Eve playlist builder |
| `online_screens.{h,cpp}` & `src/ui_online_hub.{h,cpp}` | Online lobby tabs (`Race`, `Eve`, `Players`, `Rules`, `Lobby`), Garage Code entry, spectator controls |
| `dares_page.{h,cpp}` | All 30 Dares, 8 Feats, and restored cut events with completion tracking |
| `workshop_ui.{h,cpp}` & `mod_manager.{h,cpp}` | In-game Workshop browser (`catsandsoup/eod-mods`), download queue, load order & conflict badges |
| `race_screens.{h,cpp}` & `results_screen.{h,cpp}` | Native Pause menu (`RaceShowOriginalMenu` replacement) and post-race results/rematch flow |
| `setup_screen.{h,cpp}` & `overlay.{h,cpp}` | First-launch ISO finder (`Find my copy`), live resolution/FOV/audio/accessibility settings, Verbose Mode |
| `crisp.{h,cpp}`, `page_kit.{h,cpp}`, `screen_kit.h` | Shared DPI-aware crisp rendering primitives, focus navigation, dialog pickers (`option:0..N`) |

## 2. 3D Paint Shop & Livery Ecosystem (`src/paint_*`, `src/vinyl_*`)

```text
  [Mouse / Keyboard / Gamepad Input] (runtime/ui/paint_shop_input.h)
                 |
                 v
  paint_studio.cpp + paint_place_view.cpp
  - 3D orbit camera around decoded .CAR body (native_garage_scene.h)
  - Screen-space or UV-space brush strokes, fills, decals, racing numbers, vinyl layers
  - Symmetry mirroring, layer ordering, undo/redo stack, interior dye (paint_interior.h)
                 |
                 v
  paint_projection.h + paint_uv_domain.h + paint_sheet.h
  - Projects 3D strokes/decals strictly onto editable body UV mesh
  - Keeps presentation room & wheels outside editable UV fingerprint
                 |
        +--------+------------------------+-------------------------+
        |                                 |                         |
        v                                 v                         v
  Local Paint Library             Online Live Race Skin      Optional Livery Gallery
  (src/paint_library.cpp)         (paint_network_raster.h    (paint_gallery_client.cpp
  Persists editable layers        -> netplay_livery.h 0x60+) -> eod_gallery_service)
  & binds via livery_id           Baked QOI-style RGBA only  Immutable .eodlivery shares
```

### Key Paint Shop Technical Guarantees
- **Exact UV isolation (`src/paint_uv_domain.h`, `src/native_garage_scene.h`):** Presentation surfaces (garage floor, room, wheels) are decoded via `eod_cooker` but kept outside the car's editable UV compatibility fingerprint so liveries remain portable across builds.
- **Vinyl packs (`src/vinyl_library.{h,cpp}`, `src/vinyl_packs.{h,cpp}`):** Supports built-in geometric/racing numbers plus Workshop `Kind::Skin` vinyl/wrap packs (e.g., NFS Carbon wraps & vinyls in `eod-mods`).
- **Deterministic verification (`paint_check` via `eod --mcp`):** Any Paint Shop change must pass `paint_check {"input":"mouse"}` AND `paint_check {"input":"controller"}` (`ok: true`), proving real input placement, undo/redo, slider control, frame-time budgets, and bit-exact match against a full canvas repaint.

## Next Steps

- **Continue Track 3 →** [NASCAR Runtime Extensions](09-nascar-runtime-extensions.md)
- **Browse every file in `runtime/ui/` →** [`runtime/` File Directory](../05-reference/02-runtime-file-directory.md)
