---
id: "05-decomp-modules-and-symbols"
title: "Decompiled Subsystems, Symbol Map & HLE Hook Registry"
sidebar_position: 5
description: "Authoritative `SLUS_209.10` reverse-engineering table combining all 34 portable C++ `src/decomp_*` modules, all 356 named symbols (`config/symbols.txt`), and all 431 runtime HLE hooks (`config/hle.txt`) plus `pbr-layer2a"
tags: ["extracted-from-config", "reference"]
---

# Decompiled Subsystems, Symbol Map & HLE Hook Registry

> **What this page is:** Authoritative `SLUS_209.10` reverse-engineering table combining all 34 portable C++ `src/decomp_*` modules, all 356 named symbols (`config/symbols.txt`), and all 431 runtime HLE hooks (`config/hle.txt`) plus `pbr-layer2a` hook deltas.
> **Applies to:** `SLUS_209.10`, `eod-recomp` (`main`), `eod-recomp-shadows` (`pbr-layer2a`).
> **Related:** [Decompiling with EOD_DIFF Guide](../02-guides/01-decompiling-with-eod-diff.md) · [13,890-Function Census](06-function-census.md)

## 1. Decompiled Portable C++ Modules (`src/decomp_*`)

| Module | Covered `SLUS_209.10` Addresses | Purpose |
| :--- | :--- | :--- |
| `src/decomp_asymmetric_events` | `0x00125388`, `0x0012A270`, `0x0012E7D0`, `0x0012E870`, `0x0012F4F0`, `0x00138178` (+78) | Behaviorally exact, portable C++ decompilation of SLUS_209.10's asymmetric event controllers and remaining BattleMaster |
| `src/decomp_battle_ai` | `0x0012F4F0`, `0x00166B00`, `0x001671E8`, `0x001673B8`, `0x001675C0`, `0x00167658` (+16) | Decompiled EE Battle Mode spawn table, respawn pose lookup, SELECT respawn delay gate, initial car grid placement, per-frame |
| `src/decomp_battle_roster` | `0x001116E0`, `0x00112408`, `0x00119058`, `0x00119428`, `0x0011B8C8`, `0x0011DC30` (+35) | Behaviorally exact C++ decompilation of SLUS_209.10's battle roster, event table loader, kill feed, and scene vehicle/weapon factory: |
| `src/decomp_career_garage` | `0x0012F4F0`, `0x002DD1C8`, `0x002DD448`, `0x002DD4E0`, `0x002DE288`, `0x002DED18` (+29) | Bit-exact C++ decompilation entry points for Task T8: Career Unlocks, Dealership, Extended Garage & Part Upgrades (SLUS_209.10). |
| `src/decomp_chicken_weapon` | `0x0012E870`, `0x0012F3C8`, `0x00177348`, `0x00178DB0`, `0x00179A08`, `0x0017AF58` (+30) | Native C++ decompilation of SLUS_209.10's explosive chicken weapon subsystem (0x0017DA58..0x0017E968): radial blast shockwave, |
| `src/decomp_graphics_env` | `0x0012E870`, `0x00211150`, `0x00221B18`, `0x00221CC8`, `0x00221D08`, `0x00221D48` (+92) | Decompiled EE graphics environment, lighting, camera/viewport, and texture-slot distance functions from SLUS_209.10. |
| `src/decomp_hud_audio_cam` | `0x001194C0`, `0x00119620`, `0x00119780`, `0x001197E0`, `0x00119888`, `0x001198F8` (+196) | Bit-exact C++ decompilation of SLUS_209.10 HUD rows, modal menu runner, camera director update, engine audio loader/mixer, and |
| `src/decomp_mmo_broadphase_scol` | `0x00128ED0`, `0x00176710`, `0x001793B8`, `0x00189E80`, `0x00189F50`, `0x0018D878` (+31) | Behaviorally exact C++ decompilation of SLUS_209.10's spatial broadphase, SCOL static/dynamic ground sampling, |
| `src/decomp_mmo_entity_physics` | `0x00177CA0`, `0x0017B708`, `0x00199478`, `0x0019A030`, `0x0019A1C0`, `0x0019A5A0` (+6) | Behaviorally exact, portable C++ decompilation of 5 hot physics/collider/rigid-body callees of DynamicEntitiesPhysicsStep |
| `src/decomp_mmo_sim` | `0x00177718`, `0x001779C0`, `0x00177B40`, `0x00177CA0`, `0x00178258`, `0x001792E8` (+22) | Behaviorally exact C++ decompilation of SLUS_209.10's authoritative simulation core inside WorldStepTick (0x00177718) — the pure |
| `src/decomp_online_sim` | `0x0012D6A0`, `0x001380B0`, `0x00138170`, `0x00165E10`, `0x00165EF0`, `0x00173120` (+29) | Decompiled EE online simulation-step, active driver switch, 6-byte human input replay recorder, and DetentionMaster participant setup functions |
| `src/decomp_physics_collision` | `0x0013B0D0`, `0x001741C0`, `0x001741D8`, `0x001766E8`, `0x001767A8`, `0x00179868` (+37) | Decompiled EE out-of-bounds recovery countdown, timed-damage feat / race director update, wheel ground query, and vehicle |
| `src/decomp_race_lifecycle` | `0x00105E90`, `0x00105FF8`, `0x00106900`, `0x0010BBA0`, `0x00114020`, `0x00114358` (+137) | Decompiled EE race lifecycle, countdown, RNG seeding, crash-orbit pause, and Eve event-completion functions from SLUS_209.10. |
| `src/decomp_race_trailer_chain` | `0x0011C7B0`, `0x0011DF78`, `0x00120C50`, `0x00120D10`, `0x0012A270`, `0x0012DC30` (+107) | Decompiled RaceMaster (FootballMaster / DemoDerbyMaster), TrailerMaster, Chain Race & Trailer Spring-Damper Tether, Hitch Detach/Reglue, and |
| `src/decomp_session_eve` | `0x00109D58`, `0x0010A2F8`, `0x0010AF28`, `0x0010AFA0`, `0x00112D10`, `0x00112D48` (+216) | Session / Eve lifecycle, 2P split-screen entry, 7-unique-chassis cap, heavy-hit slow-mo/pause audit, and exact menu entry-point ABI documentation |
| `src/decomp_vehicle_interactions` | `0x00177348`, `0x0017AF80`, `0x0017CA38`, `0x0017CF28`, `0x00189648`, `0x00189B00` (+28) | Behaviorally exact, portable C++ decompilation of SLUS_209.10 vehicle interaction, deformation, visual damage/smoke, and contest credit/impairment functions (Wave 3A FR-INT-1): |
| `src/decomp_ghost_race` | `0x00117A68`, `0x00117CF0`, `0x00118348`, `0x00119238`, `0x002CE138`, `0x002CE180` (+2) | ghost race manager (global block at 0x00437DA8) rebuilt as C++. GhostSetupSlots 0x00117CF0(wd, mode_arg), called once by GhostBegin 0x00118348: |
| `src/decomp_vehicle_control` | `0x0013B0D0`, `0x0013C2B0`, `0x0013E490`, `0x001741C0`, `0x00176768`, `0x00176798` (+29) | readable, bit-exact C++ replacements for vehicle control, scalar damage, human driver update (turbo boost & weapon trigger), and car-to-car |

## 2. Branch Delta: `pbr-layer2a` vs `main` HLE Hooks

| Address | `main` (`eod-recomp`) | `pbr-layer2a` (`eod-recomp-shadows`) |
| :--- | :--- | :--- |
| `0x0011F640` | `wrap` — RaceDayDo: retail Starting Sprint + Race Day Wheel (turaceday/turepair/tucar) for offline Career (src/decomp_session_eve.cpp; EOD_DIFF) | `replace` — RaceDayDo: native Event pick (0x36E340), the retail Race Day wheel never opens (src/session_start.cpp) |
| `0x0013EEF0` | *(not hooked)* | `wrap` — live Demo Derby upper-right radar square: hidden by default (EOD_DERBY_RADAR=1 opt-in) |
| `0x002E2C20` | `replace` — DAVMapLoadCustom (Malt Shop / Troy's Place): relocate retail 0xF8 custom roster into grown 0x888 DAVMap (src/hle_career.cpp) | *(removed)* |
| `0x003711E8` | `wrap` — ChooseEve: runs retail ChooseEve natively for offline Career (src/hle_career.cpp) | `replace` — ChooseEve: the Unified UI CAREER tab lists the Eves (src/hle_career.cpp); the retail Eve list 0x3712D0 / Enter screen 0x372000 are never reached |

## 3. Named Symbols (`config/symbols.txt` — 356 symbols)

`[V]` = verified against disassembly/runtime; `[I]` = inferred from call graph or strings.

| Address | Symbol | Status | Notes |
| :--- | :--- | :---: | :--- |
| `0x00100008` | `_start` | `V` | ELF entry point -> docs/INDEX.md |
| `0x00100138` | `main` | `V` | Game main(argc, argv); boots IOP, mounts archives, runs frame loop -> docs/INDEX.md |
| `0x00106338` | `RaceDrawGameplayViewports` | `V` | Gameplay-state draw callback: world viewport overlays and per-player HUD via 00101618/00101C00; editor readiness evidence -> docs/TRACK_ENVIRONMENT_WORKFLOW.md |
| `0x0010AFA0` | `EventTypeGetDisplayName` | `V` | Resolves event-type ID to localized display string; wrapped for Battle (4 AI)/(8 AI) -> docs/BATTLE_RECOVERY.md |
| `0x001116E0` | `RosterResolveCarDescriptions` | `V` | Resolves driver/vehicle description records for event roster; wrapped for multi-class Battle AI -> docs/BATTLE_RECOVERY.md |
| `0x00112298` | `CareerRun` | `V` | Career driver: hub, free roam, Eves; started by main menu result 15 -> docs/CAREER_WARP.md |
| `0x00113FF8` | `SessionDrawFrame` | `V` | Dispatches current session scene through table 003C3CF8, including loading/interlude states; wraps frame draw scope -> docs/TRACK_ENVIRONMENT_WORKFLOW.md |
| `0x00114358` | `RunRaceContest` | `I` | Race lifecycle and cleanup; checked by the Eve loop -> docs/NETPLAY_STATE_SYNC.md |
| `0x00116558` | `RaceShowOriginalMenu` | `V` | Shows an original menu over a race (Resume/Restart/Quit, reconnect the controller); replaced: the new Pause opens (src/session_start.cpp) |
| `0x00119428` | `HudGetParticipantDisplayName` | `V` | Returns participant display name for HUD/kill messages -> docs/BATTLE_RECOVERY.md |
| `0x00119888` | `HudDrawLeftRaceRows` | `V` | Draws left-anchored position/lap/damage HUD rows in race viewports -> docs/HUD_EDGE_ANCHORS.md |
| `0x00119F40` | `HudDrawRightSpeedRows` | `V` | Draws right-anchored speedometer/tachometer HUD rows in race viewports -> docs/HUD_EDGE_ANCHORS.md |
| `0x0011DC30` | `HudGetRightEdge` | `V` | Returns the right HUD endpoint used by the speed and skull/count rows -> docs/HUD_EDGE_ANCHORS.md |
| `0x00120650` | `EventSetupSelectInitial` | `V` | Per-event setup screen initial contest selection; wrapped by EOD_DIRECT_START -> docs/INDEX.md |
| `0x00120FB8` | `EveHasMoreEvents` | `V` | Returns whether the current Eve has remaining contests; wrapped to unwind after an online event -> docs/INDEX.md |
| `0x001244A8` | `EveLoadContests` | `V` | Loads Eve contest descriptors into g_EveContestTable; wrapped to inject solo/AI Battle events -> docs/BATTLE_RECOVERY.md |
| `0x001252C0` | `EveGetContestDisplayName` | `V` | Returns display title for an Eve contest entry -> docs/BATTLE_RECOVERY.md |
| `0x0012AEF0` | `RosterSelectContest` | `V` | Records active contest before resolving AI car descriptions -> docs/BATTLE_RECOVERY.md |
| `0x0012C158` | `RosterBuildEventParticipants` | `V` | Builds participant slot count and AI fill for an event -> docs/BATTLE_RECOVERY.md |
| `0x0012C898` | `CarStatsLookup` | `V` | Looks up 20-byte CarStatsEntry by chassis name string -> docs/CAREER_UPGRADES_DECOMPILATION.md |
| `0x0012C940` | `PointsRosterLoad` | `V` | Parses points-based track/car unlock roster -> docs/GAMEPLAY_MODS_RE.md |
| `0x0012CAB8` | `PointsRosterUnlockAll` | `V` | Sets unlocked flag on all loaded rows in g_PointsUnlockRoster -> docs/GAMEPLAY_MODS_RE.md |
| `0x0012CC40` | `TrackPickerIsUnlocked` | `V` | Checks whether a track row is unlocked in g_PointsUnlockRoster -> docs/GAMEPLAY_MODS_RE.md |
| `0x0012CF98` | `UnlockAllActionPrizes` | `V` | Unlocks action-mode tracks, vehicles, and reputation prizes -> docs/GAMEPLAY_MODS_RE.md |
| `0x0012DB78` | `MemFree` | `V` | Stack/pool allocator free(ptr); checked by EOD_HEAP_CHECK -> docs/INDEX.md |
| `0x0012DDB8` | `MemAlloc` | `V` | Stack/pool allocator alloc(pool, size, name); asserts "Out of memory (requested=%d, available=%d)" -> docs/INDEX.md |
| `0x0012DEC8` | `MemPoolGetAvailable` | `I` | Returns available bytes in memory pool -> docs/INDEX.md |
| `0x0012F3C8` | `RngNextFloat01` | `V` | Advances primary LCG (g_RngState0) and returns float in [0, 1) -> docs/INDEX.md |
| `0x0012F470` | `RngNextRange` | `V` | Advances primary LCG (g_RngState0) and returns bounded integer -> docs/INDEX.md |
| `0x0012F4F0` | `RngNextSignedFloat` | `V` | Advances primary LCG (g_RngState0) and returns signed float -> docs/INDEX.md |
| `0x001323E8` | `ResLoadAsset` | `V` | Loads asset from mounted .car/.trk/.res archive into memory pool -> docs/LOD_CULLING_INVESTIGATION.md |
| `0x00134A70` | `TrackRelocateSectionTable` | `I` | Relocates loaded track section pointers in place -> docs/BATTLE_RECOVERY.md |
| `0x00138288` | `DriverFactoryCreate` | `V` | Creates human/AI/null driver controller for a participant slot -> docs/GAMEPLAY_MODS_RE.md |
| `0x001515B8` | `TrackLookupBattleSection` | `V` | Looks up c_battle section for a track; wrapped to supply Welch Battle table -> docs/BATTLE_RECOVERY.md |
| `0x00165E10` | `DetentionSetupParticipants` | `I` | Initial participant setup for Detention, including the bus role -> docs/NETPLAY_STATE_SYNC.md |
| `0x00166B50` | `BattleDrawKillMessages` | `V` | Draws HUD kill attribution banner during Battle matches -> docs/BATTLE_RECOVERY.md |
| `0x00166C38` | `BattleCreate` | `V` | Allocates and initializes BattleMaster match controller -> docs/BATTLE_RECOVERY.md |
| `0x001671E8` | `BattleCheckSelectRespawn` | `I` | Battle SELECT respawn request validates delay and chooses spawn -> docs/BATTLE_RECOVERY.md |
| `0x00167340` | `BattleInitParticipants` | `V` | Initializes per-car BattleMaster participant records and spawns -> docs/BATTLE_RECOVERY.md |
| `0x001675C0` | `BattleRespawnCar` | `V` | Resets damage, detaches/reattaches parts, and teleports wrecked car to spawn point -> docs/BATTLE_RECOVERY.md |
| `0x00167C70` | `BattlePlaceInitialCars` | `V` | Places Battle participants on initial spawn transforms; wrapped for >4 cars -> docs/BATTLE_RECOVERY.md |
| `0x00167D58` | `BattleUpdate` | `V` | Per-frame BattleMaster state machine, scoring, and respawn tick -> docs/BATTLE_RECOVERY.md |
| `0x0016F488` | `HomeTeleportToArea` | `V` | Jump To teleport (area index 0..7, teleport.lyt order); EOD_DIRECT_START mode=career -> docs/CAREER_WARP.md |
| `0x0016F4E8` | `HomebaseGetSlotForCar` | `V` | Maps car index to homebase lot slot safely -> docs/CAREER_UNLOCKS.md |
| `0x0016F748` | `HomebaseGetBuySlotForCar` | `V` | Maps car to homebase buy slot 0..4 without asserting -> docs/CAREER_UNLOCKS.md |
| `0x0016FE48` | `HomeDriverUpdate` | `V` | Career free-roam Home Driver per-frame update (vtable 0x3F8398); wrapped for the Career warp -> docs/CAREER_WARP.md |
| `0x001741C0` | `CareerIsFreeRoamActive` | `V` | Returns non-zero during Career free-roam / challenge staging; wrapped by KillableChallengers -> docs/CAREER_UNLOCKS.md |
| `0x00176698` | `RaceSessionInitPhase` | `V` | Initializes race-start phase and RNG epoch; wrapped for netplay lockstep -> docs/INDEX.md |
| `0x00176918` | `RaceSessionSeedRng` | `V` | Seeds per-session race RNG state; wrapped for netplay lockstep -> docs/INDEX.md |
| `0x00177718` | `WorldSimulationStep` | `V` | Main per-tick world physics and entity simulation step; netplay lockstep boundary -> docs/INDEX.md |
| `0x00178670` | `WorldStepCount` | `I` | netplay state sync -> docs/NETPLAY_STATE_SYNC.md |
| `0x00179A08` | `CarGetByParticipantIndex` | `V` | Returns Car pointer for participant slot index -> docs/BATTLE_RECOVERY.md |
| `0x0017A498` | `SceneObjectUpdateBounds` | `I` | Propagates world transform to scene bounding sphere -> docs/BATTLE_RECOVERY.md |
| `0x0017AF80` | `SceneObjectSetPose` | `V` | Copies 4x3 pose matrix into object+0x64 and updates scene bounds -> docs/BATTLE_RECOVERY.md |
| `0x0017B708` | `RigidBodyApplyImpulseAtOffset` | `V` | Applies world force/impulse vector at offset on rigid body -> docs/GAMEPLAY_MODS_RE.md |
| `0x0017B918` | `ContactRecord` | `I` | ContactRecord: contact pool 0x3CE3F0 + 16 per object (src/car_damage.cpp, readable C++; EOD_DIFF) -> docs/NATIVE_RENDERER.md |
| `0x0017DA58` | `ChickenExplosionApplyShockwave` | `V` | Applies radial blast damage and physics impulse; wrapped for ChickenForceScale/RadiusScale -> docs/BATTLE_RECOVERY.md |
| `0x0017DE30` | `WeaponRegistryRegister` | `V` | Registers (interface, owner_idx, slot) into g_WeaponRegistry -> docs/BATTLE_RECOVERY.md |
| `0x0017DE78` | `WeaponRegistryQuery` | `V` | Looks up registered weapon interface for (owner_idx, slot) -> docs/BATTLE_RECOVERY.md |
| `0x0017DFA8` | `ChickenWeaponAlloc` | `V` | Allocates 0x228-byte Ball/chicken projectile object -> docs/BATTLE_RECOVERY.md |
| `0x0017E000` | `ChickenWeaponTrigger` | `V` | Fires chicken projectile from car muzzle pose (straight Battle, mortar, or rain) -> docs/BATTLE_RECOVERY.md |
| `0x0017E4D8` | `ChickenWeaponStartCooldown` | `V` | Starts reload cooldown at body+0x1E0/0x1E4 (3.0s native, only while the weapon cheat is on); wrapped: always initialised, ChickenReload -> docs/BATTLE_RECOVERY.md |
| `0x0017E5C8` | `ChickenWeaponUpdate` | `V` | Advances projectile flight, reload state machine, and collision checks -> docs/BATTLE_RECOVERY.md |
| `0x0017E718` | `ChickenWeaponDetonate` | `V` | Triggers explosion SFX, particle burst, and radial shockwave at impact point -> docs/BATTLE_RECOVERY.md |
| `0x0017EA10` | `ChickenWeaponInit` | `V` | Initializes projectile scene nodes, SFX handles, and weapon registry entry -> docs/BATTLE_RECOVERY.md |
| `0x00186DC8` | `BuildTransmissionShiftTable` | `I` | Builds shift data before the NASCAR transmission override -> docs/NASCAR_HOLISTIC_LIFECYCLE_AUDIT.md |
| `0x00188F20` | `CarResetForRespawn` | `V` | Clears velocity, repairs damage/wheels/panels, and resets deform bones -> docs/BATTLE_RECOVERY.md |
| `0x00189648` | `CarApplySolvedContact` | `V` | Receives the solved impulse for a contact body -> src/netplay_trace.cpp |
| `0x0018AA68` | `CarSetBrake` | `V` | Stores footbrake into car + 0x1B74; wrapped by KillableChallengers (wrecked challenger brakes) -> docs/CAREER_UNLOCKS.md |
| `0x0018AA70` | `CarSetThrottle` | `V` | Stores throttle into car + 0x1B70; wrapped by KillableChallengers (wrecked challenger stops) -> docs/CAREER_UNLOCKS.md |
| `0x0018AA80` | `CarSetSteering` | `V` | Writes normalized steering angle [-1, 1] to car+0x1B6C -> docs/BATTLE_RECOVERY.md |
| `0x0018AAD0` | `CarCanTakeDamage` | `V` | Returns whether car can take damage in current mode; traced by EOD_CAREER_TRACE -> docs/CAREER_UNLOCKS.md |
| `0x0018AD20` | `CarSetScalarDamage` | `V` | Sets normalized scalar damage (car+0x1B54); wrapped for Invincible/GodMode -> docs/GAMEPLAY_MODS_RE.md |
| `0x0018AFE0` | `CarSetupDamageAndPanels` | `V` | Computes chassis mass damage multiplier (car+0x4B0) and panel table; wrapped for DamageScale -> docs/NASCAR_A2_RECOVERY.md |
| `0x0018CA98` | `CarApplyCollisionDamage` | `V` | Evaluates collision impulse, deforms Bone.mvl, and updates damage/wreck state -> docs/CAREER_UNLOCKS.md |
| `0x0018CFE8` | `CarUpdateDetachablePanels` | `V` | Checks bone displacement thresholds against 8 detachable panel rows -> docs/NASCAR_A2_RECOVERY.md |
| `0x0018DBF8` | `CarInitDetachablePanelTable` | `V` | Populates 8 detachable panel entries (doors, hood, decklid, bumpers, fenders) -> docs/NASCAR_A2_RECOVERY.md |
| `0x0018F2A8` | `HumanDriverUpdate` | `V` | Reads pad input, updates steering/ pedals, triggers weapons and Turbo Boost -> docs/GAMEPLAY_MODS_RE.md |
| `0x00190A38` | `DriverWrapperSetActive` | `V` | Driver wrapper (car+0x1C1C): makes a1 (wrapper+8 or +12) the active driver; wrapped for EOD_NETPLAY_DEBUG -> docs/NETPLAY_STATE_SYNC.md |
| `0x00191548` | `ReplayRecordHumanTick` | `V` | Encodes/decodes 6-byte per-tick human control record -> docs/INDEX.md |
| `0x001A2D20` | `AICarUpdate` | `V` | Per-frame AI vehicle controller update; wrapped to drive Battle bots -> docs/BATTLE_RECOVERY.md |
| `0x001B2868` | `DetachedWheelPoolReset` | `V` | Clears 16-entry detached wheel phob ring buffer at 0x00484E68 -> docs/INDEX.md |
| `0x001B2DD8` | `DetachedWheelPoolFreeAll` | `V` | Frees all active detached wheel phobs in 0x00484E68 -> docs/INDEX.md |
| `0x001B2E78` | `DetachedWheelPhobUpdate` | `V` | Steps detached wheel rigid body and settles after 40s lifetime -> docs/INDEX.md |
| `0x001B3068` | `DetachedWheelSpawn` | `V` | Spawns flying wheel phob when a car hub shears off -> docs/INDEX.md |
| `0x001B3180` | `DetachedWheelDebrisResetCount` | `I` | wheel debris count reset (src/debris_pool.cpp; EOD_DIFF) -> docs/NATIVE_RENDERER.md |
| `0x001B3190` | `DetachedWheelDebrisResetRing` | `I` | wheel debris count and ring reset (src/debris_pool.cpp; EOD_DIFF) -> docs/NATIVE_RENDERER.md |
| `0x001B5840` | `TimedDamageFeatUpdate` | `V` | Applies leader/timed damage feat; wrapped for Invincible -> docs/GAMEPLAY_MODS_RE.md |
| `0x001B8370` | `CarRecoveryCountdownUpdate` | `V` | Updates rollover/wrong-way reset timer and SELECT manual recovery -> docs/MANUAL_RECOVERY.md |
| `0x001C31A0` | `CameraDirectorUpdate` | `V` | CameraDirectorUpdate: injects 360 orbit & turntable in showroom/garage -> docs/CAREER_UNLOCKS.md |
| `0x001D2DC8` | `CameraDirectorPlayTrack` | `V` | CameraDirectorPlayTrack: tracks active clip track -> docs/CAREER_UNLOCKS.md |
| `0x001D3FB8` | `StartCrashOrbitPause` | `I` | Requests the single-view crash orbit pause -> docs/NETPLAY_STATE_SYNC.md |
| `0x001D8F58` | `TerrainSnapTransformToGround` | `V` | Raycasts terrain and aligns 4x3 transform to ground height/normal -> docs/BATTLE_RECOVERY.md |
| `0x001DF9A0` | `DeformResetMeshVertices` | `I` | Resets deformed car mesh vertices and bone offsets to rest state -> docs/NASCAR_A2_RECOVERY.md |
| `0x001E0DC8` | `DetachedPanelPoolInit` | `V` | Initializes detached body panel phob pool at 0x00494D60 -> docs/INDEX.md |
| `0x001E1E88` | `DetachedPanelSpawn` | `V` | Spawns detached hood/door/bumper/fender/decklid phob into 0x00494D60 -> docs/INDEX.md |
| `0x001E25C8` | `DetachedPanelPhobUpdate` | `V` | Steps detached panel rigid body physics and ground contacts -> docs/INDEX.md |
| `0x001E29C0` | `DetachedPanelPoolClear` | `V` | Releases all detached panel phobs in 0x00494D60 -> docs/INDEX.md |
| `0x00205218` | `FeatsUnlockAllCheats` | `V` | Writes 0xFFFFFFFF to g_FeatCheatUnlockMask (0x003D18E4) -> docs/GAMEPLAY_MODS_RE.md |
| `0x00205368` | `FeatsGetCompletedUnion` | `V` | Returns union of completed feat bits across career/profile -> docs/GAMEPLAY_MODS_RE.md |
| `0x0020D220` | `MRAnimCreate` | `V` | Creates skeletal animation instance ("mrAnim: num_bones &lt; 60"); checked by EOD_HEAP_CHECK -> docs/INDEX.md |
| `0x0020F2D8` | `ViewportRenderFinish` | `I` | ViewportRenderFinish: lift single-viewport flare check for split-screen parity (src/native_shadows_flares.cpp) -> docs/NATIVE_RENDERER.md |
| `0x0020F4A0` | `VisualCarFrameRender` | `V` | Ordered visual-car model pass between queue begin and flush -> docs/LOD_RUNTIME.md |
| `0x0020FD48` | `SceneCreateCarAndWeapons` | `V` | Constructs visual/physics car scene and attaches weapons; wrapped for AI Battle bots -> docs/BATTLE_RECOVERY.md |
| `0x00211318` | `ViewGetLodDistanceFactor` | `V` | Returns view-count LOD distance multiplier from 0x004062A8 (&#123;1, 1, 2, 2&#125;) -> docs/LOD_CULLING_INVESTIGATION.md |
| `0x00211378` | `ViewGetActiveViewportCount` | `V` | Returns active split-screen viewport count (g_ActiveViewportCount at 0x003D1A74) -> docs/LOD_CULLING_INVESTIGATION.md |
| `0x00212808` | `DrawDistanceApplyOption` | `V` | Maps draw_distance option (0/1/2) to 1150/725/300 at g_DrawDistanceFar (0x00495D58) -> docs/LOD_CULLING_INVESTIGATION.md |
| `0x00212B58` | `CameraBuildViewportProjection` | `V` | Configures per-viewport near/far plane and fog range; wrapped for 2P/Horizon draw distance -> docs/LOD_CULLING_INVESTIGATION.md |
| `0x00212DB0` | `DrawDistanceGetFar` | `V` | Returns g_DrawDistanceFar (0x00495D58) -> docs/LOD_CULLING_INVESTIGATION.md |
| `0x00212DF0` | `ConfigGetHighDetailCar` | `V` | Returns high_detail_car flag -> docs/LOD_CULLING_INVESTIGATION.md |
| `0x00214678` | `GrafTrackLoad` | `V` | Loads track.grf and relocates its mlists; wrapped: DrawDistance scales each LOD group's final cutoff -> docs/LOD_CULLING_INVESTIGATION.md |
| `0x00214B68` | `WorldFrameRender` | `I` | WorldFrameRender: mlist calc and world passes 0..4 around the queued frame -> docs/NATIVE_RENDERER.md |
| `0x00217DF0` | `VisualCarInit` | `V` | Initializes visual car struct (+0x74 handles, +0xF8 LOD records, +0x21C/+0x220/+0x224 pointers) -> docs/LOD_RUNTIME.md |
| `0x002189C8` | `VisualCarSubmitModel` | `V` | Selects active LOD handle from +0x21C[+0x54C] and submits to renderer -> docs/LOD_CULLING_INVESTIGATION.md |
| `0x00218C38` | `VisualCarSubmitWheelsAndParts` | `V` | Submits car wheels, windows, and detachable parts for selected LOD -> docs/LOD_CULLING_INVESTIGATION.md |
| `0x00218E68` | `VisualCarBatchSelectAndSubmit` | `V` | Selects LOD index and submits all active visual cars in g_VisualCarList (0x003D1C90) -> docs/LOD_RUNTIME.md |
| `0x0021ABF8` | `VisualCarLoadLodTable` | `V` | Parses %s.car/lod.val, loads Low0..LowN.mod handles; wrapped for LOD threshold scaling -> docs/LOD_RUNTIME.md |
| `0x0021C130` | `VisualCarCloneShared` | `V` | Clones visual car object aliasing shared model handles (+0x74) and LOD table (+0xF8) -> docs/LOD_RUNTIME.md |
| `0x0021C370` | `VisualCarUpdateTransforms` | `V` | Walks the visual-car roster and updates each transform -> docs/LOD_RUNTIME.md |
| `0x0021C6E0` | `VisualCarSelectLodIndex` | `V` | Computes camera distance and selects LOD index (+0x54C) for a single visual car -> docs/LOD_RUNTIME.md |
| `0x00220788` | `WheelSelectSlowOrFastModel` | `V` | Chooses 3D slow wheel mesh vs card fast wheel by speed/LOD; wrapped for Cup wheels -> docs/NASCAR_CUP_WHEELS.md |
| `0x00223800` | `SkyDestroy` | `I` | SkyDestroy (vtable 0x408318 slot 2) -> docs/NATIVE_RENDERER.md |
| `0x00223858` | `SkyDraw` | `I` | SkyDraw: dome parts through the draw queue -> docs/NATIVE_RENDERER.md |
| `0x00227EE8` | `ChickenWeaponCreateForCar` | `V` | Constructs and registers a chicken launcher for car slot -> docs/BATTLE_RECOVERY.md |
| `0x0023C400` | `LoadEngineSound` | `I` | Loads retail engine parameters or the NASCAR ESFX override -> docs/NASCAR_HOLISTIC_LIFECYCLE_AUDIT.md |
| `0x0023C8D0` | `MixEngineSound` | `I` | Updates the running car engine mix -> docs/NASCAR_HOLISTIC_LIFECYCLE_AUDIT.md |
| `0x00270C10` | `MenuRun` | `I` | Runs one menu screen to a result; wrapped to auto-answer the Arcade single/multi prompt for online events -> docs/NETPLAY_STATE_SYNC.md |
| `0x002A1298` | `MainMenuUpdate` | `V` | Main menu state machine; wrapped by EOD_DIRECT_START -> docs/INDEX.md |
| `0x002A75E0` | `SinglePlayerCarSelectUpdate` | `V` | Action/Single car selection screen; wrapped by EOD_DIRECT_START -> docs/INDEX.md |
| `0x002A8EF0` | `CarChooseSetLabel` | `V` | Stores the text pointer at a0+4; wrapped for the Arcade paint-label badge -> docs/UI_MENU_ENGINE.md |
| `0x002B6DB8` | `CheatExecuteMasterUnlock` | `V` | Master unlock helper calling track, feat, Eve, and Dare unlock routines -> docs/GAMEPLAY_MODS_RE.md |
| `0x002BEC08` | `TitleScreenUpdate` | `V` | Title screen update; wrapped by EOD_DIRECT_START -> docs/INDEX.md |
| `0x002C0BB8` | `ArcadeSingleOrMultiPromptScreen` | `I` | Main menu ACTION: s_and_m.lyt 'single / multi' prompt (MenuRun call at 0x2C0DC0 returns 1 = single, 4 = multi, -1 = back), then GameDoSingle; auto-answered single for online events -> docs/NETPLAY_STATE_SYNC.md |
| `0x002C1224` | `CareerStripMasterCheatBit` | `V` | Clears bit 0 of g_CheatMask (0x003C4190) on Career entry -> docs/GAMEPLAY_MODS_RE.md |
| `0x002C1A20` | `LoadingScreenEventProgress` | `V` | Event/race archive loading progress callback (0x004AF6C0); wrapped for NVMe turbo loading -> docs/INDEX.md |
| `0x002C2188` | `LoadingScreenMenuProgress` | `V` | Front-end/menu archive loading progress callback (0x004AF6C0); wrapped for NVMe turbo loading -> docs/INDEX.md |
| `0x002C7340` | `SinglePlayerTrackSelectUpdate` | `V` | Action/Single track selection screen; wrapped by EOD_DIRECT_START -> docs/INDEX.md |
| `0x002CD418` | `CareerUnlockAllVenueEves` | `V` | Unlocks all Eve events across Career venues -> docs/GAMEPLAY_MODS_RE.md |
| `0x002D58E8` | `CareerFreeRoamRun` | `V` | Runs Career dirt free-roam / challenge driving loop; wrapped by EOD_CAREER_EVE -> docs/CAREER_UNLOCKS.md |
| `0x002DED18` | `AutoShopPurchasePart` | `V` | Validates and purchases an upgrade part; wrapped by MultiStageUpgrades -> docs/CAREER_UPGRADES_DECOMPILATION.md |
| `0x002DFDF8` | `AutoShopGetClassPartMask` | `V` | Returns 32-bit part eligibility bitmask for chassis class -> docs/CAREER_UPGRADES_DECOMPILATION.md |
| `0x002E0948` | `CareerGetPlayerCash` | `V` | Returns current Career cash balance from 0x00496E90 -> docs/CAREER_UNLOCKS.md |
| `0x002E0958` | `CareerAddPlayerCash` | `V` | Adds delta to Career cash balance (clamped to [0, 9999999]) -> docs/CAREER_UNLOCKS.md |
| `0x002E0F10` | `CareerGetPlayerRank` | `V` | Returns player rank index in 0x00497048; wrapped by CareerRank -> docs/CAREER_UNLOCKS.md |
| `0x002E1380` | `CDBupgr_GetCarTuningBlock` | `V` | Copies 0x4C-byte CarTuningBlock for car slot -> docs/CAREER_UPGRADES_DECOMPILATION.md |
| `0x002E1870` | `CDBupgr_GetCarPart` | `V` | Queries installed part key for car slot and category -> docs/CAREER_UPGRADES_DECOMPILATION.md |
| `0x002E18E0` | `CDBupgr_RemovePart` | `V` | Removes installed part from car slot and category -> docs/CAREER_UPGRADES_DECOMPILATION.md |
| `0x002E1960` | `CDBupgr_AddPart` | `V` | Appends installed part record to CDBupgr -> docs/CAREER_UPGRADES_DECOMPILATION.md |
| `0x002E1BB0` | `CareerGetGarageCarCount` | `V` | Returns number of cars currently owned in garage -> docs/CAREER_UPGRADES_DECOMPILATION.md |
| `0x002E1BC0` | `CareerAddCarToGarage` | `V` | Allocates and initializes new 0x300-byte garage slot -> docs/CAREER_UPGRADES_DECOMPILATION.md |
| `0x002E2708` | `AutoShopGetVehicleStats` | `V` | Computes ratings and applies +1 per installed category -> docs/CAREER_UPGRADES_DECOMPILATION.md |
| `0x002E35F0` | `AutoShopSetAvailable` | `V` | Builds 5-slot dealer stock array at 0x00497254; wrapped by AllCars with L1/R1 paging -> docs/CAREER_UNLOCKS.md |
| `0x002E3BC8` | `CareerCalcTradeInDepreciation` | `V` | Computes 10% trade-in depreciation; wrapped by FreeSwap to return 0 -> docs/CAREER_UNLOCKS.md |
| `0x002E3E70` | `CareerGetOwnedCarResaleValue` | `V` | Computes 90% resale value of owned car; wrapped by FreeSwap for 100% refund -> docs/CAREER_UNLOCKS.md |
| `0x002E5200` | `CareerIsEveRankEligible` | `V` | Tests whether player rank qualifies for an Eve; wrapped by OpenCareer -> docs/CAREER_UNLOCKS.md |
| `0x002E5758` | `CareerLoadChallengesVal` | `V` | Loads challenges.val / home_challenges.val into 0x003CD910; wrapped by OpenCareer -> docs/CAREER_UNLOCKS.md |
| `0x002E6C78` | `CareerApplyPostEveRank` | `V` | Applies new player rank after an Eve; wrapped by CareerRank to prevent forced retirement -> docs/CAREER_UNLOCKS.md |
| `0x00304D50` | `FlareRender` | `I` | FlareRender: sun glare & point-light flares (src/native_shadows_flares.cpp) -> docs/NATIVE_RENDERER.md |
| `0x00325728` | `WaterDraw` | `I` | WaterDraw(surface): tiles through the immediate geometry API -> docs/NATIVE_RENDERER.md |
| `0x00325E40` | `WaterSimulate` | `I` | WaterSimulate: car splashes -> docs/NATIVE_RENDERER.md |
| `0x00326168` | `WaterDrawIfPresent` | `I` | WaterDrawIfPresent -> docs/NATIVE_RENDERER.md |
| `0x00326188` | `WaterCreate` | `I` | WaterCreate(pos, axis a, axis b): only with one view; SplitScreenParity creates it in split screen too (P8) -> docs/NATIVE_RENDERER.md |
| `0x00331DF0` | `Panic` | `V` | Fatal error handler panic(fmt, ...); logs message and halts -> docs/INDEX.md |
| `0x00331E48` | `DebugPrintf` | `V` | Retail stripped debug printf(fmt, ...); replaced by runtime logger (--log game) -> docs/INDEX.md |
| `0x00337718` | `TimerGetMs` | `V` | Returns elapsed timer milliseconds; wrapped to skip artificial post-load & memory card wait loops -> docs/INDEX.md |
| `0x0033D408` | `StrmMountArchive` | `V` | Mounts stream archive ("strm: '%s' not found") -> docs/INDEX.md |
| `0x0033D4F8` | `StrmFindFile` | `V` | Looks up file path in mounted stream TOC; wrapped for mod overlay & missing-file log -> docs/INDEX.md |
| `0x0033D8E8` | `StrmOpenFile` | `V` | Opens stream file handle by TOC index -> docs/INDEX.md |
| `0x0033EC78` | `FrameWaitAndService` | `V` | Waits vblank/draw completion via 0035C3F8, services system work, then clears transient input; editor publication boundary -> docs/TRACK_ENVIRONMENT_WORKFLOW.md |
| `0x0033ECB8` | `FogConfigureRange` | `V` | Sets scene fog start/end distances from camera far plane -> docs/LOD_CULLING_INVESTIGATION.md |
| `0x0034AF98` | `RenderQueueFlush` | `I` | Flush(layer, set) -> docs/NATIVE_RENDERER.md |
| `0x0034B140` | `RenderQueueAppendModelBatches` | `I` | append a model's batches to the queue -> docs/NATIVE_RENDERER.md |
| `0x0034BDA8` | `ModelSubmitVu1Packets` | `V` | Submits loaded .mod VIF/VU1 packet chain to scene draw list -> docs/LOD_CULLING_INVESTIGATION.md |
| `0x0034BF90` | `RenderQueueAppendWithoutMaterial` | `I` | queue draw records without material -> docs/NATIVE_RENDERER.md |
| `0x0034C208` | `ShadowSubmit` | `I` | projected shadow submit (src/native_shadows_flares.cpp + render_trace.cpp) -> docs/NATIVE_RENDERER.md |
| `0x0034C4B0` | `ShadowSubmitMasked` | `I` | projected shadow submit (layer mask, src/native_shadows_flares.cpp + render_trace.cpp) -> docs/NATIVE_RENDERER.md |
| `0x0034C798` | `ShadowEnd` | `I` | ShadowEnd: close & composite shadow RT (src/native_shadows_flares.cpp) -> docs/NATIVE_RENDERER.md |
| `0x0034C7D0` | `ShadowBegin` | `I` | ShadowBegin: copy dir, open shadow RT, snapshot main viewport (src/native_shadows_flares.cpp) -> docs/NATIVE_RENDERER.md |
| `0x0034C828` | `RenderQueueClearBuckets` | `I` | Clears both bucket sets and frame flags -> docs/EE_RENDER_SUBMISSION.md |
| `0x0034C860` | `RenderQueueFlushLayer9AndReset` | `I` | flush layer 9, reset queue -> docs/NATIVE_RENDERER.md |
| `0x0034C8C0` | `RenderQueueFlushSingleLayer` | `I` | Flushes one layer of set 1 and resets the queue on layer 9 -> docs/EE_RENDER_SUBMISSION.md |
| `0x0034C930` | `RenderQueueFlushLayers0To8` | `I` | flush layers 0..8 -> docs/NATIVE_RENDERER.md |
| `0x0034C9C0` | `RenderQueueFrameBegin` | `I` | FrameBegin: open queue set 1 -> docs/NATIVE_RENDERER.md |
| `0x0034C9F8` | `BonePaletteUpload` | `I` | BonePaletteUpload: skinned pose to VU1 (src/bone_pose.cpp) -> docs/NATIVE_RENDERER.md |
| `0x0034CA18` | `DentOffsetUpload` | `I` | DentOffsetUpload: forwards to 0x35DD28 (src/bone_pose.cpp, readable C++; EOD_DIFF) -> docs/NATIVE_RENDERER.md |
| `0x0034CC98` | `RenderQueueSubmitWorldModel` | `I` | queue a world-space model (src/render_queue.cpp) -> docs/NATIVE_RENDERER.md |
| `0x0034CEF0` | `ModelLoadFromArchive` | `V` | Parses .mod geometry from archive and returns model handle -> docs/LOD_CULLING_INVESTIGATION.md |
| `0x0034D088` | `RenderQueueFreePool` | `I` | Releases the model table and draw-record pool -> docs/EE_RENDER_SUBMISSION.md |
| `0x0034D1F8` | `RenderQueueAllocatePool` | `I` | Allocates the model table and draw-record pool and clears the buckets -> docs/EE_RENDER_SUBMISSION.md |
| `0x0034D328` | `DisplaySetAspectMode` | `V` | Sets aspect mode (0=4:3, 1=16:9 widescreen, 2=letterbox) and xScale at 0x003DD658 -> docs/NATIVE_CAMERA_ASPECT.md |
| `0x0034E308` | `FrustumTestSphere` | `V` | Tests world sphere (center $a0, radius $f12) against camera frustum -> docs/LOD_CULLING_INVESTIGATION.md |
| `0x0034E530` | `ProjectionSetPerspective` | `V` | Computes perspective projection matrix, near/far (0x004CD370), and frustum tangents -> docs/NATIVE_CAMERA_ASPECT.md |
| `0x0034EE70` | `SphereImmSubmit` | `I` | SphereImmSubmit(obj*) -> docs/NATIVE_RENDERER.md |
| `0x0034EEB8` | `SphereImmSubmitTransformed` | `I` | SphereImmSubmitTransformed(obj*, mat*) -> docs/NATIVE_RENDERER.md |
| `0x0034F620` | `ProjectionGetFovLodScale` | `V` | Returns tan(ref_fov/2)/tan(cur_fov/2) LOD distance compensation -> docs/LOD_CULLING_INVESTIGATION.md |
| `0x0034FA98` | `CameraCalcDistanceToPoint` | `V` | Returns Euclidean distance from active camera (0x004CD31C) to world point -> docs/LOD_CULLING_INVESTIGATION.md |
| `0x00352D28` | `TextureSubsystemInit` | `V` | Initializes GS texture manager and allocates mip0 streaming cache (0x64000 bytes) -> docs/TEXTURE_FORMAT_NOTES.md |
| `0x003537F0` | `TextureRegisterHiResMip0` | `V` | Registers loaded .tm0 hi-res texture payload with texture cache entry -> docs/LOD_CULLING_INVESTIGATION.md |
| `0x003543D0` | `TextureMip0PoolInit` | `V` | Allocates ring buffer for on-demand .tm0 high-res mip0 textures (0x004A9830) -> docs/TEXTURE_FORMAT_NOTES.md |
| `0x003545B8` | `TextureLoadHiResTm0` | `V` | Streams .tm0 high-res mip0 companion for a .tex texture -> docs/LOD_CULLING_INVESTIGATION.md |
| `0x00354838` | `TextureMip0PoolResize` | `V` | Resizes on-demand .tm0 ring buffer allocation -> docs/TEXTURE_FORMAT_NOTES.md |
| `0x003582B8` | `MlistVisibilityCalc` | `V` | Per-frame mlist sphere/group/model visibility into the scratchpad; wrapped for EOD_CULL_TRACE counts -> docs/LOD_CULLING_INVESTIGATION.md |
| `0x00358BD0` | `WorldRenderPass` | `I` | WorldRenderPass(pass): DMA REFs to the visible world batches -> docs/NATIVE_RENDERER.md |
| `0x0035A810` | `VifWriteUnpackMscal` | `I` | VifWriteUnpackMscal (src/bone_pose.cpp, readable C++; EOD_DIFF checks it) -> docs/NATIVE_RENDERER.md |
| `0x0035B3D0` | `Vu1WriteCameraPacket` | `I` | camera packet (VU1 qwords 1..16) -> docs/NATIVE_RENDERER.md |
| `0x0035BBD0` | `DisplayCopyBuildPacket` | `V` | Builds the display-history composition packet and updates its blend countdown -> docs/NATIVE_RENDERER.md |
| `0x0035BE08` | `BootstrapIconBuildQuad` | `V` | Projects the rotating loading icon and builds its ordered display packet -> docs/NATIVE_RENDERER.md |
| `0x0035C460` | `FrameWaitVblank` | `V` | Idle busy-wait loop for vblank counter increment -> docs/INDEX.md |
| `0x0035C528` | `FrameWaitDrawDone` | `V` | Idle busy-wait loop for GS draw-done state (1 or 7) -> docs/INDEX.md |
| `0x0035CAA0` | `ImmediateDrawIndexedTris` | `I` | ImmediateDrawIndexedTris(verts*, numVerts, indices*, numIndices) + cockpit quad (0x219C48) -> docs/NATIVE_RENDERER.md |
| `0x0035CB88` | `Vu1EmitQueuedBatch` | `I` | emit one queued batch to the VU1 DMA chain -> docs/NATIVE_RENDERER.md |
| `0x0035CBB8` | `PacketCommit` | `I` | PacketCommit(qwc) (0x366CD0) -> docs/NATIVE_RENDERER.md |
| `0x0035CD28` | `Vu1WriteMatrixPacket` | `I` | matrix packet (VU1 TOPS+0..6) -> docs/NATIVE_RENDERER.md |
| `0x0035D170` | `ShadowEmitBatchPass` | `I` | ShadowEmitBatchPass: emit matrix + shadow batch DMA REF (src/native_shadows_flares.cpp) -> docs/NATIVE_RENDERER.md |
| `0x0035D298` | `ShadowEmitBatch` | `I` | emit one shadow batch -> docs/NATIVE_RENDERER.md |
| `0x0035DBD8` | `BonePaletteWrite` | `I` | BonePaletteWrite (src/bone_pose.cpp, readable C++; EOD_DIFF checks it) -> docs/NATIVE_RENDERER.md |
| `0x0035DD28` | `DentOffsetWrite` | `I` | DentOffsetWrite: car dent offsets to VU1 0x90 (src/bone_pose.cpp, readable C++; EOD_DIFF) -> docs/NATIVE_RENDERER.md |
| `0x0035DEE0` | `WorldPacketBegin` | `I` | WorldPacketBegin(qwc) -> docs/NATIVE_RENDERER.md |
| `0x0035DF10` | `ImmediateBegin` | `I` | ImmediateBegin(numVerts) (VU1 0x0270) -> docs/NATIVE_RENDERER.md |
| `0x0035F9A0` | `TextureBindBuild` | `I` | Builds a VIF texture binding from the game texture and mip records -> docs/EE_RENDER_SUBMISSION.md |
| `0x0035FC40` | `TextureUploadBuild` | `I` | palette or mip transfer from 0x35EEA8 (src/native_texture_upload.cpp) -> docs/EE_RENDER_SUBMISSION.md |
| `0x00360E18` | `GsStateInit` | `I` | GS state init: publishes its fog constants to the native feed (src/native_fog.cpp) -> docs/NATIVE_RENDERER.md |
| `0x00361468` | `ImmediatePacketBegin` | `I` | ImmediatePacketBegin(numVerts) -> docs/NATIVE_RENDERER.md |
| `0x00361708` | `ImmediateVertex` | `I` | ImmediateVertex: readable C++ (src/native_effects_imm.cpp, R4 A2; water/flare/cockpit/immediate) -> docs/NATIVE_RENDERER.md |
| `0x00361BC8` | `ImmediateEnd` | `I` | ImmediateEnd() -> docs/NATIVE_RENDERER.md |
| `0x00361C30` | `ImmStaticEmitRef` | `I` | ImmStaticEmitRef(bufObj*) -> docs/NATIVE_RENDERER.md |
| `0x00361ED8` | `ImmStaticDraw` | `I` | ImmStaticDraw(bufObj*) -> docs/NATIVE_RENDERER.md |
| `0x00361F80` | `RenderStateCommit` | `I` | Builds the ordered material state packet, including 0x362588 -> docs/EE_RENDER_SUBMISSION.md |
| `0x003639D0` | `ParticleAdd` | `I` | ParticleAdd(col_rgb, col_alpha, size, x, y, z, angle) -> docs/NATIVE_RENDERER.md |
| `0x00363B68` | `ParticleEnd` | `I` | ParticleEnd() -> docs/NATIVE_RENDERER.md |
| `0x00363B98` | `ParticleBegin` | `I` | ParticleBegin(count, scale) (VU1 0x08E0) -> docs/NATIVE_RENDERER.md |
| `0x00363C18` | `AtlasSpriteAdd` | `I` | AtlasSpriteAdd(r128 col, tile, size, x, y, z) -> docs/NATIVE_RENDERER.md |
| `0x00363D48` | `AtlasSpriteEnd` | `I` | AtlasSpriteEnd() -> docs/NATIVE_RENDERER.md |
| `0x00363D78` | `AtlasSpriteBegin` | `I` | AtlasSpriteBegin(count, gridSize) (VU1 0x05E0) -> docs/NATIVE_RENDERER.md |
| `0x00363DE8` | `SpriteAdd` | `I` | SpriteAdd(r128 col, flip, size, x, y, z) -> docs/NATIVE_RENDERER.md |
| `0x00363F18` | `SpriteEnd` | `I` | SpriteEnd() -> docs/NATIVE_RENDERER.md |
| `0x00363F48` | `SpriteBegin` | `I` | SpriteBegin(count) (VU1 0x01B8) -> docs/NATIVE_RENDERER.md |
| `0x00363FF8` | `ParticlePacketReserve` | `I` | ParticlePacketReserve(state*) -> docs/NATIVE_RENDERER.md |
| `0x003642B8` | `AtlasSpritePacketReserve` | `I` | AtlasSpritePacketReserve(state*) [RA 0x3642F4] -> docs/NATIVE_RENDERER.md |
| `0x00364548` | `SpritePacketReserve` | `I` | SpritePacketReserve(state*) -> docs/NATIVE_RENDERER.md |
| `0x00364D18` | `ImmediateVertexContinue` | `I` | ImmediateVertexContinue(state*, colour, strip, x, y, z, u, v) -> docs/NATIVE_RENDERER.md |
| `0x003652A8` | `TextureSetLodState` | `I` | TextureSetLodState: TEX1 K template 0x4D8BAC / MXL 0x4D8BBC (src/native_texstate.cpp) -> docs/NATIVE_RENDERER.md |
| `0x00365308` | `LodBiasSet` | `I` | LodBiasSet: sprite/particle K delta 0x4D8BB8, publishes after the original (src/native_texstate.cpp) -> docs/NATIVE_RENDERER.md |
| `0x003653F8` | `GsFogWriteTables` | `V` | Computes and uploads GS FOG / fog-table values for current pass -> docs/LOD_CULLING_INVESTIGATION.md |
| `0x00365428` | `FogSetColour` | `I` | FogSetColour: FOGCOL state 0x4D8B80 (src/native_fog.cpp) -> docs/NATIVE_RENDERER.md |
| `0x003654E0` | `BlendSelect` | `I` | BlendSelect: ALPHA_1 select 0x4D8B78 (src/native_texstate.cpp) -> docs/NATIVE_RENDERER.md |
| `0x00365540` | `RenderFlagsCommit` | `I` | RenderFlagsCommit: 0x4D8BC8, bit 3 = GS PRIM.FGE (src/native_fog.cpp) -> docs/NATIVE_RENDERER.md |
| `0x00365578` | `GsStateReset` | `I` | GS state reset: publishes the LOD/blend values it stored (src/native_texstate.cpp) -> docs/NATIVE_RENDERER.md |
| `0x00365878` | `DmaBankCompletionFence` | `V` | Fence for the active DMA bank -> src/native_texture_upload.cpp |
| `0x00366C88` | `DmaPacketReserveTop` | `I` | packet reserve (top): tagged for VU1 start attribution (render_trace) -> docs/NATIVE_RENDERER.md |
| `0x00366D30` | `DmaPacketReserve` | `I` | packet reserve: tagged for VU1 start attribution -> docs/NATIVE_RENDERER.md |
| `0x00366D78` | `DmaSecondManagerPacketReserve` | `I` | packet reserve, second manager: tagged for VU1 start attribution -> docs/NATIVE_RENDERER.md |
| `0x00366DD8` | `DmaSecondManagerPacketReserveAlternate` | `I` | packet reserve, second manager: tagged for VU1 start attribution -> docs/NATIVE_RENDERER.md |
| `0x003670C8` | `MoviePlay` | `V` | Plays PSS/IPU full-motion video by name; wrapped for EOD_SKIP_MOVIES -> docs/INDEX.md |
| `0x003698E8` | `HomebaseBuildMenu` | `V` | Builds Homebase hub / AutoShop / Garage / Challengers UI menu list -> docs/CAREER_UNLOCKS.md |
| `0x0036E9C0` | `DealerBuyScreen` | `V` | Dealership Buy screen MenuRun execution loop -> docs/CAREER_UNLOCKS.md |
| `0x003702F0` | `AutoShopUpdateSelection` | `V` | Per-frame AutoShop car list update; wrapped to turn dealer pages on L1/R1 -> docs/CAREER_UNLOCKS.md |
| `0x00370608` | `DealerBuySelected` | `V` | Buy screen: trade/pay flow for the highlighted car (a1 = row); returns nonzero when a car was bought; wrapped for dealer paging -> docs/CAREER_UNLOCKS.md |
| `0x00370DD8` | `DealerGetSlotForCar` | `V` | Maps vehicle to dealer yard slot without panicking -> docs/CAREER_UNLOCKS.md |
| `0x00381BB8` | `ResetEE` | `V` | PS2SDK syscall 0x01 |
| `0x00381BC8` | `SetGsCrt` | `V` | PS2SDK syscall 0x02 (interlace, display mode, frame/field) |
| `0x00381BD8` | `Exit` | `V` | PS2SDK syscall 0x04 |
| `0x00381C38` | `ExecPS2` | `V` | PS2SDK syscall 0x07 |
| `0x00381C78` | `AddIntcHandler` | `V` | PS2SDK syscall 0x10 |
| `0x00381C88` | `RemoveIntcHandler` | `V` | PS2SDK syscall 0x11 |
| `0x00381C98` | `AddDmacHandler` | `V` | PS2SDK syscall 0x12 |
| `0x00381CA8` | `RemoveDmacHandler` | `V` | PS2SDK syscall 0x13 |
| `0x00381CB8` | `_EnableIntc` | `V` | PS2SDK syscall 0x14 |
| `0x00381CC8` | `_DisableIntc` | `V` | PS2SDK syscall 0x15 |
| `0x00381CD8` | `_EnableDmac` | `V` | PS2SDK syscall 0x16 |
| `0x00381CE8` | `_DisableDmac` | `V` | PS2SDK syscall 0x17 |
| `0x00382198` | `TerminateThread` | `V` | PS2SDK syscall 0x25 |
| `0x00382218` | `ChangeThreadPriority` | `V` | PS2SDK syscall 0x29 |
| `0x00382238` | `RotateThreadReadyQueue` | `V` | PS2SDK syscall 0x2B |
| `0x00382278` | `GetThreadId` | `V` | PS2SDK syscall 0x2F |
| `0x003822A8` | `SleepThread` | `V` | PS2SDK syscall 0x32 |
| `0x003822B8` | `WakeupThread` | `V` | PS2SDK syscall 0x33 |
| `0x003822C8` | `iWakeupThread` | `V` | PS2SDK syscall 0x34 |
| `0x00382398` | `EndOfHeap` | `V` | PS2SDK syscall 0x3E |
| `0x00382468` | `CreateSema` | `V` | PS2SDK syscall 0x40 |
| `0x00382478` | `DeleteSema` | `V` | PS2SDK syscall 0x41 |
| `0x00382488` | `SignalSema` | `V` | PS2SDK syscall 0x42 |
| `0x00382498` | `iSignalSema` | `V` | PS2SDK syscall 0x43 |
| `0x003824A8` | `WaitSema` | `V` | PS2SDK syscall 0x44 |
| `0x003824B8` | `PollSema` | `V` | PS2SDK syscall 0x45 |
| `0x00382528` | `FlushCache` | `V` | PS2SDK syscall 0x64 |
| `0x00382568` | `GsGetIMR` | `V` | PS2SDK syscall 0x70 |
| `0x00382578` | `GsPutIMR` | `V` | PS2SDK syscall 0x71 |
| `0x00382598` | `SetVSyncFlag` | `V` | PS2SDK syscall 0x73 |
| `0x003825B8` | `sceSifSetDma` | `V` | PS2SDK syscall 0x77 |
| `0x003835B0` | `sceSifSendCmd` | `V` | SIF command packet send |
| `0x00383AA0` | `sceSifBindRpc` | `V` | SIF RPC bind client to IOP server SID |
| `0x00383C40` | `sceSifCallRpc` | `V` | SIF RPC synchronous/asynchronous call |
| `0x00383DF0` | `sceSifCheckStatRpc` | `V` | SIF RPC completion check |
| `0x00386C90` | `CareerJumpTo` | `V` | Pause menu Jump To (action 9): teleport list 0x386DE8, Eve list 0x387080 -> docs/CAREER_WARP.md |
| `0x003896E8` | `GsExecuteLoadImage` | `I` | normal-DMA image submitter used by 0x35B060 -> docs/EE_RENDER_SUBMISSION.md |
| `0x0038F868` | `scePadInit` | `V` | libpad init (SID 0x80000100) -> docs/INPUT_CONTINUATION.md |
| `0x0038FB40` | `scePadPortOpen` | `V` | libpad open controller port/slot -> docs/INPUT_CONTINUATION.md |
| `0x0038FF40` | `scePadRead` | `V` | libpad read 32-byte DualShock2 pad DMA buffer -> docs/INPUT_CONTINUATION.md |
| `0x00390228` | `scePadGetState` | `V` | libpad query controller state (6 = PadStateStable) -> docs/INPUT_CONTINUATION.md |
| `0x003906A0` | `scePadSetMainMode` | `V` | libpad enable DualShock analog mode & lock -> docs/INPUT_CONTINUATION.md |
| `0x00390B60` | `scePadSetActDirect` | `V` | libpad send actuator rumble speeds -> docs/INPUT_CONTINUATION.md |
| `0x003919A0` | `sceMcInit` | `V` | libmc memory card init -> docs/INDEX.md |
| `0x00395118` | `sceCdRead` | `V` | libcdvd sector read -> docs/INDEX.md |
| `0x00399090` | `sceIpuInit` | `V` | libipu MPEG/IPU decoder init -> docs/INDEX.md |
| `0x0039AFB0` | `MovieBitBufferRefill` | `V` | Consumes/refills IPU video bitstream buffer; fast-pathed in movie_bits.cpp -> docs/INDEX.md |
| `0x003A4A10` | `sceSifRebootIop` | `V` | Reboots IOP with replacement image -> docs/INDEX.md |
| `0x003A4CD8` | `sceSifLoadModule` | `V` | Loads IRX module onto IOP -> docs/INDEX.md |
| `0x003A6010` | `malloc` | `V` | newlib heap malloc |
| `0x003A6030` | `free` | `V` | newlib heap free |
| `0x003A60E0` | `printf` | `V` | newlib printf; mirrored to host log -> docs/INDEX.md |
| `0x003A6470` | `sprintf` | `V` | newlib sprintf |
| `0x003A6BC0` | `memcpy` | `V` | newlib memcpy |
| `0x003A6EB0` | `memset` | `V` | newlib memset |
| `0x003A7620` | `strcmp` | `V` | newlib strcmp |
| `0x003A77C8` | `strcpy` | `V` | newlib strcpy |
| `0x003A79A0` | `strlen` | `V` | newlib strlen |
| `0x003C4190` | `g_CheatMask` | `V` | Active gameplay cheat bitmask (bit 0=master, 1=turbo, 3=weapon, 4=mortar, 8=onehit) -> docs/GAMEPLAY_MODS_RE.md |
| `0x003C4370` | `g_HudLeftQueueX` | `V` | Left race HUD anchor X coordinate -> docs/HUD_EDGE_ANCHORS.md |
| `0x003C4600` | `g_HudRightQueueX` | `V` | Right race HUD anchor X coordinate -> docs/HUD_EDGE_ANCHORS.md |
| `0x003C61A8` | `g_EveContestTable` | `V` | Retail 320-entry Eve contest descriptor table (relocated to 512 entries at 0x00090000) -> docs/BATTLE_RECOVERY.md |
| `0x003CBF48` | `g_PointsUnlockCount` | `V` | Number of loaded rows in g_PointsUnlockRoster -> docs/GAMEPLAY_MODS_RE.md |
| `0x003CBF58` | `g_PointsUnlockRoster` | `V` | 32-entry points unlock table (16-byte stride) -> docs/GAMEPLAY_MODS_RE.md |
| `0x003CD190` | `g_PrimaryCourseCache` | `V` | Loaded primary course waypoint cache (tag 0x104F128B, 60-byte nodes) -> docs/BATTLE_NAVIGATION.md |
| `0x003CD910` | `g_CareerChallengesTable` | `V` | Loaded Career challenges.val / home_challenges.val table -> docs/CAREER_UNLOCKS.md |
| `0x003CDA24` | `g_CareerChallengePromptState` | `V` | Career free-roam challenger prompt state (0=wait, 1=prompt, 6=dismissed) -> docs/CAREER_UNLOCKS.md |
| `0x003CDA78` | `g_CareerActiveChallengerPtr` | `V` | Pointer to active Highway challenger entry (+8 = car_idx) -> docs/CAREER_UNLOCKS.md |
| `0x003CDA8C` | `g_RaceTick` | `I` | netplay state sync -> docs/NETPLAY_STATE_SYNC.md |
| `0x003CDACC` | `g_RaceClockSeconds` | `V` | Monotonic race simulation clock in seconds (float) -> docs/BATTLE_RECOVERY.md |
| `0x003CE3F8` | `g_WeaponRegistry` | `V` | 12-byte weapon registry rows &#123;owner_idx, slot, interface_ptr&#125; -> docs/BATTLE_RECOVERY.md |
| `0x003CE4B8` | `g_WeaponRegistryCount` | `V` | Active row count in g_WeaponRegistry -> docs/BATTLE_RECOVERY.md |
| `0x003CF194` | `g_BattleMasterPtr` | `V` | Active BattleMaster instance pointer -> docs/BATTLE_RECOVERY.md |
| `0x003D18E0` | `g_FeatCompletedMask` | `V` | Bitmask of completed Career feats -> docs/GAMEPLAY_MODS_RE.md |
| `0x003D18E4` | `g_FeatCheatUnlockMask` | `V` | Bitmask of unlocked feat cheats -> docs/GAMEPLAY_MODS_RE.md |
| `0x003D1A74` | `g_ActiveViewportCount` | `V` | Active player/viewport count (1..4) -> docs/LOD_CULLING_INVESTIGATION.md |
| `0x003D1C90` | `g_VisualCarList` | `V` | First 20 visual-car pointers indexed by scene slot -> docs/LOD_RUNTIME.md |
| `0x003D1CE0` | `g_VisualCarSystemActive` | `V` | Boolean set on init and cleared on shutdown (0x21DF40/0x21E070) -> docs/LOD_RUNTIME.md |
| `0x003D73FC` | `g_MainMenuHighlight` | `I` | netplay state sync -> docs/NETPLAY_STATE_SYNC.md |
| `0x003D80E0` | `g_CheatMenuToggles` | `V` | 8-entry int32 toggle array for the UI cheat menu -> docs/GAMEPLAY_MODS_RE.md |
| `0x003D8180` | `g_EventUnlockOverride` | `V` | Non-zero unlocks all Action events in menus -> docs/GAMEPLAY_MODS_RE.md |
| `0x003DD658` | `g_DisplayAspectXScale` | `V` | Horizontal projection scale (1.0 for 4:3, 0.75 for 16:9, 0.8333 for 16:10) -> docs/NATIVE_CAMERA_ASPECT.md |
| `0x004062A8` | `g_ViewCountLodFactors` | `V` | Float[4] per-view-count LOD distance multipliers (&#123;1.0, 1.0, 2.0, 2.0&#125;) -> docs/LOD_CULLING_INVESTIGATION.md |
| `0x00447458` | `g_ParticipantCarTable` | `I` | netplay state sync -> docs/NETPLAY_STATE_SYNC.md |
| `0x0044AE68` | `g_DetachablePanelSpecTable` | `V` | 8-entry detachable car panel helper/group/threshold table -> docs/NASCAR_A2_RECOVERY.md |
| `0x00484E68` | `g_DetachedWheelPhobPool` | `V` | 16-entry detached wheel phob pointer ring (count at 0x00484EA8, next at 0x00484EAC) -> docs/INDEX.md |
| `0x00485098` | `g_RecoveryConfigFlag` | `V` | Vehicle recovery enable flag read by f_001B8370 -> docs/MANUAL_RECOVERY.md |
| `0x0048522C` | `g_ParticipantCount` | `I` | netplay state sync -> docs/NETPLAY_STATE_SYNC.md |
| `0x00485230` | `g_DriverTable` | `I` | netplay state sync -> docs/NETPLAY_STATE_SYNC.md |
| `0x00494000` | `g_PhysicsBodyTable` | `I` | netplay state sync -> docs/NETPLAY_STATE_SYNC.md |
| `0x00494D60` | `g_DetachedPanelPhobPool` | `V` | 16-entry detached body panel phob pointer pool (count at 0x00494DA0) -> docs/INDEX.md |
| `0x00495D58` | `g_DrawDistanceFar` | `V` | Active world far clip / fog distance float (300 / 725 / 1150) -> docs/LOD_CULLING_INVESTIGATION.md |
| `0x00496E80` | `g_CareerState` | `V` | Career state root (+0x10=cash, +0x1C8=rank, +0x2C4=garage, +0x3D4=stock[5]) -> docs/CAREER_UNLOCKS.md |
| `0x004A8AF8` | `g_PrizeUnlockBytes` | `V` | 7-byte prize unlock bitmask array -> docs/GAMEPLAY_MODS_RE.md |
| `0x004A9830` | `g_TextureMip0CacheState` | `V` | Dynamic .tm0 mip0 streaming pool state (+0x10=budget, +0x1C=base, +0x24=end) -> docs/TEXTURE_FORMAT_NOTES.md |
| `0x004CD31C` | `g_CameraWorldPos` | `V` | Active camera world position (vec3) -> docs/LOD_CULLING_INVESTIGATION.md |
| `0x004CD370` | `g_ProjectionNearFar` | `V` | Active projection near (0x004CD370) and far (0x004CD374) planes -> docs/LOD_CULLING_INVESTIGATION.md |

## 4. Runtime HLE Hooks (`config/hle.txt` — 431 hooks)

| Address | Mode | Description / Backing File |
| :--- | :---: | :--- |
| `0x001039B0` | `wrap` | RaceOverPanel ("You Finished Nth In The Event"): a session match leaves the race for the Unified UI results (src/session_start.cpp) |
| `0x00106338` | `wrap` | actual gameplay world/HUD callback: editor-only first-race evidence |
| `0x0010AFA0` | `wrap` | event-type name: Battle (4 AI)/(8 AI) only for an added contest in $v0/$s2 |
| `0x0010BBA0` | `wrap` | post-race screen after the race loop: never for a session match (src/session_start.cpp) |
| `0x001116E0` | `wrap` | RosterResolveCarDescriptions as readable C++ (src/decomp_battle_roster.cpp; EOD_DIFF); Battle (N AI) only: AI drivers/vehicles from every class; native records otherwise |
| `0x00111F10` | `wrap` | src/mod_cars.cpp: a race also holds the added cars' shared archives |
| `0x00112298` | `wrap` | src/mod_cars.cpp: Career sees only the disc's cars and drivers |
| `0x00112948` | `wrap` | src/mod_cars.cpp: and lets them go |
| `0x00112A08` | `wrap` |  |
| `0x00112A70` | `wrap` | the same, for the second place that opens race.res |
| `0x00113FF8` | `wrap` | scope the generic session draw; loading states never establish readiness |
| `0x00114330` | `wrap` | the original pause menu opens: never during an online race (src/netplay_trace.cpp) |
| `0x00114358` | `wrap` | RunRaceContest as readable C++ (src/decomp_race_lifecycle.cpp; EOD_DIFF); finish one online contest after native race cleanup |
| `0x00114860` | `wrap` | ContestRun (src/decomp_session_eve.cpp; EOD_DIFF) |
| `0x001151B0` | `wrap` | CameraViewKey: pad view button cycles every race view (src/hle_camera.cpp) |
| `0x00116558` | `wrap` | the one switch that shows an original in-race menu: the new Pause opens instead (src/session_start.cpp) |
| `0x00117CF0` | `wrap` | GhostSetupSlots as readable C++ (src/decomp_ghost_race.cpp; EOD_DIFF); grid slots past 20 use battle_layout kGhostSlots |
| `0x00119428` | `wrap` | HudGetParticipantDisplayName as readable C++ (src/decomp_battle_roster.cpp; EOD_DIFF); Battle with AI: kill messages name a slot from its description record, not the 4 profile names |
| `0x00119888` | `wrap` | HudDrawLeftRaceRows as readable C++ (src/decomp_hud_audio_cam.cpp; EOD_DIFF); widescreen left edge anchor hook |
| `0x00119F40` | `wrap` | HudDrawRightSpeedRows as readable C++ (src/decomp_hud_audio_cam.cpp; EOD_DIFF); widescreen right edge anchor hook |
| `0x0011DC30` | `wrap` | same right edge for the separate skull/count draw in 00128090 |
| `0x0011F640` | `wrap` | RaceDayDo: retail Starting Sprint + Race Day Wheel (turaceday/turepair/tucar) for offline Career (src/decomp_session_eve.cpp; EOD_DIFF) |
| `0x00120650` | `wrap` | per-event setup: pre-select the requested event once |
| `0x00120BE8` | `wrap` | SelectEvent (src/decomp_session_eve.cpp; EOD_DIFF) |
| `0x00120FB8` | `wrap` | EveHasMoreEvents as readable C++ (src/decomp_race_lifecycle.cpp; EOD_DIFF); returns 0 after an online event completes so GameDoSingle unwinds to the main menu |
| `0x001212C8` | `replace` | Career read standings (vtable +0x64) |
| `0x00121508` | `replace` | Career clear standings (vtable +0x24) |
| `0x00121590` | `replace` | Career record (vtable +0x1C) |
| `0x001218C0` | `replace` | Career tracker init |
| `0x00122338` | `replace` | overall standings (vtable +0x68) |
| `0x00122650` | `replace` | interim standings (vtable +0x50) |
| `0x00122768` | `replace` | reset events (vtable +0x48) |
| `0x00122810` | `replace` | Season simulated standings (vtable +0x24) |
| `0x00122898` | `replace` | Season record and settle (vtable +0x20) |
| `0x001229F0` | `replace` | Season record (vtable +0x1C) |
| `0x00122AE8` | `replace` | Season tracker init |
| `0x001232C8` | `replace` | Season read standings |
| `0x001233C8` | `replace` | Season Eve finish |
| `0x00123560` | `replace` | record one event |
| `0x00123798` | `replace` | EvePointsForPlace: 20 - place, 0 past 20th |
| `0x00123B98` | `wrap` | EveLoadContest (src/decomp_session_eve.cpp; EOD_DIFF; contains 00123EE0 7-unique-chassis cap) |
| `0x001244A8` | `wrap` | EveLoadContests as readable C++ (src/decomp_battle_roster.cpp; EOD_DIFF); optional single player battle mode injection into action eves |
| `0x001252C0` | `wrap` | Battle (4 AI)/(8 AI) contest display names; native names otherwise |
| `0x00127050` | `wrap` | the speed dial: Settings > Game, MPH or KPH (src/hle_movie.cpp) |
| `0x0012A620` | `wrap` | src/mod_cars.cpp: hands the disc's own tables back before they are freed |
| `0x0012A680` | `wrap` | src/mod_cars.cpp: fills the vehicle and driver tables, then the cars added by mods |
| `0x0012A700` | `wrap` | src/mod_cars.cpp: menu and Career rosters draw from the disc's cars unless the player drives an added one |
| `0x0012AEF0` | `wrap` | Battle (N AI): note the contest whose description is resolved next |
| `0x0012BEB8` | `wrap` | Career Eve vehicle eligibility: allows all drivable non-trailer cars in non-car-locked Eves |
| `0x0012C158` | `wrap` | RosterBuildEventParticipants as readable C++ (src/decomp_battle_roster.cpp; EOD_DIFF); optional Battle bots: native roster builder fills to four cars |
| `0x0012C898` | `wrap` | src/mod_cars.cpp: CarStatsLookup of an added car |
| `0x0012DB78` | `wrap` | MemFree(ptr) |
| `0x0012DDB8` | `wrap` | MemAlloc(pool, size, name) |
| `0x0012F3C8` | `wrap` | bounded opt-in RNG0 callsite diagnosis |
| `0x0012F470` | `wrap` | bounded opt-in RNG0 callsite diagnosis |
| `0x0012F4F0` | `wrap` | bounded opt-in RNG0 callsite diagnosis |
| `0x0012F690` | `wrap` | PoolInit: forgets grown blocks of a reused pool address |
| `0x0012F718` | `wrap` | PoolDestroy: frees the grown blocks |
| `0x0012FB58` | `wrap` | PoolReset: re-threads the grown blocks |
| `0x0012FBE0` | `wrap` | PoolAlloc: grows by another native-sized block when empty |
| `0x0013D448` | `wrap` | which pad drives player N: one player on this PC is always on pad 1 (src/session_start.cpp) |
| `0x0013F3F0` | `wrap` | RaceMasterCtor / FootballMaster / DemoDerbyMaster ctor (src/decomp_race_trailer_chain.cpp; EOD_DIFF) |
| `0x0013F780` | `wrap` | KillDerbyMaster::KillDerbyMaster (src/decomp_asymmetric_events.cpp; EOD_DIFF) |
| `0x0013FB08` | `wrap` | FootballMasterInitBounds (src/decomp_race_trailer_chain.cpp; EOD_DIFF) |
| `0x001402D0` | `wrap` | FootballMasterResetCounters (src/decomp_race_trailer_chain.cpp; EOD_DIFF) |
| `0x00140358` | `wrap` | FootballMasterUpdate (src/decomp_race_trailer_chain.cpp; EOD_DIFF) |
| `0x00140608` | `wrap` | FootballMasterDtor (src/decomp_race_trailer_chain.cpp; EOD_DIFF) |
| `0x00140718` | `wrap` | FootballMasterInitSlots (src/decomp_race_trailer_chain.cpp; EOD_DIFF) |
| `0x00140860` | `wrap` | FootballMasterStep (src/decomp_race_trailer_chain.cpp; EOD_DIFF) |
| `0x00140D38` | `wrap` | FootballMasterWaveReset (src/decomp_race_trailer_chain.cpp; EOD_DIFF) |
| `0x00140E18` | `wrap` | FootballMasterOnContact (src/decomp_race_trailer_chain.cpp; EOD_DIFF) |
| `0x00141310` | `wrap` | DemoDerbyMasterInitSlots (src/decomp_race_trailer_chain.cpp; EOD_DIFF) |
| `0x00141430` | `wrap` | DemoDerbyMasterReset (src/decomp_race_trailer_chain.cpp; EOD_DIFF) |
| `0x001415E8` | `wrap` | DemoDerbyMasterDtor (src/decomp_race_trailer_chain.cpp; EOD_DIFF) |
| `0x001418C0` | `wrap` | DemoDerbyMasterReset2 (src/decomp_race_trailer_chain.cpp; EOD_DIFF) |
| `0x00141930` | `wrap` | DemoDerbyMasterUpdate (src/decomp_race_trailer_chain.cpp; EOD_DIFF) |
| `0x00141AA8` | `wrap` | DemoDerbyMasterOnHit (src/decomp_race_trailer_chain.cpp; EOD_DIFF) |
| `0x00141B08` | `wrap` | RaceMasterBaseDtor (src/decomp_race_trailer_chain.cpp; EOD_DIFF) |
| `0x00147920` | `wrap` | GauntletMaster::GauntletMaster (src/decomp_asymmetric_events.cpp; EOD_DIFF) |
| `0x00147AF0` | `wrap` | GauntletAI::isTargetSlot, multi-target hearses (src/decomp_asymmetric_events.cpp; EOD_DIFF) |
| `0x00149A10` | `wrap` | GauntletMaster::HasFlashingLight, multi-target hearses (src/decomp_asymmetric_events.cpp; EOD_DIFF) |
| `0x00149BF8` | `wrap` | GauntletMaster::dmgScale, multi-target hearses (src/decomp_asymmetric_events.cpp; EOD_DIFF) |
| `0x00149C20` | `wrap` | GauntletMaster::spawnPose, multi-target hearses (src/decomp_asymmetric_events.cpp; EOD_DIFF) |
| `0x00149F08` | `wrap` | GauntletMaster::canFinish, multi-target hearses (src/decomp_asymmetric_events.cpp; EOD_DIFF) |
| `0x00149F90` | `wrap` | GauntletMaster::update, multi-target hearses (src/decomp_asymmetric_events.cpp; EOD_DIFF) |
| `0x0014A0E8` | `wrap` | GauntletMaster::checkState, multi-target hearses (src/decomp_asymmetric_events.cpp; EOD_DIFF) |
| `0x0014B1F0` | `wrap` | SoccerMaster::SoccerMaster (src/decomp_asymmetric_events.cpp; EOD_DIFF) |
| `0x001515B8` | `wrap` | Battle external table for tracks without c_battle (Welch); native otherwise |
| `0x001597E8` | `wrap` | WrangleMaster::WrangleMaster (src/decomp_asymmetric_events.cpp; EOD_DIFF) |
| `0x00159B60` | `wrap` | WrangleComputeSlotRole, multi-target quarries (src/decomp_asymmetric_events.cpp; EOD_DIFF) |
| `0x0015A4E8` | `wrap` | WrangleMaster::spawnPose, ranks inside the bound past 20 per group (src/decomp_asymmetric_events.cpp) |
| `0x00164218` | `wrap` | src/mod_cars.cpp: class of an added car |
| `0x001645B0` | `wrap` | CaptureMaster::CaptureMaster (src/decomp_asymmetric_events.cpp; EOD_DIFF) |
| `0x00164E60` | `wrap` | CaptureMaster::update, host time limit / flags to win (src/decomp_asymmetric_events.cpp; EOD_DIFF) |
| `0x00165D20` | `wrap` | DetentionMaster::DetentionMaster (src/decomp_asymmetric_events.cpp; EOD_DIFF) |
| `0x00165E10` | `wrap` | DetentionMasterSetupRole as readable C++ (src/decomp_online_sim.cpp; EOD_DIFF); sets DetentionMaster's online bus role before participant setup |
| `0x00165E88` | `wrap` | DetentionMaster::spawnOrRole, multi-target buses (src/decomp_asymmetric_events.cpp; EOD_DIFF) |
| `0x00165F08` | `wrap` | DetentionMaster::isHunter, multi-target buses (src/decomp_asymmetric_events.cpp; EOD_DIFF) |
| `0x00166468` | `wrap` | DetentionMaster::dmgScale, multi-target buses (src/decomp_asymmetric_events.cpp; EOD_DIFF) |
| `0x00166480` | `wrap` | DetentionMaster::spawnPose, multi-target buses (src/decomp_asymmetric_events.cpp; EOD_DIFF) |
| `0x00166708` | `wrap` | DetentionMaster::update, multi-target buses (src/decomp_asymmetric_events.cpp; EOD_DIFF) |
| `0x00166B50` | `wrap` | BattleDrawKillMessages as readable C++ (src/decomp_battle_roster.cpp; EOD_DIFF); Battle kill-message draw: marks the window where 0x119428 resolves a car name |
| `0x00166F48` | `wrap` | BattleMaster::participantKilled (src/decomp_asymmetric_events.cpp; EOD_DIFF) |
| `0x001671E8` | `wrap` | decomp_battle_ai.cpp (diff_run) + Battle SELECT respawn: host validates native 2s delay and chooses spawn |
| `0x001673B8` | `wrap` | decomp_battle_ai.cpp (diff_run) + Battle respawn pose lookup in mounted creator map |
| `0x001675C0` | `wrap` | BattleMaster::respawn (src/decomp_asymmetric_events.cpp; EOD_DIFF) |
| `0x00167A88` | `wrap` | decomp_battle_ai.cpp (diff_run) + Battle spawn table construction from mounted creator map |
| `0x00167C70` | `wrap` | decomp_battle_ai.cpp (diff_run) + Battle initial placement from a mounted creator map |
| `0x00167D58` | `wrap` | decomp_battle_ai.cpp (diff_run) + Battle update (developer EOD_BATTLE_END_AFTER forces a winner) |
| `0x0016FE48` | `wrap` | Home Driver per-frame update (Career free roam): EOD_DIRECT_START mode=career teleports to its place |
| `0x0016FF70` | `wrap` | HomeSpawnLocation: the appended dealer lot cars start on parking spots behind the bays |
| `0x001741C0` | `wrap` | Career free-roam / challenge active check: KillableChallengers lets AI challengers reach 100% damage and wreck |
| `0x00174710` | `wrap` | TrailerMasterCtor (src/decomp_race_trailer_chain.cpp; EOD_DIFF) |
| `0x001747D8` | `wrap` | TrailerMasterReset (src/decomp_race_trailer_chain.cpp; EOD_DIFF) |
| `0x00174860` | `wrap` | TrailerMasterBuildResults (src/decomp_race_trailer_chain.cpp; EOD_DIFF) |
| `0x00174A98` | `wrap` | TrailerMasterIsPlayerActiveOrRanked (src/decomp_race_trailer_chain.cpp; EOD_DIFF) |
| `0x00174B20` | `wrap` | TrailerMasterIsPlayerVariant (src/decomp_race_trailer_chain.cpp; EOD_DIFF) |
| `0x00174BC0` | `wrap` | TrailerMasterOnCollision (src/decomp_race_trailer_chain.cpp; EOD_DIFF) |
| `0x00174C40` | `wrap` | TrailerMasterUpdateHudToast (src/decomp_race_trailer_chain.cpp; EOD_DIFF) |
| `0x00174D28` | `wrap` | TrailerMasterDrawEggHud (src/decomp_race_trailer_chain.cpp; EOD_DIFF) |
| `0x00174DB8` | `wrap` | TrailerMasterUpdate (src/decomp_race_trailer_chain.cpp; EOD_DIFF) |
| `0x00174FC0` | `wrap` | TrailerMasterDtor (src/decomp_race_trailer_chain.cpp; EOD_DIFF) |
| `0x00174FD8` | `wrap` | TrailerMasterSortStandings (src/decomp_race_trailer_chain.cpp; EOD_DIFF) |
| `0x00175150` | `wrap` | TrailerMasterOnLap (src/decomp_race_trailer_chain.cpp; EOD_DIFF) |
| `0x00175190` | `wrap` | TrailerMasterOnHit (src/decomp_race_trailer_chain.cpp; EOD_DIFF) |
| `0x00176698` | `wrap` | RaceSessionInitPhase as readable C++ (src/decomp_race_lifecycle.cpp; EOD_DIFF); opt-in agreed native race-start phase and RNG epoch |
| `0x001766F8` | `wrap` | RequestPhysicsUnpause (src/decomp_session_eve.cpp; EOD_DIFF) |
| `0x00176710` | `wrap` | RequestPhysicsPause (src/decomp_session_eve.cpp; EOD_DIFF) |
| `0x00176798` | `wrap` | RaceGetModeState as readable C++ (src/decomp_race_lifecycle.cpp; EOD_DIFF); solo editor map preview countdown hook |
| `0x00176918` | `wrap` | RaceSessionSeedRng as readable C++ (src/decomp_race_lifecycle.cpp; EOD_DIFF); opt-in netplay agreed native race RNG seeds |
| `0x00177288` | `wrap` | WorldRegisterParticipantCar (src/mmo_entity_pools.cpp; EOD_DIFF) |
| `0x00177718` | `wrap` | WorldStepTick as readable C++ (src/decomp_online_sim.cpp; EOD_DIFF); default-off netplay world-step diagnostic boundary |
| `0x001779C0` | `wrap` | EntityMatrixOrthonormalizeRoundRobin (src/decomp_mmo_sim.cpp; EOD_DIFF) |
| `0x00177B40` | `wrap` | SimSnapshotHistoryStep (src/decomp_mmo_sim.cpp; EOD_DIFF) |
| `0x00177CA0` | `wrap` | DynamicEntitiesPhysicsStep (src/decomp_mmo_sim.cpp; EOD_DIFF) |
| `0x00178258` | `wrap` | DynamicEntitiesPostStep (src/decomp_mmo_sim.cpp; EOD_DIFF) |
| `0x001792E8` | `wrap` | TrackRacePreStep (src/decomp_mmo_sim.cpp; EOD_DIFF) |
| `0x001793B8` | `wrap` | TrackRaceMidStep (src/decomp_mmo_sim.cpp; EOD_DIFF) |
| `0x00179A08` | `wrap` | CarGetByParticipantIndex (src/mmo_entity_pools.cpp; EOD_DIFF) |
| `0x0017B708` | `wrap` | RigidBodyApplyImpulseAtOffset (src/decomp_mmo_entity_physics.cpp; EOD_DIFF) |
| `0x0017B918` | `wrap` | ContactRecord: contact pool 0x3CE3F0 + 16 per object (src/car_damage.cpp, readable C++; EOD_DIFF) |
| `0x0017DA58` | `wrap` | decomp_chicken_weapon.cpp (diff_run) + blast radius/force scaling & online blast publish |
| `0x0017DDB0` | `wrap` | decomp_chicken_weapon.cpp (diff_run): WeaponRegistryUnregister |
| `0x0017DE30` | `wrap` | decomp_chicken_weapon.cpp (diff_run): WeaponRegistryRegister |
| `0x0017DE78` | `wrap` | decomp_chicken_weapon.cpp (diff_run): WeaponRegistryQuery |
| `0x0017DFA8` | `wrap` | decomp_chicken_weapon.cpp (diff_run): ChickenWeaponAlloc |
| `0x0017E000` | `wrap` | decomp_chicken_weapon.cpp (diff_run) + Straight/Mortar/Rain launch & online publish |
| `0x0017E440` | `wrap` | decomp_chicken_weapon.cpp (diff_run): ChickenWeaponGetHudStatus |
| `0x0017E4D8` | `wrap` | decomp_chicken_weapon.cpp (diff_run) + reload cooldown init & ChickenReload override |
| `0x0017E520` | `wrap` | decomp_chicken_weapon.cpp (diff_run): ChickenWeaponCaptureReplayState |
| `0x0017E5C8` | `wrap` | decomp_chicken_weapon.cpp (diff_run): ChickenWeaponUpdate |
| `0x0017E718` | `wrap` | decomp_chicken_weapon.cpp (diff_run) + online replica host-confirmed impact replay |
| `0x0017E8C0` | `wrap` | decomp_chicken_weapon.cpp (diff_run): ChickenWeaponRetire |
| `0x00186DC8` | `wrap` | CarBuildTransmission as readable C++ (src/decomp_hud_audio_cam.cpp; EOD_DIFF); dynamic NASCAR track-class .gar transmission hook (src/hle_nascar_audio.cpp) |
| `0x00189648` | `wrap` | online car-to-car handoff, then CarApplySolvedContact as readable C++ (src/decomp_vehicle_control.cpp; EOD_DIFF): solved impulse & damage dispatch |
| `0x00189D08` | `wrap` | CarSyncFromRigidBody (src/decomp_vehicle_interactions.cpp; EOD_DIFF) |
| `0x00189E80` | `wrap` | ProcessDeferredEventSlot (src/decomp_mmo_broadphase_scol.cpp; EOD_DIFF) |
| `0x0018AA68` | `wrap` | KillableChallengers brake clamp, then CarSetBrake as readable C++ (src/decomp_vehicle_control.cpp; EOD_DIFF) |
| `0x0018AA70` | `wrap` | KillableChallengers throttle clamp, then CarSetThrottle as readable C++ (src/decomp_vehicle_control.cpp; EOD_DIFF) |
| `0x0018AAD0` | `wrap` | EOD_CAREER_TRACE probe, then CarCanTakeDamage as readable C++ (src/decomp_vehicle_control.cpp; EOD_DIFF) |
| `0x0018AD20` | `wrap` | optional invincibility, then CarSetDamage as readable C++ (src/decomp_vehicle_control.cpp; EOD_DIFF): scalar vehicle damage setter |
| `0x0018AFE0` | `wrap` | CarSetupDamageAndPanels as readable C++ (src/car_damage.cpp; EOD_DIFF), then the CarDurability damage_scale |
| `0x0018C148` | `wrap` | CarCommitVisualDentsAndPanels (src/decomp_vehicle_interactions.cpp; EOD_DIFF) |
| `0x0018C6B8` | `wrap` | CarDentBone (src/decomp_vehicle_interactions.cpp; EOD_DIFF) |
| `0x0018CA98` | `wrap` | optional invincibility, then CarApplyCollisionDamage as readable C++ (src/car_damage.cpp; EOD_DIFF): dents, panels, wreck state |
| `0x0018D878` | `wrap` | CarApplyDamageSnapshot (src/decomp_vehicle_interactions.cpp; EOD_DIFF) |
| `0x0018DA38` | `wrap` | CarCaptureDamageSnapshot (src/decomp_vehicle_interactions.cpp; EOD_DIFF) |
| `0x0018F2A8` | `wrap` | per-slot mutator/turbo/weapon hooks, then HumanDriverUpdate as readable C++ (src/decomp_vehicle_control.cpp; EOD_DIFF) |
| `0x00190A38` | `wrap` | CarSetActiveDriver as readable C++ (src/decomp_online_sim.cpp; EOD_DIFF); driver wrapper active-driver switch with EOD_NETPLAY_DEBUG logging |
| `0x00190B00` | `wrap` | CarCollisionHeavyHitTrigger (src/decomp_session_eve.cpp; EOD_DIFF) |
| `0x00191548` | `wrap` | HumanReplayRecordTick as readable C++ (src/decomp_online_sim.cpp; EOD_DIFF); native six-byte per-tick human replay record diagnostics |
| `0x0019A030` | `wrap` | SphereVsSphereCollide (src/decomp_mmo_entity_physics.cpp; EOD_DIFF) |
| `0x0019C110` | `wrap` | SphereColliderPreStep (src/decomp_mmo_entity_physics.cpp; EOD_DIFF) |
| `0x0019C288` | `wrap` | SphereColliderCollideWith (src/decomp_mmo_entity_physics.cpp; EOD_DIFF) |
| `0x001A12D8` | `wrap` | WheelSphereColliderPreStep (src/decomp_mmo_entity_physics.cpp; EOD_DIFF) |
| `0x001A2D20` | `wrap` | decomp_battle_ai.cpp (diff_run) + optional Battle bots: input after native AICar update |
| `0x001AD7F8` | `wrap` | SpringDamperTetherStep (src/decomp_race_trailer_chain.cpp; EOD_DIFF) |
| `0x001ADDD0` | `wrap` | PostPhysicsContactFlush (src/decomp_mmo_broadphase_scol.cpp; EOD_DIFF) |
| `0x001AE188` | `wrap` | TetherConstraintInitTwoBody (src/decomp_race_trailer_chain.cpp; EOD_DIFF) |
| `0x001AE2C8` | `wrap` | TetherConstraintInitSingle (src/decomp_race_trailer_chain.cpp; EOD_DIFF) |
| `0x001B2868` | `wrap` | wheel Init: keeps the WHLP create record for ExpandDebris wheels (src/debris_pool.cpp), body still recompiled |
| `0x001B3068` | `wrap` | DetachedWheelSpawn: wheel debris ring 0x484E68 (src/debris_pool.cpp, readable C++; EOD_DIFF; live use tracked) |
| `0x001B3180` | `wrap` | wheel debris count reset (src/debris_pool.cpp; EOD_DIFF) |
| `0x001B3190` | `wrap` | wheel debris count and ring reset (src/debris_pool.cpp; EOD_DIFF) |
| `0x001B5840` | `wrap` | TimedDamageFeatUpdate as readable C++ (src/decomp_physics_collision.cpp; EOD_DIFF); optional invincibility/mutator Deadly Ambition hook |
| `0x001B7560` | `wrap` | race running order: online it is the host's (src/game_patches.cpp) |
| `0x001B8370` | `wrap` | CarUpdateOutOfBoundsRecovery as readable C++ (src/decomp_physics_collision.cpp; EOD_DIFF); optional manual-only human countdown recovery |
| `0x001BB680` | `wrap` | "may this car pass that one" inside it |
| `0x001BEF40` | `wrap` | ReplayApplyEntities (src/decomp_mmo_broadphase_scol.cpp; EOD_DIFF) |
| `0x001BF3F8` | `wrap` | SnapshotCaptureEntities (src/decomp_mmo_broadphase_scol.cpp; EOD_DIFF) |
| `0x001BFA30` | `wrap` | IsReplayOrOverrideActive (src/decomp_mmo_broadphase_scol.cpp; EOD_DIFF) |
| `0x001C31A0` | `wrap` | CameraDirectorUpdate as readable C++ (src/decomp_hud_audio_cam.cpp; EOD_DIFF); 360 orbit & turntable showroom/garage hook (src/hle_showroom.cpp) |
| `0x001C6A50` | `wrap` | CrashOrbitCameraUpdate (src/decomp_session_eve.cpp; EOD_DIFF) |
| `0x001D2DC8` | `wrap` | CameraDirectorPlayTrack: tracks active clip track |
| `0x001D3FB8` | `wrap` | StartCrashOrbitPause as readable C++ (src/decomp_race_lifecycle.cpp; EOD_DIFF); bypassed during online events |
| `0x001D4078` | `wrap` | CamSuppressCrashOrbitSet (src/decomp_session_eve.cpp; EOD_DIFF) |
| `0x001D5420` | `wrap` | CamMotionBlurRequest (src/decomp_session_eve.cpp; EOD_DIFF) |
| `0x001D5438` | `wrap` | CamMotionBlurStep (src/decomp_session_eve.cpp; EOD_DIFF) |
| `0x001D5590` | `wrap` | PhobListInit (src/mmo_entity_pools.cpp; EOD_DIFF) |
| `0x001D5768` | `wrap` | PhobListShutdown (src/mmo_entity_pools.cpp; EOD_DIFF) |
| `0x001D57A8` | `wrap` | BroadphaseQueryCells (src/decomp_mmo_broadphase_scol.cpp; EOD_DIFF) |
| `0x001D5A28` | `wrap` | PhobListRemove (src/mmo_entity_pools.cpp; EOD_DIFF) |
| `0x001D5AF0` | `wrap` | PhobListInsert (src/mmo_entity_pools.cpp; EOD_DIFF) |
| `0x001D5B60` | `wrap` | PhobListGetCell (src/mmo_entity_pools.cpp; EOD_DIFF) |
| `0x001D92A8` | `wrap` | StartPose: start-grid expansion past the native start list in every mode (src/grid_spawn.cpp) |
| `0x001D97B0` | `wrap` | an arena event gets its referee: online every player counts as one (src/game_patches.cpp) |
| `0x001DA018` | `wrap` | EventMaster::HasFlashingLight dispatch, multi-target siren/lights (src/decomp_asymmetric_events.cpp; EOD_DIFF) |
| `0x001DA468` | `wrap` | ContestNotifyCarImpaired (src/decomp_vehicle_interactions.cpp; EOD_DIFF) |
| `0x001DAE68` | `wrap` | TrailerCarSetupTether (src/decomp_race_trailer_chain.cpp; EOD_DIFF) |
| `0x001DB2B0` | `wrap` | TrailerCarGetPartnerSlot (src/decomp_race_trailer_chain.cpp; EOD_DIFF) |
| `0x001DB2D8` | `wrap` | TrailerCarToGlobalParticipantSlot (src/decomp_race_trailer_chain.cpp; EOD_DIFF) |
| `0x001DB300` | `wrap` | TrailerCarIsHitchBroken (src/decomp_race_trailer_chain.cpp; EOD_DIFF) |
| `0x001DB360` | `wrap` | TrailerCarBreakHitch (src/decomp_race_trailer_chain.cpp; EOD_DIFF) |
| `0x001DB438` | `wrap` | TrailerCarStep (src/decomp_race_trailer_chain.cpp; EOD_DIFF) |
| `0x001DB9B0` | `wrap` | TrailerCarReglueReset (src/decomp_race_trailer_chain.cpp; EOD_DIFF) |
| `0x001DB9E0` | `wrap` | TrailerCarInitHitchOrChainAnchors (src/decomp_race_trailer_chain.cpp; EOD_DIFF) |
| `0x001DBCD8` | `wrap` | TrailerCarReglueToPartner (src/decomp_race_trailer_chain.cpp; EOD_DIFF) |
| `0x001DD760` | `wrap` | src/hle_nascar_audio.cpp: added cars grip less on the surface they were not built for |
| `0x001DE7B0` | `wrap` | ChassisSweptBoxCollide / VehiclePhysicsStep as readable C++ (src/decomp_physics_collision.cpp; EOD_DIFF); resolves swept chassis boxes against mounted portable map triangles |
| `0x001E0DC8` | `wrap` | DetachedPanelSpawn: live panel debris counted, ExpandDebris window (src/debris_pool.cpp), body still recompiled |
| `0x001E1E88` | `wrap` | 'Panl' ctor: panel debris pool 0x494D60 (src/debris_pool.cpp, readable C++; EOD_DIFF) |
| `0x001E29C0` | `wrap` | panel debris dtor (src/debris_pool.cpp, readable C++; EOD_DIFF) |
| `0x00202DA8` | `wrap` | ContestAwardDamageCredit (src/decomp_vehicle_interactions.cpp; EOD_DIFF) |
| `0x00205230` | `wrap` | a feat is done: the Career win is kept in the honest record (src/special_events.cpp) |
| `0x00205388` | `wrap` | the eight feat tests: checked at every race end against the honest record (src/special_events.cpp) |
| `0x0020D220` | `wrap` | MRAnim create (developer EOD_HEAP_CHECK logs its bone count against the fixed 0x740 block) |
| `0x0020F2D8` | `wrap` | ViewportRenderFinish: lift single-viewport flare check for split-screen parity (src/native_shadows_flares.cpp) |
| `0x0020F4A0` | `wrap` | frame renderer ordered visual-car traversal |
| `0x0020FD48` | `wrap` | SceneCreateCarAndWeapons as readable C++ (src/decomp_battle_roster.cpp; EOD_DIFF); optional Battle bots: create weapons through native scene factory |
| `0x00212500` | `wrap` | WheelGroundQuery as readable C++ (src/decomp_physics_collision.cpp; EOD_DIFF); merges portable map triangle samples into native wheel ground query |
| `0x00212808` | `wrap` | DrawDistanceApplyOption as readable C++ (src/native_lod.cpp; EOD_DIFF) |
| `0x00212B58` | `wrap` | optional Maximum: matched 1P projection/fog range in 2P |
| `0x002134A0` | `replace` | CarMgrInit: CarMgr::info sized for the grid (src/car_slots.cpp, battle_layout.h kCarMgr*) |
| `0x00214678` | `wrap` | GRAF load: optional DrawDistance scales each mlist LOD group final cutoff |
| `0x002149E8` | `wrap` | TrackRenderTeardown / legacy DetachTrailer symbol (src/decomp_race_trailer_chain.cpp; EOD_DIFF) |
| `0x00214B68` | `wrap` | WorldFrameRender: mlist calc and world passes 0..4 around the queued frame |
| `0x00217220` | `wrap` | GetGlobalDynamicCollisionMask (src/decomp_mmo_broadphase_scol.cpp; EOD_DIFF) |
| `0x00217240` | `wrap` | QueryDynamicOverlayGround (src/decomp_mmo_broadphase_scol.cpp; EOD_DIFF) |
| `0x002189C8` | `wrap` | scope body render queue submission to vehicle owner appearance |
| `0x00218C38` | `wrap` | scope attached part submission to vehicle owner appearance |
| `0x00218E68` | `wrap` | visual-car batch traversal and LOD diagnostics |
| `0x0021ABF8` | `wrap` | bounded loaded car table trace; opt-in threshold multiplier |
| `0x0021C370` | `wrap` | ordered visual-car transform update |
| `0x0021C6E0` | `wrap` | VisualCarSelectLodIndex as readable C++ (src/native_lod.cpp; EOD_DIFF), Detail=maximum policy, trace |
| `0x00220740` | `wrap` | detached and showroom wheels: painted rims take the owning car's paint (src/hle_paintkit.cpp) |
| `0x00220788` | `wrap` | attached wheels: painted rims take the owning car's paint; bounded opt-in Cup slow/fast selection trace |
| `0x00221B18` | `wrap` | src/decomp_graphics_env.cpp; EOD_DIFF |
| `0x00221CC8` | `wrap` | src/decomp_graphics_env.cpp; EOD_DIFF |
| `0x00221D08` | `wrap` | src/decomp_graphics_env.cpp; EOD_DIFF |
| `0x00221D48` | `wrap` | src/decomp_graphics_env.cpp; EOD_DIFF |
| `0x00221D88` | `wrap` | src/decomp_graphics_env.cpp; EOD_DIFF |
| `0x00221DC8` | `wrap` | src/decomp_graphics_env.cpp; EOD_DIFF |
| `0x00221E00` | `wrap` | src/decomp_graphics_env.cpp; EOD_DIFF |
| `0x002224C0` | `wrap` | src/decomp_graphics_env.cpp; EOD_DIFF |
| `0x00223488` | `wrap` | src/decomp_graphics_env.cpp; EOD_DIFF |
| `0x002234E0` | `wrap` | src/decomp_graphics_env.cpp; EOD_DIFF |
| `0x00223520` | `wrap` | src/decomp_graphics_env.cpp; EOD_DIFF |
| `0x00223548` | `wrap` | src/decomp_graphics_env.cpp; EOD_DIFF |
| `0x002235D8` | `wrap` | src/decomp_graphics_env.cpp; EOD_DIFF |
| `0x002235F8` | `wrap` | src/decomp_graphics_env.cpp; EOD_DIFF |
| `0x00223638` | `wrap` | src/decomp_graphics_env.cpp; EOD_DIFF |
| `0x00223678` | `wrap` | src/decomp_graphics_env.cpp; EOD_DIFF |
| `0x002236A8` | `wrap` | src/decomp_graphics_env.cpp; EOD_DIFF |
| `0x002236B0` | `wrap` | src/decomp_graphics_env.cpp; EOD_DIFF |
| `0x002237D8` | `wrap` | src/decomp_graphics_env.cpp; EOD_DIFF |
| `0x00223800` | `wrap` | SkyDestroy (vtable 0x408318 slot 2) |
| `0x00223858` | `wrap` | SkyDraw: dome parts through the draw queue |
| `0x00223A50` | `wrap` | src/decomp_graphics_env.cpp; EOD_DIFF |
| `0x00227830` | `wrap` | ScolGetSectorDynamicMask (src/decomp_mmo_broadphase_scol.cpp; EOD_DIFF) |
| `0x00227950` | `wrap` | ScolQueryStaticGround (src/decomp_mmo_broadphase_scol.cpp; EOD_DIFF) |
| `0x0023C400` | `wrap` | CarAudioLoadVal as readable C++ (src/decomp_hud_audio_cam.cpp; EOD_DIFF); native NASCAR ESFX engine audio loader hook (src/hle_nascar_audio.cpp) |
| `0x0023C8D0` | `wrap` | CarAudioMixFrame as readable C++ (src/decomp_hud_audio_cam.cpp; EOD_DIFF); native NASCAR ESFX per-frame engine mixer hook (src/hle_nascar_audio.cpp) |
| `0x00257630` | `wrap` | IncidentMonitorTick (src/decomp_session_eve.cpp; EOD_DIFF) |
| `0x00266AD8` | `wrap` | IncidentEvaluateAndTriggerCrashCam (src/decomp_session_eve.cpp; EOD_DIFF) |
| `0x00267310` | `wrap` | IncidentIsHumanCar (src/decomp_session_eve.cpp; EOD_DIFF) |
| `0x00270C10` | `wrap` | MenuRun as readable C++ (src/decomp_hud_audio_cam.cpp; EOD_DIFF); Arcade 'single / multi' auto-answer, FastBoot & mod badge hooks (src/session_start.cpp) |
| `0x002A1298` | `wrap` | main menu: start the requested Action session when first reached |
| `0x002A2C98` | `wrap` | GameDoSingle (src/decomp_session_eve.cpp; EOD_DIFF) |
| `0x002A3220` | `wrap` | GameDoHeadToHead (src/decomp_session_eve.cpp; EOD_DIFF; RT-13 2P split-screen online) |
| `0x002A75E0` | `wrap` | GameDoSingle car screen: answered once for a direct start |
| `0x002A7B10` | `wrap` | src/mod_cars.cpp: the native car screens list the disc's cars only |
| `0x002A8EF0` | `wrap` | CarChooseWidget label setter: decorate Arcade paint display text for overridden vehicles |
| `0x002B99C8` | `wrap` |  |
| `0x002BEC08` | `wrap` | title screen: passed immediately when EOD_DIRECT_START is set |
| `0x002C1A20` | `wrap` | LoadingScreenEventProgress: rate-limits 3-vblank per-chunk wait for NVMe speed |
| `0x002C2188` | `wrap` | LoadingScreenMenuProgress: rate-limits 3-vblank per-chunk wait for NVMe speed |
| `0x002C7340` | `wrap` | GameDoSingle track screen: answered once for a direct start |
| `0x002D4698` | `replace` | PaintShopSaveLegacyPant: no-op, skips legacy 256x256 PS2 Pant memory card bake (src/hle_paintkit.cpp) |
| `0x002D5180` | `replace` | PaintShopMenuLoop: replaces legacy pkit_*.lyt MenuRun loop with native C++20 Paint Studio rendering f_002AE250(model_control) (src/hle_paintkit.cpp) |
| `0x002D5760` | `wrap` | PaintShopRun: wraps retail indoor 3D Paint Garage loader/teardown (paintkit.res/paint.mod + car) and restores saved liveries on Homebase reload (src/hle_paintkit.cpp) |
| `0x002D58E8` | `wrap` | Career free-roam run (developer EOD_CAREER_EVE skips it once) |
| `0x002DED18` | `wrap` | CareerValidatePartPurchase as readable C++ (src/decomp_career_garage.cpp; EOD_DIFF); multi-stage upgrades and category swapping |
| `0x002DFDF8` | `wrap` | CareerPartCompatMask as readable C++ (src/decomp_career_garage.cpp; EOD_DIFF); universal cross-class part fitting |
| `0x002E0F10` | `wrap` | get Career rank: CareerRank shows 1st on the Career screens that only display it |
| `0x002E1380` | `wrap` | CareerGarageGetTuning as readable C++ (src/decomp_career_garage.cpp; EOD_DIFF); tuning parameters for extended garage slots |
| `0x002E1BB0` | `wrap` | CareerGarageGetCount as readable C++ (src/decomp_career_garage.cpp; EOD_DIFF); extended garage slots (up to 16 cars) |
| `0x002E1BC0` | `wrap` | CareerGarageAddCar as readable C++ (src/decomp_career_garage.cpp; EOD_DIFF); routes vehicles 4..15 into extended garage |
| `0x002E1D18` | `replace` | CareerGarageGetSlotVehicleId: returns valid vehicle_id for extended garage slots 4..15 (src/career_upgrades.cpp) |
| `0x002E2C20` | `replace` | DAVMapLoadCustom (Malt Shop / Troy's Place): relocate retail 0xF8 custom roster into grown 0x888 DAVMap (src/hle_career.cpp) |
| `0x002E35F0` | `wrap` | AutoShopSetAvailable as readable C++ (src/decomp_career_garage.cpp; EOD_DIFF); AllCars pages through every car |
| `0x002E3BC8` | `wrap` | CareerCalcDepreciation as readable C++ (src/decomp_career_garage.cpp; EOD_DIFF); FreeSwap = none (full refund) |
| `0x002E3E70` | `wrap` | CareerGetUsedValue as readable C++ (src/decomp_career_garage.cpp; EOD_DIFF); FreeSwap = the full price |
| `0x002E5200` | `wrap` | CareerCheckEveRankGate as readable C++ (src/decomp_career_garage.cpp; EOD_DIFF); OpenCareer = every Eve open |
| `0x002E5758` | `wrap` | challenges.val / home_challenges.val loader: OpenCareer clears rep_required (Troy's Place) |
| `0x002E6C78` | `wrap` | CareerUpdateRankAfterEve as readable C++ (src/decomp_career_garage.cpp; EOD_DIFF); CareerRank never reaches 0 |
| `0x002E8D20` | `wrap` | EngineSmokeUpdate (src/decomp_vehicle_interactions.cpp; EOD_DIFF) |
| `0x002F10D0` | `replace` | ParticleStep: native simulation step, fmod angle wrap (a huge/non-finite angle hung the retail loop) |
| `0x00304D50` | `wrap` | FlareRender: sun glare & point-light flares (src/native_shadows_flares.cpp) |
| `0x003052F0` | `wrap` | src/decomp_graphics_env.cpp; EOD_DIFF |
| `0x00305350` | `wrap` | src/decomp_graphics_env.cpp; EOD_DIFF |
| `0x00305360` | `wrap` | src/decomp_graphics_env.cpp; EOD_DIFF |
| `0x003053C0` | `wrap` | src/decomp_graphics_env.cpp; EOD_DIFF |
| `0x0030AA00` | `wrap` | src/decomp_graphics_env.cpp; EOD_DIFF |
| `0x0030AA10` | `wrap` | src/decomp_graphics_env.cpp; EOD_DIFF |
| `0x00325728` | `wrap` | WaterDraw(surface): tiles through the immediate geometry API |
| `0x00325E40` | `wrap` | WaterSimulate: car splashes |
| `0x00326168` | `wrap` | WaterDrawIfPresent |
| `0x00326188` | `wrap` | WaterCreate(pos, axis a, axis b): only with one view; SplitScreenParity creates it in split screen too (P8) |
| `0x00331DF0` | `wrap` | panic(fmt, ...) - game fatal error |
| `0x00331E48` | `replace` | debug printf (formats and discards in the release build) - logged with --log game |
| `0x00335518` | `wrap` | connected controller count: the seats joined in the Unified UI |
| `0x00337718` | `wrap` | TimerGetMs: skips artificial 2-4s post-load and memory card banner hold loops |
| `0x00338588` | `replace` | MemCardSystemCheckSpace: clears no-space flag [0x4B26F4]=0, returns immediately (src/hle_career.cpp) |
| `0x003386B8` | `replace` | MemCardAutoLoad: loads &lt;user_data_root>/saves/profile.json with legacy migration (src/hle_career.cpp) |
| `0x00338850` | `replace` | MemCardLoad: loads &lt;user_data_root>/saves/profile.json into EE sections (src/hle_career.cpp) |
| `0x00338F88` | `replace` | MemCardSave: saves EE sections to &lt;user_data_root>/saves/profile.json (src/hle_career.cpp) |
| `0x00339A30` | `replace` | MemCardCheckState: 3 if valid profile.json or migratable legacy save, 2 otherwise (src/hle_career.cpp) |
| `0x00339F58` | `replace` | MemCardModal funnel: suppresses all 11 legacy PS2 Memory Card modals (src/hle_career.cpp) |
| `0x0033A110` | `replace` | icon.sys existence/size check: returns 1 unconditionally (src/hle_career.cpp) |
| `0x0033D4F8` | `wrap` | StrmFindFile(path) -> TOC index: logs files missing from the disc |
| `0x0033EC78` | `wrap` | wait for native race frame publication before editor readiness |
| `0x0033ECB8` | `wrap` | FogConfigureRange (thunk) as readable C++, feeds native fog (src/native_fog.cpp) |
| `0x0034AF98` | `wrap` | Flush(layer, set) |
| `0x0034B140` | `wrap` | append a model's batches to the queue |
| `0x0034BDA8` | `wrap` | ModelSubmitVu1Packets: queue draw records |
| `0x0034BF90` | `wrap` | queue draw records without material |
| `0x0034C208` | `wrap` | projected shadow submit (src/native_shadows_flares.cpp + render_trace.cpp) |
| `0x0034C4B0` | `wrap` | projected shadow submit (layer mask, src/native_shadows_flares.cpp + render_trace.cpp) |
| `0x0034C798` | `wrap` | ShadowEnd: close & composite shadow RT (src/native_shadows_flares.cpp) |
| `0x0034C7D0` | `wrap` | ShadowBegin: copy dir, open shadow RT, snapshot main viewport (src/native_shadows_flares.cpp) |
| `0x0034C828` | `wrap` | clear draw buckets and discard native overflow |
| `0x0034C860` | `wrap` | flush layer 9, reset queue |
| `0x0034C8C0` | `wrap` | alternate single-layer flush, with a layer-9 reset |
| `0x0034C930` | `wrap` | flush layers 0..8 |
| `0x0034C9C0` | `wrap` | FrameBegin: open queue set 1 |
| `0x0034C9F8` | `wrap` | BonePaletteUpload: skinned pose to VU1 (src/bone_pose.cpp) |
| `0x0034CA18` | `wrap` | DentOffsetUpload: forwards to 0x35DD28 (src/bone_pose.cpp, readable C++; EOD_DIFF) |
| `0x0034CC98` | `wrap` | queue a world-space model (src/render_queue.cpp) |
| `0x0034CEF0` | `wrap` | optional Cup source fast wheel geometry; exact native fallback |
| `0x0034D088` | `wrap` | free the guest pool and the native overflow |
| `0x0034D1F8` | `wrap` | allocate the guest draw pool and start a new native queue lifetime |
| `0x0034D328` | `wrap` | display mode (0 normal, 1 widescreen, 2 letterbox) - AspectRatio=16:9 / 4:3 forces it |
| `0x0034D8A0` | `wrap` | src/decomp_graphics_env.cpp; EOD_DIFF |
| `0x0034E308` | `wrap` | bounded actual CPU sphere visibility trace |
| `0x0034E530` | `wrap` | opt-in bounded projection trace, native calculation unchanged |
| `0x0034E848` | `wrap` | src/decomp_graphics_env.cpp; EOD_DIFF |
| `0x0034E868` | `wrap` | src/decomp_graphics_env.cpp; EOD_DIFF |
| `0x0034E880` | `wrap` | src/decomp_graphics_env.cpp; EOD_DIFF |
| `0x0034E8A8` | `wrap` | src/decomp_graphics_env.cpp; EOD_DIFF |
| `0x0034E8D0` | `wrap` | Paint Studio pillarbox skip: clears a0 when Paint Studio is active (src/hle_paintkit.cpp) |
| `0x0034EE70` | `wrap` | SphereImmSubmit(obj*) |
| `0x0034EEB8` | `wrap` | SphereImmSubmitTransformed(obj*, mat*) |
| `0x0034F570` | `wrap` | src/decomp_graphics_env.cpp; EOD_DIFF |
| `0x0034F5A0` | `wrap` | src/decomp_graphics_env.cpp; EOD_DIFF |
| `0x00353470` | `wrap` | src/decomp_graphics_env.cpp; EOD_DIFF |
| `0x003582B8` | `wrap` | mlist calc: EOD_CULL_TRACE per-test rejection counts (diagnostic) |
| `0x00358BD0` | `wrap` | WorldRenderPass(pass): DMA REFs to the visible world batches |
| `0x0035A810` | `wrap` | VifWriteUnpackMscal (src/bone_pose.cpp, readable C++; EOD_DIFF checks it) |
| `0x0035B3D0` | `wrap` | camera packet (VU1 qwords 1..16) |
| `0x0035BBD0` | `wrap` | display copy packet builder: attach 0x1180 -> 0 composition to its DMA tag |
| `0x0035BE08` | `wrap` | bootstrap icon rotation and ordered native quad |
| `0x0035CAA0` | `wrap` | ImmediateDrawIndexedTris(verts*, numVerts, indices*, numIndices) + cockpit quad (0x219C48) |
| `0x0035CB88` | `wrap` | emit one queued batch to the VU1 DMA chain |
| `0x0035CBB8` | `wrap` | PacketCommit(qwc) (0x366CD0) |
| `0x0035CD28` | `wrap` | matrix packet (VU1 TOPS+0..6) |
| `0x0035D170` | `wrap` | ShadowEmitBatchPass: emit matrix + shadow batch DMA REF (src/native_shadows_flares.cpp) |
| `0x0035D298` | `wrap` | emit one shadow batch |
| `0x0035DBD8` | `wrap` | BonePaletteWrite (src/bone_pose.cpp, readable C++; EOD_DIFF checks it) |
| `0x0035DD28` | `wrap` | DentOffsetWrite: car dent offsets to VU1 0x90 (src/bone_pose.cpp, readable C++; EOD_DIFF) |
| `0x0035DEE0` | `wrap` | WorldPacketBegin(qwc) |
| `0x0035DF10` | `wrap` | ImmediateBegin(numVerts) (VU1 0x0270) |
| `0x0035E200` | `wrap` | src/decomp_graphics_env.cpp; EOD_DIFF |
| `0x0035E388` | `wrap` | src/decomp_graphics_env.cpp; EOD_DIFF |
| `0x0035E3F0` | `wrap` | src/decomp_graphics_env.cpp; EOD_DIFF |
| `0x0035E420` | `wrap` | src/decomp_graphics_env.cpp; EOD_DIFF |
| `0x0035F9A0` | `wrap` | TextureBindBuild: typed texture and mip state (src/native_material_state.cpp) |
| `0x0035FC40` | `wrap` | typed PATH3 texture and palette upload producer (src/native_texture_upload.cpp) |
| `0x00360E18` | `wrap` | GS state init: publishes its fog constants to the native feed (src/native_fog.cpp) |
| `0x00361468` | `wrap` | ImmediatePacketBegin(numVerts) |
| `0x00361708` | `wrap` | ImmediateVertex: readable C++ (src/native_effects_imm.cpp, R4 A2; water/flare/cockpit/immediate) |
| `0x00361BC8` | `wrap` | ImmediateEnd() |
| `0x00361C30` | `wrap` | ImmStaticEmitRef(bufObj*) |
| `0x00361ED8` | `wrap` | ImmStaticDraw(bufObj*) |
| `0x00361F80` | `wrap` | RenderStateCommit material state at return site 0x362588 |
| `0x003639D0` | `wrap` | ParticleAdd(col_rgb, col_alpha, size, x, y, z, angle) |
| `0x00363B68` | `wrap` | ParticleEnd() |
| `0x00363B98` | `wrap` | ParticleBegin(count, scale) (VU1 0x08E0) |
| `0x00363C18` | `wrap` | AtlasSpriteAdd(r128 col, tile, size, x, y, z) |
| `0x00363D48` | `wrap` | AtlasSpriteEnd() |
| `0x00363D78` | `wrap` | AtlasSpriteBegin(count, gridSize) (VU1 0x05E0) |
| `0x00363DE8` | `wrap` | SpriteAdd(r128 col, flip, size, x, y, z) |
| `0x00363F18` | `wrap` | SpriteEnd() |
| `0x00363F48` | `wrap` | SpriteBegin(count) (VU1 0x01B8) |
| `0x00363FF8` | `wrap` | ParticlePacketReserve(state*) |
| `0x003642B8` | `wrap` | AtlasSpritePacketReserve(state*) [RA 0x3642F4] |
| `0x00364548` | `wrap` | SpritePacketReserve(state*) |
| `0x00364D18` | `wrap` | ImmediateVertexContinue(state*, colour, strip, x, y, z, u, v) |
| `0x003652A8` | `wrap` | TextureSetLodState: TEX1 K template 0x4D8BAC / MXL 0x4D8BBC (src/native_texstate.cpp) |
| `0x00365308` | `wrap` | LodBiasSet: sprite/particle K delta 0x4D8BB8, publishes after the original (src/native_texstate.cpp) |
| `0x003653F8` | `wrap` | GsFogWriteTables: fog start/end/density 0x4D8B84..8C (src/native_fog.cpp) |
| `0x00365428` | `wrap` | FogSetColour: FOGCOL state 0x4D8B80 (src/native_fog.cpp) |
| `0x003654E0` | `wrap` | BlendSelect: ALPHA_1 select 0x4D8B78 (src/native_texstate.cpp) |
| `0x00365540` | `wrap` | RenderFlagsCommit: 0x4D8BC8, bit 3 = GS PRIM.FGE (src/native_fog.cpp) |
| `0x00365578` | `wrap` | GS state reset: publishes the LOD/blend values it stored (src/native_texstate.cpp) |
| `0x00365878` | `wrap` | second DMA bank completion fence (src/native_texture_upload.cpp) |
| `0x00366C88` | `wrap` | packet reserve (top): tagged for VU1 start attribution (render_trace) |
| `0x00366D30` | `wrap` | packet reserve: tagged for VU1 start attribution |
| `0x00366D78` | `wrap` | packet reserve, second manager: tagged for VU1 start attribution |
| `0x00366DD8` | `wrap` | packet reserve, second manager: tagged for VU1 start attribution |
| `0x003670C8` | `wrap` | MoviePlay(name) - EOD_SKIP_MOVIES |
| `0x003698E8` | `wrap` | HomebaseBuildMenu: with AllCars every dealer catalog car joins the Homebase lot (src/hle_career.cpp) |
| `0x0036E9C0` | `wrap` | dealer Buy screen: pass-through to MenuRun loop |
| `0x003702F0` | `wrap` | dealer car list: per-frame selection details; tells career_vblank the dealer screen is up (page banner) |
| `0x00370608` | `wrap` | dealer: buy the highlighted car (trade screen); a page turn ends the list menu through it without buying |
| `0x003711E8` | `wrap` | ChooseEve: runs retail ChooseEve natively for offline Career (src/hle_career.cpp) |
| `0x00381D40` | `wrap` | live PS2 minimap/radar draw: rollover-safe XZ projection & bounds capture (BUG-014) |
| `0x00382228` | `wrap` | live PS2 minimap/radar icon draw: strict bounding-box clamping (BUG-014) |
| `0x003896E8` | `wrap` | SDK normal-DMA image submission: 16 boot VRAM pages (src/native_texture_upload.cpp) |
| `0x0038FF40` | `wrap` | default-off netplay consumed SDK pad reply trace |
| `0x0039AFB0` | `wrap` | movie bit-buffer consume/refill: exact RAM fast path, generated fallback |
| `0x003A60E0` | `wrap` | printf (newlib) - mirrored to the log |
