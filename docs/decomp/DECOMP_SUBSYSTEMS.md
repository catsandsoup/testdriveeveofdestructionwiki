---
id: "DECOMP_SUBSYSTEMS"
title: "Decompiled SLUS_209.10 Subsystems & Parity Harness"
tags: ["decomp", "extracted-from-code", "subsystems-and-parity"]
---

# Decompiled SLUS_209.10 Subsystems & Parity Harness

Complete inventory of portable C++ decompilations under `src/decomp_*` in `eod-recomp` (`main`) and the `EOD_DIFF=1` bit-exact equivalence verification harness (`runtime/core/diff_harness.h`).

## Bit-Exact Verification (`EOD_DIFF` Harness)

Every decompiled entry point is registered as `wrap` in `config/hle.txt` and routed through `diff_run(addr, replacement, f_XXXXXXXX_orig, flags)`:

```text
diff_harness.h - proves a readable C++ replacement equivalent to the recompiled original on
live game state (docs/DECOMPILATION.md).

A replaced function is registered in config/hle.txt as `wrap` and defined as
extern "C" void f_XXXXXXXX(void) { diff_run(0xXXXXXXXX, replacement, f_XXXXXXXX_orig); }
Without EOD_DIFF the replacement simply runs. With EOD_DIFF=<hex addr,...> or EOD_DIFF=all,
sampled calls (EOD_DIFF_EVERY=N, default 1) run the original and the replacement from the same
state and compare what a caller can observe:
- $v0 (and $v1 / $f0 with kDiffRet64 / kDiffFloatRet), callee-saved $s0-$s7, $gp, $sp,
$fp, $ra and $f20-$f31
- guest RAM (the low EOD_DIFF_RAM_MB, default 64, and the stack region above the caller's
$sp), the scratchpad and VU0 registers and memory
Dead stack below the caller's $sp and caller-saved registers are not compared (callers never
read them). The original's results are kept, so a mismatch never changes the game.
EOD_DIFF_REPLAY=<hex addr>:<n>,... checks each checked call of those functions n more times from
the same recorded entry state (deterministic replay; counted as "replayed").
Interrupt delivery is held during a checked call (the recompiled code delivers pending
interrupts at loop back-edges; a replacement moves those points, see docs/DECOMPILATION.md).
Limits: the function must not touch hardware (DMA kicks, GS/VIF registers, IOP), and host-side
state in other wrapped functions it calls is advanced twice.
```

## Decompiled Modules (16 header/source pairs + 2 source-only)

| Module | Covered `SLUS_209.10` Addresses | Summary |
| :--- | :--- | :--- |
| `src/decomp_asymmetric_events.{h,cpp}` | `0x00125388`, `0x0012A270`, `0x0012E7D0`, `0x0012E870`, `0x0012F4F0`, `0x00138178` (+78 more) | decomp_asymmetric_events.h - Behaviorally exact, portable C++ decompilation of SLUS_209.10's asymmetric event controllers and remaining BattleMaster lifecycle callees (Wave 3A: w3a-asymmetric-events): |
| `src/decomp_battle_ai.{h,cpp}` | `0x0012F4F0`, `0x00166B00`, `0x001671E8`, `0x001673B8`, `0x001675C0`, `0x00167658` (+16 more) | decomp_battle_ai.h - Decompiled EE Battle Mode spawn table, respawn pose lookup, SELECT respawn delay gate, initial car grid placement, per-frame BattleMaster update, and AICar per-frame update from SLUS_209.10. |
| `src/decomp_battle_roster.{h,cpp}` | `0x001116E0`, `0x00112408`, `0x00119058`, `0x00119428`, `0x0011B8C8`, `0x0011DC30` (+35 more) | decomp_battle_roster.h - Behaviorally exact C++ decompilation of SLUS_209.10's battle roster, event table loader, kill feed, and scene vehicle/weapon factory: counterpart so EOD_DIFF proves bit-exact equivalence while preserving all |
| `src/decomp_career_garage.{h,cpp}` | `0x0012F4F0`, `0x002DD1C8`, `0x002DD448`, `0x002DD4E0`, `0x002DE288`, `0x002DED18` (+29 more) | decomp_career_garage.h - Bit-exact C++ decompilation entry points for Task T8: Career Unlocks, Dealership, Extended Garage & Part Upgrades (SLUS_209.10). against the recompiled original while preserving all mod hooks in |
| `src/decomp_chicken_weapon.{h,cpp}` | `0x0012E870`, `0x0012F3C8`, `0x00177348`, `0x00178DB0`, `0x00179A08`, `0x0017AF58` (+30 more) | decomp_chicken_weapon.h - Native C++ decompilation of SLUS_209.10's explosive chicken weapon subsystem (0x0017DA58..0x0017E968): radial blast shockwave, ballistic launch regimes (Straight / Mortar / Rain), reload cooldown state |
| `src/decomp_graphics_env.{h,cpp}` | `0x0012E870`, `0x00211150`, `0x00221B18`, `0x00221CC8`, `0x00221D08`, `0x00221D48` (+92 more) | decomp_graphics_env.h - Decompiled EE graphics environment, lighting, camera/viewport, and texture-slot distance functions from SLUS_209.10. struct offsets, and EOD_DIFF verification wiring list (config/hle.txt + CMakeLists.txt). |
| `src/decomp_hud_audio_cam.{h,cpp}` | `0x001194C0`, `0x00119620`, `0x00119780`, `0x001197E0`, `0x00119888`, `0x001198F8` (+196 more) | decomp_hud_audio_cam.h - Bit-exact C++ decompilation of SLUS_209.10 HUD rows, modal menu runner, camera director update, engine audio loader/mixer, and transmission shift-table builder (Task T9). |
| `src/decomp_mmo_broadphase_scol.{h,cpp}` | `0x00128ED0`, `0x00176710`, `0x001793B8`, `0x00189E80`, `0x00189F50`, `0x0018D878` (+31 more) | decomp_mmo_broadphase_scol.h - Behaviorally exact C++ decompilation of SLUS_209.10's spatial broadphase, SCOL static/dynamic ground sampling, post-physics contact flush, deferred event dispatch, and snapshot/replay |
| `src/decomp_mmo_entity_physics.{h,cpp}` | `0x00177CA0`, `0x0017B708`, `0x00199478`, `0x0019A030`, `0x0019A1C0`, `0x0019A5A0` (+6 more) | decomp_mmo_entity_physics.h - Behaviorally exact, portable C++ decompilation of 5 hot physics/collider/rigid-body callees of DynamicEntitiesPhysicsStep (0x00177CA0) from SLUS_209.10: |
| `src/decomp_mmo_sim.{h,cpp}` | `0x00177718`, `0x001779C0`, `0x00177B40`, `0x00177CA0`, `0x00178258`, `0x001792E8` (+22 more) | decomp_mmo_sim.h - Behaviorally exact C++ decompilation of SLUS_209.10's authoritative simulation core inside WorldStepTick (0x00177718) — the pure headless dedicated-server physics, collision broadphase/quadtree, snapshot |
| `src/decomp_online_sim.{h,cpp}` | `0x0012D6A0`, `0x001380B0`, `0x00138170`, `0x00165E10`, `0x00165EF0`, `0x00173120` (+29 more) | decomp_online_sim.h - Decompiled EE online simulation-step, active driver switch, 6-byte human input replay recorder, and DetentionMaster participant setup functions from SLUS_209.10. |
| `src/decomp_physics_collision.{h,cpp}` | `0x0013B0D0`, `0x001741C0`, `0x001741D8`, `0x001766E8`, `0x001767A8`, `0x00179868` (+37 more) | decomp_physics_collision.h - Decompiled EE out-of-bounds recovery countdown, timed-damage feat / race director update, wheel ground query, and vehicle physics step + dual-probe wheel ground sampler from SLUS_209.10. |
| `src/decomp_race_lifecycle.{h,cpp}` | `0x00105E90`, `0x00105FF8`, `0x00106900`, `0x0010BBA0`, `0x00114020`, `0x00114358` (+137 more) | decomp_race_lifecycle.h - Decompiled EE race lifecycle, countdown, RNG seeding, crash-orbit pause, and Eve event-completion functions from SLUS_209.10. counterpart so EOD_DIFF can prove bit-exact equivalence while existing netplay, |
| `src/decomp_race_trailer_chain.{h,cpp}` | `0x0011C7B0`, `0x0011DF78`, `0x00120C50`, `0x00120D10`, `0x0012A270`, `0x0012DC30` (+107 more) | decomp_race_trailer_chain.h - Decompiled RaceMaster (FootballMaster / DemoDerbyMaster), TrailerMaster, Chain Race & Trailer Spring-Damper Tether, Hitch Detach/Reglue, and 002149E8 (TrackRenderTeardown / legacy DetachTrailer hook) from SLUS_ |
| `src/decomp_session_eve.{h,cpp}` | `0x00109D58`, `0x0010A2F8`, `0x0010AF28`, `0x0010AFA0`, `0x00112D10`, `0x00112D48` (+216 more) |  |
| `src/decomp_vehicle_interactions.{h,cpp}` | `0x00177348`, `0x0017AF80`, `0x0017CA38`, `0x0017CF28`, `0x00189648`, `0x00189B00` (+28 more) | decomp_vehicle_interactions.h - Behaviorally exact, portable C++ decompilation of SLUS_209.10 vehicle interaction, deformation, visual damage/smoke, and contest credit/impairment functions (Wave 3A FR-INT-1): |
| `src/decomp_ghost_race.cpp` | `0x00117A68`, `0x00117CF0`, `0x00118348`, `0x00119238`, `0x002CE138`, `0x002CE180` (+2 more) | decomp_ghost_race.cpp - ghost race manager (global block at 0x00437DA8) rebuilt as C++. GhostSetupSlots 0x00117CF0(wd, mode_arg), called once by GhostBegin 0x00118348: for each setup record i: ghost[i] = running ghost index if the record is |
| `src/decomp_vehicle_control.cpp` | `0x0013B0D0`, `0x0013C2B0`, `0x0013E490`, `0x001741C0`, `0x00176768`, `0x00176798` (+29 more) | decomp_vehicle_control.cpp - readable, bit-exact C++ replacements for vehicle control, scalar damage, human driver update (turbo boost & weapon trigger), and car-to-car solved contact impulse dispatch (SLUS_209.10). 0x0018AA68  CarSetBrake( |

## Subsystem Details

### `decomp_asymmetric_events`

```text
decomp_asymmetric_events.h - Behaviorally exact, portable C++ decompilation
of SLUS_209.10's asymmetric event controllers and remaining BattleMaster
lifecycle callees (Wave 3A: w3a-asymmetric-events):

0x00147920  GauntletMaster::GauntletMaster      (event 20)
0x00165D20  DetentionMaster::DetentionMaster    (event 35; complements 0x00165E10)
0x0013F780  KillDerbyMaster::KillDerbyMaster    (events 1, 7, 17, 30, 32, 33)
0x0014B1F0  SoccerMaster::SoccerMaster          (event 21)
0x001645B0  CaptureMaster::CaptureMaster        (event 34)
0x001597E8  WrangleMaster::WrangleMaster        (event 26)
0x00166F48  BattleMaster::participantKilled     (event 36)
0x001675C0  BattleMaster::respawn               (event 36)

Each entry point is registered as `wrap` in config/hle.txt and runs through
diff_run() against its recompiled f_XXXXXXXX_orig() counterpart so EOD_DIFF
proves bit-exact equivalence while keeping pure controller layouts free of
graphics/audio/UI dependencies (NFR-5).
```

**Referenced addresses:** `0x00125388`, `0x0012A270`, `0x0012E7D0`, `0x0012E870`, `0x0012F4F0`, `0x00138178`, `0x0013A950`, `0x0013ABF0`, `0x0013D2F8`, `0x0013EA08`, `0x0013F780`, `0x00147920`, `0x00147AF0`, `0x00149A10`, `0x00149BF8`, `0x00149C20`, `0x00149F08`, `0x00149F90`, `0x0014A0E8`, `0x0014A1C8`, `0x0014B1F0`, `0x0014ED38`, `0x0014FE40`, `0x00151408`, `0x00151700`, `0x00151768`, `0x00151878`, `0x00151958`, `0x00151BA0`, `0x001597E8`, `0x00159B60`, `0x00159BA0`, `0x0015A4E8`, `0x0015A678`, `0x001645B0`, `0x00164A78`, `0x00164E60`, `0x001653D8`, `0x001657D0`, `0x00165B80`, `0x00165D20`, `0x00165E10`, `0x00165E88`, `0x00165F08`, `0x00166468`, `0x00166480`, `0x00166708`, `0x00166A38`, `0x00166F48`, `0x001673B8`, `0x001675C0`, `0x00167E30`, `0x00176768`, `0x00178DB0`, `0x00179A08`, `0x00189F50`, `0x0018A968`, `0x001BBED0`, `0x001BC2B0`, `0x001BC2C0`, `0x001BC328`, `0x001D8F58`, `0x001D95D0`, `0x001DA018`, `0x001DA528`, `0x00201368`, `0x00201848`, `0x002018E0`, `0x00211D88`, `0x00212600`, `0x00212778`, `0x00331E48`, `0x00355290`, `0x0039BB28`, `0x0039BD68`, `0x003A3CC8`, `0x003A5FD0`, `0x003A7068`, `0x003F3DF0`, `0x003F4B08`, `0x003F5238`, `0x003F5E28`, `0x003F7238`, `0x003F7448`

**Declared entry points:**

```cpp
void f_00147920(void);
void f_00147AF0(void);
void f_00149A10(void);
void f_00149BF8(void);
void f_00149C20(void);
void f_00149F08(void);
void f_00149F90(void);
void f_0014A0E8(void);
void f_00165D20(void);
void f_00165E88(void);
void f_00165F08(void);
void f_00166468(void);
void f_00166480(void);
void f_00166708(void);
void f_0013F780(void);
void f_0014B1F0(void);
void f_001645B0(void);
void f_001597E8(void);
void f_00159B60(void);
void f_00164E60(void);
```

### `decomp_battle_ai`

```text
decomp_battle_ai.h - Decompiled EE Battle Mode spawn table, respawn pose
lookup, SELECT respawn delay gate, initial car grid placement, per-frame
BattleMaster update, and AICar per-frame update from SLUS_209.10.

Each entry point runs through diff_run() against its recompiled f_XXXXXXXX_orig()
counterpart so EOD_DIFF can prove bit-exact equivalence while preserving all
Battle bot, creator map spawn, online host respawn, and developer hooks in
src/battle_bots.cpp, src/battle_driver.cpp, src/hle_dev_career.cpp, and
src/netplay_session.cpp.

Full instruction-level ledger & struct maps: docs/DECOMP_BATTLE_AI.md.
```

**Referenced addresses:** `0x0012F4F0`, `0x00166B00`, `0x001671E8`, `0x001673B8`, `0x001675C0`, `0x00167658`, `0x00167A88`, `0x00167B98`, `0x00167C70`, `0x00167D58`, `0x00179A08`, `0x001877C8`, `0x001A2528`, `0x001A2948`, `0x001A2D20`, `0x001B63E8`, `0x001D8F58`, `0x00201938`, `0x00212600`, `0x00331DF0`, `0x003A6130`, `0x003D0000`

**Declared entry points:**

```cpp
void eod_battle_001671E8(void);
void eod_battle_001673B8(void);
void eod_battle_00167A88(void);
void eod_battle_00167C70(void);
void eod_battle_00167D58(void);
void eod_battle_001A2D20(void);
```

### `decomp_battle_roster`

```text
decomp_battle_roster.h - Behaviorally exact C++ decompilation of SLUS_209.10's
battle roster, event table loader, kill feed, and scene vehicle/weapon factory:

0x001244A8  EveLoadContests               (wrapped in src/battle_events.cpp)
0x0012C158  RosterBuildEventParticipants  (wrapped in src/battle_bots.cpp)
0x001116E0  RosterResolveCarDescriptions  (wrapped in src/battle_bots.cpp)
0x00119428  HudGetParticipantDisplayName  (wrapped in src/battle_bots.cpp)
0x00166B50  BattleDrawKillMessages        (wrapped in src/battle_bots.cpp)
0x0020FD48  SceneCreateCarAndWeapons      (wrapped in src/battle_bots.cpp)

Each entry point runs through diff_run() against its recompiled f_XXXXXXXX_orig()
counterpart so EOD_DIFF proves bit-exact equivalence while preserving all
Battle (4 AI / 8 AI), custom-map, mutator, and online netplay hooks.
```

**Referenced addresses:** `0x001116E0`, `0x00112408`, `0x00119058`, `0x00119428`, `0x0011B8C8`, `0x0011DC30`, `0x0011DC50`, `0x0011DC70`, `0x0011F378`, `0x00123B98`, `0x001244A8`, `0x00124870`, `0x0012A220`, `0x0012A270`, `0x0012A2F0`, `0x0012A368`, `0x0012A460`, `0x0012A560`, `0x0012C158`, `0x0012E870`, `0x0013D460`, `0x0013D480`, `0x00166B50`, `0x0020FD48`, `0x00212778`, `0x00217DF0`, `0x0021C2F8`, `0x0021C338`, `0x00227EE8`, `0x002CE180`, `0x002DE1C0`, `0x00331DF0`, `0x00331E48`, `0x003A5FD0`, `0x003A7068`, `0x003A72D8`, `0x003A778C`, `0x003A7E80`, `0x003D1A98`, `0x004063C0`, `0x00437F9C`

**Declared entry points:**

```cpp
void eod_battle_001244A8(void);
void eod_battle_0012C158(void);
void eod_battle_001116E0(void);
void eod_battle_00119428(void);
void eod_battle_00166B50(void);
void eod_battle_0020FD48(void);
```

### `decomp_career_garage`

```text
decomp_career_garage.h - Bit-exact C++ decompilation entry points for Task T8:
Career Unlocks, Dealership, Extended Garage & Part Upgrades (SLUS_209.10).

Each entry point runs through diff_run() so EOD_DIFF can verify 0 mismatches
against the recompiled original while preserving all mod hooks in
src/hle_career.cpp and src/career_upgrades.cpp.
```

**Referenced addresses:** `0x0012F4F0`, `0x002DD1C8`, `0x002DD448`, `0x002DD4E0`, `0x002DE288`, `0x002DED18`, `0x002DFC68`, `0x002DFDF8`, `0x002DFE38`, `0x002DFF98`, `0x002E0F10`, `0x002E1380`, `0x002E1560`, `0x002E1870`, `0x002E1960`, `0x002E1BB0`, `0x002E1BC0`, `0x002E1D48`, `0x002E1D98`, `0x002E34B0`, `0x002E35F0`, `0x002E3A90`, `0x002E3BC8`, `0x002E3D20`, `0x002E3E70`, `0x002E3EB0`, `0x002E3F20`, `0x002E5200`, `0x002E6C78`, `0x002E6EF0`, `0x00331DF0`, `0x00331E48`, `0x0039BA50`, `0x003D9398`, `0x004AAF88`

**Declared entry points:**

```cpp
void decomp_auto_shop_set_available(void);
void decomp_career_check_eve_rank_gate(void);
void decomp_career_update_rank_after_eve(void);
void decomp_career_calc_depreciation(void);
void decomp_career_get_used_value(void);
void decomp_career_part_compat_mask(void);
void decomp_career_validate_part_purchase(void);
void decomp_career_garage_get_count(void);
void decomp_career_garage_add_car(void);
void decomp_career_garage_get_tuning(void);
```

### `decomp_chicken_weapon`

```text
decomp_chicken_weapon.h - Native C++ decompilation of SLUS_209.10's explosive
chicken weapon subsystem (0x0017DA58..0x0017E968): radial blast shockwave,
ballistic launch regimes (Straight / Mortar / Rain), reload cooldown state
machine, projectile impact/detonation, weapon registry, and lifecycle helpers.

Struct offsets and named constants are exposed here so mods, online netplay,
and future authoritative MMO servers can inspect or tune weapon state cleanly
without raw magic offsets.
```

**Referenced addresses:** `0x0012E870`, `0x0012F3C8`, `0x00177348`, `0x00178DB0`, `0x00179A08`, `0x0017AF58`, `0x0017AF80`, `0x0017B020`, `0x0017B530`, `0x0017B918`, `0x0017BBC0`, `0x0017D338`, `0x0017D898`, `0x0017DA58`, `0x0017DDB0`, `0x0017DE30`, `0x0017DE78`, `0x0017DFA8`, `0x0017E000`, `0x0017E440`, `0x0017E4D8`, `0x0017E520`, `0x0017E5C8`, `0x0017E718`, `0x0017E8C0`, `0x0017E968`, `0x0017EC58`, `0x0017F4E0`, `0x0017F530`, `0x001D57A8`, `0x00212600`, `0x003C4190`, `0x003D0000`, `0x003F9528`, `0x003F9538`, `0x0048D2B4`

**Declared entry points:**

```cpp
void chicken_explosion_blast_native(void);
void chicken_launch_native(void);
void chicken_reload_start_native(void);
void chicken_impact_native(void);
```

### `decomp_graphics_env`

```text
decomp_graphics_env.h - Decompiled EE graphics environment, lighting, camera/viewport,
and texture-slot distance functions from SLUS_209.10.

See docs/DECOMP_GRAPHICS_LEDGER.md for the full function-by-function disassembly ledger,
struct offsets, and EOD_DIFF verification wiring list (config/hle.txt + CMakeLists.txt).
```

**Referenced addresses:** `0x0012E870`, `0x00211150`, `0x00221B18`, `0x00221CC8`, `0x00221D08`, `0x00221D48`, `0x00221D88`, `0x00221DC8`, `0x00221E00`, `0x002224C0`, `0x00223488`, `0x002234E0`, `0x00223520`, `0x00223548`, `0x002235D8`, `0x002235F8`, `0x00223638`, `0x00223678`, `0x002236A8`, `0x002236B0`, `0x002237D8`, `0x00223A50`, `0x00224778`, `0x00304F58`, `0x003052F0`, `0x00305350`, `0x00305360`, `0x003053C0`, `0x0030AA00`, `0x0030AA10`, `0x0034D8A0`, `0x0034E848`, `0x0034E868`, `0x0034E880`, `0x0034E8A8`, `0x0034F570`, `0x0034F5A0`, `0x00353470`, `0x00353A20`, `0x0035B3D0`, `0x0035B8B8`, `0x0035E200`, `0x0035E388`, `0x0035E3F0`, `0x0035E420`, `0x00365428`, `0x00366CD0`, `0x00366D30`, `0x0038A5D0`, `0x0038AE78`, `0x003DBAF0`, `0x003DBB3C`, `0x003DBB40`, `0x003DBB48`, `0x003DBF68`, `0x003DC064`, `0x003DC97C`, `0x003DD648`, `0x003DD650`, `0x003DD658`, `0x003DD65C`, `0x003DD6C4`, `0x003DD6CC`, `0x003E0000`, `0x003E57A8`, `0x003E57E4`, `0x003E57E8`, `0x003E57EC`, `0x00407F18`, `0x00407F20`, `0x00407F28`, `0x00407F38`, `0x00407F48`, `0x00407F58`, `0x00407FB8`, `0x00408100`, `0x00408258`, `0x00408288`, `0x004082B8`, `0x004082E8`, `0x00408318`, `0x00408348`, `0x004AE970`, `0x004B0000`, `0x004CD2E8`, `0x004CD378`, `0x004CD388`, `0x004CD474`, `0x004CD478`, `0x004D2D30`, `0x004D7C10`, `0x004D7C20`, `0x004D7C50`, `0x004D7C60`, `0x004D7C70`, `0x004D7C80`, `0x004D7C90`, `0x00FFFFFF`

**Declared entry points:**

```cpp
void eod_env_0035B3D0(void);
```

### `decomp_hud_audio_cam`

```text
decomp_hud_audio_cam.h - Bit-exact C++ decompilation of SLUS_209.10 HUD rows,
modal menu runner, camera director update, engine audio loader/mixer, and
transmission shift-table builder (Task T9).

Each entry point runs through diff_run() against its recompiled f_XXXXXXXX_orig()
counterpart so EOD_DIFF proves bit-exact equivalence while all widescreen HUD,
online Arcade auto-answer, 360 showroom orbit camera, and NASCAR ESFX/transmission
hooks remain intact in their original wrapper files.
```

**Referenced addresses:** `0x001194C0`, `0x00119620`, `0x00119780`, `0x001197E0`, `0x00119888`, `0x001198F8`, `0x0011990C`, `0x00119924`, `0x00119934`, `0x00119948`, `0x00119958`, `0x00119970`, `0x001199C4`, `0x001199D4`, `0x00119A04`, `0x00119A24`, `0x00119A90`, `0x00119AC8`, `0x00119AF0`, `0x00119B00`, `0x00119B28`, `0x00119B44`, `0x00119B70`, `0x00119B80`, `0x00119B90`, `0x00119BB8`, `0x00119BC0`, `0x00119BE8`, `0x00119C20`, `0x00119C80`, `0x00119C88`, `0x00119C98`, `0x00119CE8`, `0x00119CFC`, `0x00119D10`, `0x00119D60`, `0x00119D74`, `0x00119D88`, `0x00119DA8`, `0x00119DCC`, `0x00119DDC`, `0x00119E04`, `0x00119E44`, `0x00119E58`, `0x00119E68`, `0x00119EB4`, `0x00119EC0`, `0x00119EE8`, `0x00119F40`, `0x00119FBC`, `0x00119FCC`, `0x00119FE0`, `0x00119FF0`, `0x0011A000`, `0x0011A074`, `0x0011A088`, `0x0011A0C4`, `0x0011A0E4`, `0x0011A13C`, `0x0011A174`, `0x0011A19C`, `0x0011A1AC`, `0x0011A1D4`, `0x0011A1F0`, `0x0011A21C`, `0x0011A22C`, `0x0011A23C`, `0x0011A264`, `0x0011A26C`, `0x0011A294`, `0x0011A2CC`, `0x0011A32C`, `0x0011A334`, `0x0011A344`, `0x0011A394`, `0x0011A3A4`, `0x0011A3B4`, `0x0011A3C8`, `0x0011A41C`, `0x0011A430`, `0x0011A444`, `0x0011A464`, `0x0011A488`, `0x0011A4A0`, `0x0011A4C4`, `0x0011A4EC`, `0x0011A508`, `0x0011A51C`, `0x0011A544`, `0x0011A584`, `0x0011A598`, `0x0011A5AC`, `0x0011A5FC`, `0x0011A60C`, `0x0011A634`, `0x0011B960`, `0x0011C278`, `0x0011C730`, `0x0011D750`, `0x0011DA90`, `0x0011DBB0`, `0x0011DBC0`, `0x0011DBE0`, `0x0011DC30`, `0x0011DC50`, `0x0011DC70`, `0x0011DC90`, `0x0011E8C0`, `0x0012E870`, `0x0012EA98`, `0x00134D60`, `0x00134DD0`, `0x00178DA0`, `0x00179A08`, `0x00186DC8`, `0x00186E1C`, `0x00186E2C`, `0x00186E3C`, `0x00186E58`, `0x00186EC8`, `0x00186EF0`, `0x001C31A0`, `0x001C31C4`, `0x001C3204`, `0x001C3258`, `0x001C3290`, `0x001C32AC`, `0x001C32D0`, `0x001D0A98`, `0x001D10C0`, `0x001D3F98`, `0x001D4B10`, `0x001E9E78`, `0x002114D0`, `0x00237780`, `0x00238440`, `0x0023C400`, `0x0023C458`, `0x0023C4A0`, `0x0023C4A8`, `0x0023C4C4`, `0x0023C4E4`, `0x0023C500`, `0x0023C52C`, `0x0023C53C`, `0x0023C570`, `0x0023C588`, `0x0023C5A4`, `0x0023C5C4`, `0x0023C5F8`, `0x0023C624`, `0x0023C64C`, `0x0023C674`, `0x0023C69C`, `0x0023C6C0`, `0x0023C6FC`, `0x0023C724`, `0x0023C74C`, `0x0023C774`, `0x0023C79C`, `0x0023C7BC`, `0x0023C7F8`, `0x0023C818`, `0x0023C82C`, `0x0023C8D0`, `0x0023C91C`, `0x0023C934`, `0x0026D568`, `0x00270430`, `0x00270C10`, `0x00270C38`, `0x00270C64`, `0x00270C6C`, `0x00270C74`, `0x00270C90`, `0x00270CB4`, `0x00270CC0`, `0x00270CD0`, `0x00270CF0`, `0x00270CF8`, `0x00270D2C`, `0x002789B8`, `0x00278F98`, `0x0027B8F8`, `0x0027E328`, `0x0029B2D0`, `0x0029CA40`, `0x0029DC50`, `0x0029DD80`, `0x0029E138`, `0x002E2850`, `0x00331BE0`, `0x00331E48`, `0x0033C150`, `0x0039C750`, `0x003A5FD0`, `0x003A7068`, `0x003A72D8`, `0x003A7648`, `0x00400000`, `0x00490000`, `0x004A1848`

**Declared entry points:**

```cpp
void eod_hud_00119888(void);
void eod_hud_00119F40(void);
void eod_menu_00270C10(void);
void eod_cam_001C31A0(void);
void eod_audio_0023C400(void);
void eod_audio_0023C8D0(void);
void eod_audio_00186DC8(void);
```

### `decomp_mmo_broadphase_scol`

```text
decomp_mmo_broadphase_scol.h - Behaviorally exact C++ decompilation of
SLUS_209.10's spatial broadphase, SCOL static/dynamic ground sampling,
post-physics contact flush, deferred event dispatch, and snapshot/replay
entry points:

0x001D57A8  BroadphaseQueryCells
0x001ADDD0  PostPhysicsContactFlush
0x001BF3F8  SnapshotCaptureEntities
0x001BEF40  ReplayApplyEntities
0x001BFA30  IsReplayOrOverrideActive
0x00189E80  ProcessDeferredEventSlot
0x00227950  ScolQueryStaticGround
0x00227830  ScolGetSectorDynamicMask
0x00217240  QueryDynamicOverlayGround
0x00217220  GetGlobalDynamicCollisionMask

Each entry point is registered as `wrap` in config/hle.txt and runs through
diff_run() against its recompiled f_XXXXXXXX_orig() counterpart so EOD_DIFF
proves bit-exact equivalence across all scenes.

Full ledger, struct maps & STAR handoff: docs/DECOMP_MMO_BROADPHASE_SCOL.md.
```

**Referenced addresses:** `0x00128ED0`, `0x00176710`, `0x001793B8`, `0x00189E80`, `0x00189F50`, `0x0018D878`, `0x001AD270`, `0x001ADDD0`, `0x001BE9D0`, `0x001BEF40`, `0x001BF3F8`, `0x001BFA30`, `0x001BFC98`, `0x001BFCE8`, `0x001BFE08`, `0x001BFE30`, `0x001BFF18`, `0x001BFFD0`, `0x001C05F0`, `0x001D57A8`, `0x001DA388`, `0x00217220`, `0x00217240`, `0x00227768`, `0x00227830`, `0x00227950`, `0x00227AE0`, `0x002DD5B8`, `0x00331E48`, `0x003CDA8C`, `0x003CE930`, `0x003D0000`, `0x003D1C70`, `0x00400000`, `0x004853E0`, `0x0048D2B4`, `0x00496228`

**Declared entry points:**

```cpp
void f_001D57A8(void);
void f_001ADDD0(void);
void f_001BF3F8(void);
void f_001BEF40(void);
void f_001BFA30(void);
void f_00189E80(void);
void f_00227950(void);
void f_00227830(void);
void f_00217240(void);
void f_00217220(void);
```

### `decomp_mmo_entity_physics`

```text
decomp_mmo_entity_physics.h - Behaviorally exact, portable C++ decompilation
of 5 hot physics/collider/rigid-body callees of DynamicEntitiesPhysicsStep
(0x00177CA0) from SLUS_209.10:

0x0019C110  SphereColliderPreStep          (col->vt[+0x0C], 0 callees)
0x001A12D8  WheelSphereColliderPreStep     (col->vt[+0x0C], 1 callee: 0x0019C110)
0x0019C288  SphereColliderCollideWith      (col->vt[+0x14], 6 callees)
0x0019A030  SphereVsSphereCollide          (narrow-phase sphere-sphere, 1 callee: 0x00199478)
0x0017B708  RigidBodyApplyImpulseAtOffset  (rigid-body force & torque accumulator, 0 callees)

Each entry point is registered as `wrap` in config/hle.txt and runs through
diff_run() against its recompiled f_XXXXXXXX_orig() counterpart so EOD_DIFF
proves bit-exact equivalence across all scenes and platforms.

Full ledger, struct maps & Xbox MSVC cross-references:
docs/DECOMP_MMO_ENTITY_PHYSICS.md.
```

**Referenced addresses:** `0x00177CA0`, `0x0017B708`, `0x00199478`, `0x0019A030`, `0x0019A1C0`, `0x0019A5A0`, `0x0019AF60`, `0x0019C110`, `0x0019C288`, `0x001A12D8`, `0x001A1CB0`, `0x00331DF0`

**Declared entry points:**

```cpp
void f_0019C110(void);
void f_001A12D8(void);
void f_0019C288(void);
void f_0019A030(void);
void f_0017B708(void);
```

### `decomp_mmo_sim`

```text
decomp_mmo_sim.h - Behaviorally exact C++ decompilation of SLUS_209.10's
authoritative simulation core inside WorldStepTick (0x00177718) — the pure
headless dedicated-server physics, collision broadphase/quadtree, snapshot
history, and race-step loop:

0x001779C0  EntityMatrixOrthonormalizeRoundRobin
0x00177B40  SimSnapshotHistoryStep
0x00177CA0  DynamicEntitiesPhysicsStep
0x00178258  DynamicEntitiesPostStep
0x001792E8  TrackRacePreStep
0x001793B8  TrackRaceMidStep

Each entry point is registered as `wrap` in config/hle.txt and runs through
diff_run() against its recompiled f_XXXXXXXX_orig() counterpart so EOD_DIFF
proves bit-exact equivalence across all scenes.

Full ledger, struct maps & STAR handoff: docs/DECOMP_MMO_SIM.md.
```

**Referenced addresses:** `0x00177718`, `0x001779C0`, `0x00177B40`, `0x00177CA0`, `0x00178258`, `0x001792E8`, `0x001793B8`, `0x00189E80`, `0x001918D0`, `0x001ADDD0`, `0x001BEF40`, `0x001BF3F8`, `0x001BFA30`, `0x001D57A8`, `0x00203238`, `0x00333398`, `0x003A5FD0`, `0x003CDAC4`, `0x003CDAC8`, `0x003CDBE8`, `0x00440000`, `0x004473FC`, `0x00447400`, `0x0044743C`, `0x00447458`, `0x0044A4C0`, `0x0044ABF8`, `0x00450000`

**Declared entry points:**

```cpp
void f_001779C0(void);
void f_00177B40(void);
void f_00177CA0(void);
void f_00178258(void);
void f_001792E8(void);
void f_001793B8(void);
```

### `decomp_online_sim`

```text
decomp_online_sim.h - Decompiled EE online simulation-step, active driver switch,
6-byte human input replay recorder, and DetentionMaster participant setup functions
from SLUS_209.10.

Each entry point runs through diff_run() against its recompiled f_XXXXXXXX_orig()
counterpart so EOD_DIFF can prove bit-exact equivalence while preserving all
netplay hooks in src/netplay_trace.cpp and src/game_patches.cpp.

Full instruction-level ledger & struct maps: docs/DECOMP_ONLINE_SIM.md.
```

**Referenced addresses:** `0x0012D6A0`, `0x001380B0`, `0x00138170`, `0x00165E10`, `0x00165EF0`, `0x00173120`, `0x00175958`, `0x00176698`, `0x00176710`, `0x00177718`, `0x001779C0`, `0x00177B40`, `0x00177CA0`, `0x00178258`, `0x001792E8`, `0x001793B8`, `0x00180A00`, `0x00190A38`, `0x00191548`, `0x001B5840`, `0x001B6070`, `0x001BFA30`, `0x001DA720`, `0x001DA9F0`, `0x001E8AD8`, `0x001F0D78`, `0x00202FB0`, `0x00203238`, `0x00203248`, `0x0021F140`, `0x00268CD0`, `0x002CE128`, `0x002CE130`, `0x00335D00`, `0x00335D08`

**Declared entry points:**

```cpp
void eod_online_sim_00177718(void);
void eod_online_sim_00190A38(void);
void eod_online_sim_00191548(void);
void eod_online_sim_00165E10(void);
```

### `decomp_physics_collision`

```text
decomp_physics_collision.h - Decompiled EE out-of-bounds recovery countdown,
timed-damage feat / race director update, wheel ground query, and vehicle
physics step + dual-probe wheel ground sampler from SLUS_209.10.

Each entry point runs through diff_run() against its recompiled f_XXXXXXXX_orig()
counterpart so EOD_DIFF can prove bit-exact equivalence while preserving all
recovery, mutator/invincibility, and custom-map collision hooks in
src/hle_recovery.cpp, src/game_patches.cpp, and src/custom_map_physics.cpp.

Full instruction-level ledger & struct maps: docs/DECOMP_PHYSICS_COLLISION.md.
```

**Referenced addresses:** `0x0013B0D0`, `0x001741C0`, `0x001741D8`, `0x001766E8`, `0x001767A8`, `0x00179868`, `0x00179888`, `0x00179920`, `0x0018A950`, `0x001B5840`, `0x001B63E8`, `0x001B7198`, `0x001B7E58`, `0x001B8370`, `0x001BAD10`, `0x001BB538`, `0x001BB708`, `0x001BB848`, `0x001BB850`, `0x001BB8A0`, `0x001BFA30`, `0x001D3F98`, `0x001D4190`, `0x001DE7B0`, `0x001E0830`, `0x001F0D78`, `0x00201BB8`, `0x00210F88`, `0x00210F98`, `0x00212500`, `0x00217220`, `0x00217240`, `0x00227830`, `0x00227950`, `0x00257BB8`, `0x002CE180`, `0x0039BC30`, `0x0039BD40`, `0x00480000`, `0x00484F58`, `0x00485030`, `0x004850B8`, `0x004852F0`

**Declared entry points:**

```cpp
void eod_physics_001B8370(void);
void eod_physics_001B5840(void);
void eod_physics_00212500(void);
void eod_physics_001DE7B0(void);
```

### `decomp_race_lifecycle`

```text
decomp_race_lifecycle.h - Decompiled EE race lifecycle, countdown, RNG seeding,
crash-orbit pause, and Eve event-completion functions from SLUS_209.10.

Each entry point runs through diff_run() against its recompiled f_XXXXXXXX_orig()
counterpart so EOD_DIFF can prove bit-exact equivalence while existing netplay,
session-start, and solo editor hooks remain in their original wrapper files.

Full instruction-level ledger & struct maps: docs/DECOMP_RACE_LIFECYCLE.md.
```

**Referenced addresses:** `0x00105E90`, `0x00105FF8`, `0x00106900`, `0x0010BBA0`, `0x00114020`, `0x00114358`, `0x00114394`, `0x001143A4`, `0x001143AC`, `0x001143C0`, `0x001143CC`, `0x001143D4`, `0x001143DC`, `0x001143E4`, `0x001143EC`, `0x001144E0`, `0x001144E8`, `0x001144F0`, `0x001144F8`, `0x00114514`, `0x00114540`, `0x00114548`, `0x00114550`, `0x00114560`, `0x00114578`, `0x00114580`, `0x00114588`, `0x00114590`, `0x001145B0`, `0x001145B8`, `0x001145C0`, `0x001145C8`, `0x001145D0`, `0x001145D8`, `0x001145E8`, `0x001145F8`, `0x00114608`, `0x00114618`, `0x00114620`, `0x00114630`, `0x00114638`, `0x00114648`, `0x00114650`, `0x00114658`, `0x001146A8`, `0x001146B0`, `0x001146BC`, `0x001146DC`, `0x001146E8`, `0x001146FC`, `0x0011470C`, `0x00114728`, `0x00114730`, `0x00114748`, `0x00114754`, `0x00114760`, `0x0011477C`, `0x00114790`, `0x00114798`, `0x00115578`, `0x001155C8`, `0x00115758`, `0x00115B70`, `0x00116B30`, `0x00116B38`, `0x00116BB8`, `0x00116C08`, `0x0011F4A0`, `0x0011F4A8`, `0x00120740`, `0x00120A80`, `0x00120AC8`, `0x00120C28`, `0x00120E78`, `0x00120F30`, `0x00120FB8`, `0x00120FEC`, `0x0012D730`, `0x0012E6D0`, `0x0012E6E0`, `0x00132798`, `0x00132890`, `0x0013D460`, `0x00173118`, `0x00174258`, `0x00175758`, `0x00176698`, `0x00176710`, `0x00176798`, `0x00176918`, `0x0017693C`, `0x00176960`, `0x001B04A0`, `0x001D3FB8`, `0x001D3FC8`, `0x001D3FD8`, `0x001D4028`, `0x001D4030`, `0x001D4078`, `0x001D41B0`, `0x001D9B60`, `0x001D9C78`, `0x00200B10`, `0x00200DA8`, `0x00200DB8`, `0x002031F8`, `0x00203238`, `0x00211378`, `0x0022DA58`, `0x00237760`, `0x002393A8`, `0x002393B8`, `0x002A11A8`, `0x002A11E8`, `0x002B7610`, `0x002CE120`, `0x002CE160`, `0x002CE1D0`, `0x002DE1F8`, `0x0032EDA0`, `0x00331E48`, `0x00337718`, `0x003A5FD0`, `0x003C3CE8`, `0x003C3CF8`, `0x003C4118`, `0x003C4BF8`, `0x003CDA8C`, `0x003CDAC8`, `0x003CDACC`, `0x003CE9D8`, `0x003D0000`, `0x003EDB20`, `0x003EDB30`, `0x003F8F38`, `0x00437BA8`, `0x00437BAC`, `0x00437BB0`, `0x004394F0`, `0x004472C0`, `0x00447370`, `0x0048CB90`, `0x0048D280`

**Declared entry points:**

```cpp
void eod_race_00176698(void);
void eod_race_00176798(void);
void eod_race_00176918(void);
void eod_race_001D3FB8(void);
void eod_race_00120FB8(void);
void eod_race_00114358(void);
```

### `decomp_race_trailer_chain`

```text
decomp_race_trailer_chain.h - Decompiled RaceMaster (FootballMaster / DemoDerbyMaster),
TrailerMaster, Chain Race & Trailer Spring-Damper Tether, Hitch Detach/Reglue, and
002149E8 (TrackRenderTeardown / legacy DetachTrailer hook) from SLUS_209.10.

Each wrapped entry point runs through diff_run() against its recompiled
f_XXXXXXXX_orig() counterpart so EOD_DIFF proves bit-exact equivalence while
keeping existing config/hle.txt ABIs and mutator bridges working untouched.

Portable C++ only (no graphics, audio, UI, or OS dependencies; FR-INT-2/3, NFR-5).
```

**Referenced addresses:** `0x0011C7B0`, `0x0011DF78`, `0x00120C50`, `0x00120D10`, `0x0012A270`, `0x0012DC30`, `0x0012DC38`, `0x0012E7D0`, `0x0012E870`, `0x00132548`, `0x0013F3F0`, `0x0013FB08`, `0x001402D0`, `0x00140358`, `0x00140608`, `0x00140718`, `0x00140860`, `0x00140D38`, `0x00140E18`, `0x00141310`, `0x00141430`, `0x001415E8`, `0x00141638`, `0x00141660`, `0x00141680`, `0x001418C0`, `0x00141930`, `0x00141AA8`, `0x00141B08`, `0x00143958`, `0x00143BA8`, `0x001440B8`, `0x001443E8`, `0x00144418`, `0x00144640`, `0x00144730`, `0x00144858`, `0x00144868`, `0x00144878`, `0x001448D8`, `0x00144AB0`, `0x001511F0`, `0x00151408`, `0x00151700`, `0x00151768`, `0x00151930`, `0x00151958`, `0x00151BA0`, `0x00174710`, `0x001747D8`, `0x00174860`, `0x00174A98`, `0x00174B20`, `0x00174BC0`, `0x00174C40`, `0x00174D28`, `0x00174DB8`, `0x00174FC0`, `0x00174FD8`, `0x00175150`, `0x00175190`, `0x00176768`, `0x00177328`, `0x00179A08`, `0x0017AD98`, `0x0017B708`, `0x0017D770`, `0x0017D860`, `0x00185470`, `0x00187210`, `0x00187BC8`, `0x0018AA80`, `0x0018AA88`, `0x0018AA90`, `0x001AD7F8`, `0x001AE188`, `0x001AE2C8`, `0x001BBED0`, `0x001BC2C0`, `0x001BC328`, `0x001BC348`, `0x001DA5D8`, `0x001DA9C8`, `0x001DAE68`, `0x001DB2B0`, `0x001DB2D8`, `0x001DB300`, `0x001DB360`, `0x001DB438`, `0x001DB9B0`, `0x001DB9E0`, `0x001DBCD8`, `0x00201368`, `0x002018E0`, `0x00205BD8`, `0x00205EA0`, `0x00206908`, `0x00206B60`, `0x002112E8`, `0x00211CB8`, `0x00213238`, `0x002140E0`, `0x002149E8`, `0x00215808`, `0x00238630`, `0x00331E48`, `0x0034B968`, `0x0034CA40`, `0x0034CB98`, `0x00351320`, `0x00354D08`, `0x003A5FD0`, `0x003F8A60`

**Declared entry points:**

```cpp
void f_0013F3F0(void);
void f_0013FB08(void);
void f_001402D0(void);
void f_00140358(void);
void f_00140608(void);
void f_00140718(void);
void f_00140860(void);
void f_00140D38(void);
void f_00140E18(void);
void f_00141310(void);
void f_00141430(void);
void f_001415E8(void);
void f_001418C0(void);
void f_00141930(void);
void f_00141AA8(void);
void f_00141B08(void);
void f_00174710(void);
void f_001747D8(void);
void f_00174860(void);
void f_00174A98(void);
```

### `decomp_session_eve`

**Referenced addresses:** `0x00109D58`, `0x0010A2F8`, `0x0010AF28`, `0x0010AFA0`, `0x00112D10`, `0x00112D48`, `0x00114358`, `0x001147C8`, `0x00114860`, `0x00114CE8`, `0x00116AC8`, `0x001193F8`, `0x00119428`, `0x00119488`, `0x0011D7C8`, `0x0011D800`, `0x0011F598`, `0x0011F600`, `0x0011F640`, `0x0011F9B0`, `0x0011F9C0`, `0x00120650`, `0x001207D8`, `0x00120940`, `0x00120A80`, `0x00120BE8`, `0x00120C50`, `0x00120E08`, `0x00120EB8`, `0x00120EE0`, `0x00120F58`, `0x00120FB8`, `0x00120FF8`, `0x00123958`, `0x00123968`, `0x00123B98`, `0x00123EE0`, `0x00124808`, `0x00125298`, `0x001252F0`, `0x00125558`, `0x001255A0`, `0x00128CB0`, `0x00129FA0`, `0x0012A460`, `0x0012A608`, `0x0012A700`, `0x0012AEE8`, `0x0012AEF0`, `0x0012D0C0`, `0x0012D670`, `0x0012D730`, `0x0012EA98`, `0x0012EDC0`, `0x0012F3C8`, `0x00132798`, `0x00132890`, `0x001377C0`, `0x00137838`, `0x0013D2B8`, `0x0013D2C0`, `0x0013D2C8`, `0x0013D2D0`, `0x0013D448`, `0x0013D460`, `0x0013D480`, `0x0015F550`, `0x00164180`, `0x00164218`, `0x00175468`, `0x00175648`, `0x001766F8`, `0x00176710`, `0x00176798`, `0x001773D8`, `0x00179888`, `0x00179898`, `0x00190B00`, `0x001BBEE8`, `0x001C6A50`, `0x001D3FB8`, `0x001D4078`, `0x001D4B10`, `0x001D5420`, `0x001D5438`, `0x001DA4E8`, `0x001DA5D8`, `0x001F0D68`, `0x002031F8`, `0x00203248`, `0x00203920`, `0x0020E7B0`, `0x0020EAF8`, `0x0020EEC0`, `0x00210E50`, `0x00210F98`, `0x00211378`, `0x00211590`, `0x0022DA58`, `0x00237750`, `0x00237760`, `0x002393A8`, `0x0023BD58`, `0x0023CE70`, `0x0023CF40`, `0x0023CF80`, `0x0023CFF0`, `0x0023D080`, `0x0023E2F8`, `0x00255A88`, `0x00256290`, `0x002563C0`, `0x002568C0`, `0x00256EB0`, `0x00257630`, `0x00258080`, `0x002657C8`, `0x002657F0`, `0x002665C0`, `0x00266AD8`, `0x002672E8`, `0x00267310`, `0x002684A0`, `0x0026A728`, `0x0026A760`, `0x00270C10`, `0x00274598`, `0x002A0B10`, `0x002A2BB0`, `0x002A2C28`, `0x002A2C98`, `0x002A30B0`, `0x002A3220`, `0x002A3478`, `0x002A3910`, `0x002A75E0`, `0x002B7610`, `0x002B7710`, `0x002B8260`, `0x002B9970`, `0x002C0BB8`, `0x002C18B8`, `0x002C7340`, `0x002CBCC8`, `0x002CE150`, `0x002CE158`, `0x002CE198`, `0x002CE1A8`, `0x002D5B50`, `0x002D60C0`, `0x002DA480`, `0x002DA7C8`, `0x002DE1F8`, `0x002E2D28`, `0x002E2E40`, `0x0032EC38`, `0x00331DF0`, `0x00331E48`, `0x003332D0`, `0x00335518`, `0x00337718`, `0x0033C2B0`, `0x0033C2C8`, `0x0036E6F0`, `0x0039BB28`, `0x0039BD68`, `0x003A5FD0`, `0x003A7068`, `0x003A70E0`, `0x003A72D8`, `0x003A778C`, `0x003A7C70`, `0x003C0000`, `0x003CDAC8`, `0x003D0000`, `0x003D2428`, `0x003D7238`, `0x003D7268`, `0x003EDB10`, `0x003EE8B0`, `0x003EE8E8`, `0x003EE8F8`, `0x003EF0D8`, `0x003EF0E0`, `0x003EF108`, `0x003EF110`, `0x003EF120`, `0x003EF128`, `0x003EF138`, `0x003EF140`, `0x003EF170`, `0x003EF178`, `0x003EF190`, `0x003EF1A0`, `0x003EF1D0`, `0x003EF210`, `0x003EF220`, `0x003EF230`, `0x003EF240`, `0x003EF250`, `0x003EF258`, `0x003EF268`, `0x003EF278`, `0x003EF2C0`, `0x003EF2D0`, `0x003EF2D8`, `0x003EF320`, `0x003EF368`, `0x003EF390`, `0x003EF3B8`, `0x003EF3C0`, `0x003EF3E0`, `0x003EF3F8`, `0x003EF400`, `0x003EF440`, `0x003EF480`, `0x003FA358`, `0x00430000`, `0x004394E0`, `0x0048D288`, `0x00490000`, `0x004A0CD8`

**Declared entry points:**

```cpp
void eod_eve_0011F640(void);
void eod_eve_00114860(void);
void eod_eve_00120650(void);
void eod_eve_00120BE8(void);
void eod_eve_002A2C98(void);
void eod_eve_002A3220(void);
void eod_eve_00123B98(void);
void eod_eve_00176710(void);
void eod_eve_001766F8(void);
void eod_eve_001D5420(void);
void eod_eve_001D5438(void);
void eod_eve_001D4078(void);
void eod_eve_00190B00(void);
void eod_eve_001C6A50(void);
void eod_eve_00267310(void);
void eod_eve_00266AD8(void);
void eod_eve_00257630(void);
void eod_eve_set_online_slowmo_bypass(int enable);
void eod_eve_set_unique_chassis_limit(int32_t max_unique_chassis);
int32_t eod_eve_get_unique_chassis_limit(void);
```

### `decomp_vehicle_interactions`

```text
decomp_vehicle_interactions.h - Behaviorally exact, portable C++
decompilation of SLUS_209.10 vehicle interaction, deformation, visual
damage/smoke, and contest credit/impairment functions (Wave 3A FR-INT-1):

0x00189D08  CarSyncFromRigidBody          (sync Car pose/vel/sector/gear/children from RigidBody)
0x0018C148  CarCommitVisualDentsAndPanels (decay Bone.mvl dents, commit part_vis_mask, loose wobble)
0x0018C6B8  CarDentBone                   (deform Bone.mvl dents & propagate across spring links;
covers 0x0018C6B8..0x0018CA94 incl. 0x0018C990/0x0018C9E8)
0x0018D878  CarApplyDamageSnapshot        (unpack quantized damage/wreck/dent/panel snapshot to Car)
0x0018DA38  CarCaptureDamageSnapshot      (pack Car damage/wreck/dent/panel state to snapshot)
0x001DA468  ContestNotifyCarImpaired      (forward wreck/impair event to active contest vtable+0x60)
0x00202DA8  ContestAwardDamageCredit      (4-slot MRU damage credit accumulator per attacker)
0x002E8D20  EngineSmokeUpdate             (light/heavy/fire engine smoke emitter dispatch)

Note on address boundaries in SLUS_209.10:
- 0x00189B00 / 0x00189CD0 (CarCollisionResponse) are internal blocks inside
CarApplySolvedContact (0x00189648..0x00189D08), already decompiled and
diff_run-wrapped in src/decomp_vehicle_control.cpp + src/netplay_trace.cpp.
- 0x0018C990 / 0x0018C9E8 are internal blocks inside CarDentBone (0x0018C6B8).
Actual panel visibility mask commit lives in CarCommitVisualDentsAndPanels
(0x0018C148), and totaled state transitions live in CarApplyCollisionDamage
(0x0018CA98, src/car_damage.cpp) + CarApplyDamageSnapshot (0x0018D878).
- 0x0017CF28 is an internal block inside RigidBodyIntegrate (0x0017CA38);
actual engine smoke stage emission lives in EngineSmokeUpdate (0x002E8D20).

Also exposes clean, offline-inert Halo-style live mutator trait hooks
(gravity, traction/ice, knockback scale, speed/turbo, damage scale) and
documents mid-race car-swap teardown/respawn hooks (0x0020FD48 / 0x00189F50)
without perturbing EOD_DIFF.
```

**Referenced addresses:** `0x00177348`, `0x0017AF80`, `0x0017CA38`, `0x0017CF28`, `0x00189648`, `0x00189B00`, `0x00189CD0`, `0x00189D08`, `0x00189F50`, `0x0018AA50`, `0x0018C148`, `0x0018C3AC`, `0x0018C3E4`, `0x0018C6B8`, `0x0018C990`, `0x0018C9E8`, `0x0018CA94`, `0x0018CA98`, `0x0018D878`, `0x0018DA38`, `0x001BB968`, `0x001BBED0`, `0x001DA468`, `0x001DE0D0`, `0x001E0648`, `0x00202DA8`, `0x0020FD48`, `0x002122D0`, `0x00218330`, `0x002E8768`, `0x002E8D20`, `0x0039BB28`, `0x0039BD68`, `0x003D0000`

**Declared entry points:**

```cpp
void f_00189D08(void);
void f_0018C148(void);
void f_0018C6B8(void);
void f_0018D878(void);
void f_0018DA38(void);
void f_001DA468(void);
void f_00202DA8(void);
void f_002E8D20(void);
void reset_traits();
void set_slot_traits(uint32_t slot, const LiveTraitOverrides &traits);
bool any_traits_active();
void post_sync_apply_traits(uint32_t car);
void scale_knockback_impulse(uint32_t car, float impulse_xyz[3]);
```

### `decomp_ghost_race`

```text
decomp_ghost_race.cpp - ghost race manager (global block at 0x00437DA8) rebuilt as C++.

GhostSetupSlots 0x00117CF0(wd, mode_arg), called once by GhostBegin 0x00118348:
for each setup record i: ghost[i] = running ghost index if the record is a replay car
(type 0x50, or debug hook 0x2CE138(i) when 0x2CE180 says so), else 0x7FFFFFFF;
+124 = ghost count (min 1), +128 = 0, +4 = 0; then by WD event mode (+0x9B4, table 0x3EE110)
(jump table 0x3EE110) picks the active ghost record into +12 and stamps mode_arg into it (+12 of that record).
Native layout keeps the per-slot ghost table at block+0x2C (room for 20, followed by +124/+128 and
other globals) and a dead {record+0x44, slot} list on the stack (room for 20, then the saved
registers: 128 cars corrupted saved s1 and GhostBegin panicked "added more than one ghostcar").
Grid slots >= kGhostNative go to battle_layout::kGhostSlots; the dead list is dropped (only the
debug printf 0x119238 followed it, and it prints the count alone). Every other block field is
touched only by 0x117438..0x119078 and stays in place.
```

**Referenced addresses:** `0x00117A68`, `0x00117CF0`, `0x00118348`, `0x00119238`, `0x002CE138`, `0x002CE180`, `0x00331DF0`, `0x00437DA8`

### `decomp_vehicle_control`

```text
decomp_vehicle_control.cpp - readable, bit-exact C++ replacements for vehicle control,
scalar damage, human driver update (turbo boost & weapon trigger), and car-to-car
solved contact impulse dispatch (SLUS_209.10).

0x0018AA68  CarSetBrake(car, $f12 brake)
Writes car+0x1B74 (wrapped in src/hle_career.cpp).
0x0018AA70  CarSetThrottle(car, $f12 throttle)
Writes car+0x1B70 (wrapped in src/hle_career.cpp).
0x0018AAD0  CarCanTakeDamage(car) -> int32_t ($v0: 0 or 1)
Trailer bypass, contestant state check, free-roam / player gate
(wrapped in src/hle_career.cpp).
0x0018AD20  CarSetDamage(car, $f12 delta)
Adds delta to car+0x1BEC clamped to [0.0f, 1.0f]
(wrapped in src/game_patches.cpp).
0x0018F2A8  HumanDriverUpdate(driver)
Per-frame human driver update: steering/throttle/brake/gear,
turbo boost / wheelspin assist (0x003C4190 bits 0x1|0x2, 44.444447 m/s cap),
chicken weapon trigger (0x003C4190 bits 0x1|0x8 -> 0x17DE78),
force-feedback rumble, wrong-way & flip checks
(wrapped in src/game_patches.cpp).
0x00189648  CarApplySolvedContact(car, impulse, point, surface, other)
Solved collision impulse callback: computes car-to-car speed-ratio
scaling, transforms impulse & point into car-local space, and dispatches
to CarApplyCollisionDamage (0x0018CA98) above 741.6667 threshold
(wrapped in src/netplay_trace.cpp).
```

**Referenced addresses:** `0x0013B0D0`, `0x0013C2B0`, `0x0013E490`, `0x001741C0`, `0x00176768`, `0x00176798`, `0x00179868`, `0x00179888`, `0x0017B708`, `0x0017DE78`, `0x00189648`, `0x0018A9B0`, `0x0018A9E0`, `0x0018A9F0`, `0x0018AA20`, `0x0018AA40`, `0x0018AA50`, `0x0018AA58`, `0x0018AA60`, `0x0018AA68`, `0x0018AA70`, `0x0018AA80`, `0x0018AA90`, `0x0018AAD0`, `0x0018AD20`, `0x0018CA98`, `0x0018F150`, `0x0018F2A8`, `0x001D61D0`, `0x00203248`, `0x00257BB8`, `0x0039BB28`, `0x0039BD68`, `0x0039C750`, `0x003C4190`
