---
id: "03-creating-and-publishing-mods"
title: "Guide: Creating, Packing & Publishing Mods (`.eodmod` & Workshop)"
sidebar_position: 3
description: "Complete zero-ambiguity workflow for authoring a mod, packaging it into a deterministic `.eodmod` v2 archive, testing it against fault-injected mirrors, and publishing it to `catsandsoup/eod-mods` so every player's game "
tags: ["authored-code-verified", "guides"]
---

# Guide: Creating, Packing & Publishing Mods (`.eodmod` & Workshop)

> **What this page is:** Complete zero-ambiguity workflow for authoring a mod, packaging it into a deterministic `.eodmod` v2 archive, testing it against fault-injected mirrors, and publishing it to `catsandsoup/eod-mods` so every player's game automatically receives the update.
> **Applies to:** `eod-recomp` (`main`) & `catsandsoup/eod-mods`.
> **Primary source files:** `runtime/mods/mod_types.h`, `runtime/mods/mod_package.h`, `runtime/mods/mod_library.cpp`, `src/workshop_service.cpp`, `tools/native_kit/eod_kit_cli.cpp`, `eod-mods/.github/workflows/publish.yml`.
> **Prerequisites:** [Quick-Start Build](../01-start-here/04-quick-start-build.md).

## 1. Mod Package Structure (`.eodmod` Schema v2)

Prepare a clean staging directory with your mod files (never bundle retail disc files—reference them by SHA-256 in `retail_refs` instead):

```text
my_mod_dir/
├── mod.json          # Schema v2 manifest (becomes USTAR member 0)
├── preview.png       # Optional preview thumbnail (becomes member 1)
└── content/          # Every file under content/ overlays onto the game's LayeredVfs
    └── DATA/
        └── TRK/
            └── MYTRACK.TRK
```

### Valid `mod.json` Example (`runtime/mods/mod_types.h`)

```json
{
  "schema": 2,
  "id": "3d803e9548f55962259b12c7e3d86910",
  "version": 1,
  "kind": "track",
  "title": "My Custom Speedway",
  "author": "CreatorName",
  "description": "Town, State. Short two-line summary (~90 chars shown in Workshop tiles).",
  "tags": ["oval", "dirt"],
  "game_min": "1.2.0",
  "depends": [],
  "retail_refs": []
}
```

**Strict validation invariants (`validate_manifest` in `runtime/mods/mod_package.cpp`):**
- `id`: 32 lowercase hex characters, permanent across all future versions.
- `version`: integer `>= 1`. **Always bump `version`** when bytes change—`eod::mods::Library::install()` refuses different bytes under an existing version number and players will never auto-update.
- `kind`: one of `"track"`, `"car"`, `"skin"`, `"mode"`, `"gameplay"`, `"texture"`, `"music"`, `"audio"`, `"interface"`. Cosmetic kinds (`skin`, `texture`, `music`, `audio`, `interface`) remain active even when a player disables "Allow gameplay mods".
- Caps: `<= 100,000` files, `<= 8 GiB` total, forward-slash relative paths only (no `..`, no symlinks, no absolute paths).

## 2. Pack & Validate Locally

Use either `build/eod --agent` or `eod::mods::write_package` (packs with `mtime = 0` so output `.eodmod` files are **byte-identical** for identical inputs):

```sh
# Pack into a deterministic USTAR .eodmod archive
./build/eod --agent mod_pack '{"src":"my_mod_dir","out":"3d803e9548f55962259b12c7e3d86910-v1.eodmod"}'

# Verify manifest, SHA-256s, and path safety
./build/eod --agent mod_check '{"path":"3d803e9548f55962259b12c7e3d86910-v1.eodmod"}'

# Test inside the real game with your mod mounted
./build/eod --agent game_launch '{"mods":["3d803e9548f55962259b12c7e3d86910-v1.eodmod"],"race":{"mode":"action","track":"My Custom Speedway","event":"Demo Derby","car":"Hurricane","ai":11,"laps":3}}'
```

## 3. Capture Workshop Hero & Tile Artwork (New Mods Only)

Workshop tiles require two clean screenshots stored under `eod-mods/art/<mod_id>/`:
- **`hero.jpg`** — `1920×1080`, in-game free-camera shot with zero HUD/text (note: Workshop UI covers the lower band with tiles and the left edge with the title; for NASCAR tracks composite the disc USA map + star at upper right `x=1290, y=150, width=580`).
- **`tile.jpg`** — `640×360` card thumbnail (for NASCAR tracks, matches the package's `preview.png`).

Capture recipe via `eod --mcp`:
1. `game_launch` with 31 AI on the track.
2. Pause simulation: `game_command {"request":{"cmd":"sim","op":"pause"}}`.
3. Query car positions (`race.cars`) and move `freecam` ahead of the player's car (free camera automatically hides the HUD).
4. Capture via `game_command {"request":{"cmd":"screenshot","path":"hero.png"}}` and convert to `hero.jpg` / `tile.jpg`.

## 4. Publish to `catsandsoup/eod-mods` (Automated GitHub Release Pipeline)

```sh
# 1. Pull latest catalog (other contributors/sessions may have published)
git -C /path/to/eod-mods pull --rebase

# 2. Register the new/updated .eodmod into catalog.json + files/
#    Refuses missing hero/tile art, missing player changelog, or unchanged version!
./build/tools/native_kit/eod_kit_cli workshop \
  /path/to/eod-mods \
  2026-12-28 \
  "Updated racing line and night lighting." \
  /path/to/3d803e9548f55962259b12c7e3d86910-v2.eodmod

# 3. For a brand-new mod only: add its 32-char id to a collection & shelf in catalog.json

# 4. Commit and push
git -C /path/to/eod-mods add -A
git -C /path/to/eod-mods commit -m "Publish My Custom Speedway v2"
git -C /path/to/eod-mods push origin main
```

### What Happens Automatically After `git push` (`eod-mods/.github/workflows/publish.yml`)
1. GitHub Actions checks **every single SHA-256** in `catalog.json` (every `.eodmod` under `files/`, every `hero.jpg`, and every `tile.jpg`) using `sha256sum --check`.
2. Any new `.eodmod` files not yet attached to the `files` GitHub Release are uploaded automatically via `gh release upload files "files/$f"`.
3. Every player's game queries `catalog.json` and downloads from the 3-tier mirror chain:
   1. `https://github.com/catsandsoup/eod-mods/releases/download/files/` (primary bulk bandwidth)
   2. `https://catsandsoup.github.io/eod-mods/files/` (GitHub Pages fallback while release upload finishes)
   3. `https://raw.githubusercontent.com/catsandsoup/eod-mods/main/files/` (final fallback)

### Publishing Rules & Safety Verification
- **Never overwrite an existing published file:** Always ship a higher version. To retract a broken version, set `"withdrawn": true` in `catalog.json`.
- **GitHub Pages 1 GB budget:** When `eod-mods/files/` approaches ~700 MB, remove old superseded versions from `files/` (leaving them attached to the GitHub Release and marked withdrawn if needed).
- **Verify live end-to-end:** Confirm `publish.yml` is green, `curl -sL https://catsandsoup.github.io/eod-mods/catalog.json` reflects the new version, the downloaded release asset matches the listed SHA-256, and an older install auto-updates in `build/eod`.
- **Fault-injection testing:** Point the game at a local server with `EOD_WORKSHOP_URL=http://127.0.0.1:<port>/catalog.json` to test mirror fallbacks, truncated downloads, and resume behavior.

## Next Steps

- **Want to build tracks or cars in Blender first? →** [Guide: Tracks & Cars in Blender](04-tracks-and-cars-in-blender.md)
- **Want to convert NASCAR tracks & cars? →** [Guide: NASCAR ISO → EOD Pipeline](05-nascar-iso-to-eod-pipeline.md)
- **Full `.eodmod` binary spec →** [Mods, Liveries & Saves Formats](../04-formats/08-mods-liveries-and-saves.md)
