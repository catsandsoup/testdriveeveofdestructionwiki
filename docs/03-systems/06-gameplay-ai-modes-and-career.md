---
id: "06-gameplay-ai-modes-and-career"
title: "Gameplay Modes, Battle AI, Mutators, Restored Dares & Career"
sidebar_position: 6
description: "How the decompiled event controllers, Battle AI & explosive chicken weapons, custom Mutator Engine party modes, 30 restored Dares & cut retail events, and native Career progression work."
tags: ["authored-code-verified", "systems"]
---

# Gameplay Modes, Battle AI, Mutators, Restored Dares & Career

> **What this page is:** How the decompiled event controllers, Battle AI & explosive chicken weapons, custom Mutator Engine party modes, 30 restored Dares & cut retail events, and native Career progression work.
> **Applies to:** `SLUS_209.10` & `eod-recomp` (`main`).
> **Primary source files:** `src/decomp_{asymmetric_events,battle_ai,battle_roster,chicken_weapon,race_lifecycle,race_trailer_chain,career_garage}.{h,cpp}`, `src/battle_{bots,driver,events,navigation}.{h,cpp}`, `src/mutator_*.{h,cpp}`, `src/special_events.{h,cpp}`, `src/hle_career.{h,cpp}`.
> **Prerequisites:** [Tracks, World & Collision](05-tracks-world-and-collision.md).

## 1. Decompiled Retail Event Controllers

All core asymmetric and classic race controllers are decompiled into portable C++ verified by `EOD_DIFF=1`:

| Module | `SLUS_209.10` Entry Points | Events Covered |
| :--- | :--- | :--- |
| `decomp_asymmetric_events.{h,cpp}` | `0x00147920` (`GauntletMaster`), `0x00165D20` (`DetentionMaster`), `0x0013F780` (`KillDerbyMaster`), `0x0014B1F0` (`SoccerMaster`), `0x001645B0` (`CaptureMaster`), `0x001597E8` (`WrangleMaster`), `0x00166F48`/`0x001675C0` (`BattleMaster`) | Gauntlet (20), Detention (35), Demo/Kill Derbies (1, 7, 17, 30, 32, 33), Soccer (21), Capture (34), Wrangle (26), Battle (36) |
| `decomp_race_trailer_chain.{h,cpp}` | `RaceMaster`, `TrailerMaster`, Chain Race & Trailer Spring-Damper Tether, `0x002149E8` | Trailer Race, Chain Race, Football/Derby tether physics |
| `decomp_chicken_weapon.{h,cpp}` | `0x0017DA58..0x0017E968` | Explosive chicken ballistics (Straight / Mortar / Rain), radial blast shockwave, reload state machine, impact detonation |
| `decomp_battle_ai.{h,cpp}` & `decomp_battle_roster.{h,cpp}` | `0x001244A8` (`EveLoadContests`), `0x0012C158` (`RosterBuildEventParticipants`), `0x001116E0`, `0x00119428`, `0x00166B50` (`BattleDrawKillMessages`), `0x0020FD48` (`SceneCreateCarAndWeapons`) | Solo/AI Battle injection (4–128 AI), spawn tables, `SELECT` respawn gate, multi-class AI rosters, named kill feed |

## 2. Mutator Engine & Custom Party Modes (`src/mutator_*`)

Built on track-anchored spatial zones (`arena_center` / `spline_pct`) so every preset runs seamlessly across Homebase, all retail tracks, and custom/NASCAR tracks (`src/mutator_presets.h`):

| Preset Enum | ID | Gameplay Rules |
| :--- | :---: | :--- |
| `PRESET_STANDARD` | `0` | Standard retail event rules |
| `PRESET_TIPS_TAG` | `2` | **Tips (Hot Potato):** One car carries a lit fuse; ram another driver to pass it before detonation |
| `PRESET_INFECTION` | `3` | **Infection:** One car starts infected; every hit converts the target into the horde |
| `PRESET_DESTRUCTIONWARE` | `4` | **DestructionWare:** Rapid-fire mini-games (chicken sumo, one-hit turbo madness, raining chickens) |
| `PRESET_FIESTA_ROULETTE` | `5` | **Fiesta Roulette:** Global physics/weapon modifiers mutate every few seconds (`K_FIESTA_MODIFIER`) |
| `Battle Royale` / `Last Man` | — | Shrinking survival zone, survival AI, 0 HP elimination (`src/battle_royale.h`, `src/last_man.{h,cpp}`) |

*(Note: Enum values `1` and `6` are permanently retired to keep saved lobby/preset wire indices backward-compatible.)*

## 3. Restored Dares, Feats & Cut Retail Events (`src/special_events.{h,cpp}`)

The retail PS2 disc contains **30 Championship Dares** (including 4 hidden bonus dares), **8 Feats**, and **cut events** (such as *Stunt Man* and *Reverse Race*) that the original menus never exposed:
- `special_events::select(event, track)` injects the selected Dare/cut event into the next Eve load using the disc's own championship parser (mirroring `src/mod_tracks.h`).
- Completion is strictly honest (`<user data>/saves/dares.json`): a Dare counts as won **only** when beaten using the Dare's required car, minimum grid, and laps—even if Unlock All is enabled. Split-screen Dare wins credit all couch players.

## 4. Career Progression, Homebase & Saves (`src/hle_career.{h,cpp}`, `src/career_*.{h,cpp}`)

- **Native Career Eve Flow:** `eod-recomp` (`main`) preserves authentic Career Eves, shops, rivals, upgrades (`src/career_upgrades.{h,cpp}`), and free-roam Homebase (`0x003698E8` `HomebaseBuildMenu`, `0x0016FF70` `HomeSpawnLocation`, `0x002E2C20` `DAVMapLoadCustom` grown `0x888` roster for Malt Shop / Troy's Place).
- **Optional Wide-Open Career:** Players can unlock all events (`0x0012CAB8` `PointsRosterUnlockAll`, `0x0012CF98` `UnlockAllActionPrizes`) or buy any dealer car from day one without breaking retail save compatibility (`runtime/core/eodsave.h`).

## Next Steps

- **Continue Track 3 →** [Online Multiplayer, Joint Play & Streaming](07-online-joint-play-and-streaming.md)
- **Complete 14-track × event availability table →** [Retail Tracks & Events Reference](../05-reference/08-retail-tracks-and-events.md)
