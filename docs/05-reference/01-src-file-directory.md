---
id: "01-src-file-directory"
title: "`src/` File-by-File Annotated Directory"
sidebar_position: 1
description: "Exhaustive, code-extracted index of every C++ header and source file under `src/`, explaining what each file does and its key structs, namespaces, and `SLUS_209.10` addresses."
tags: ["extracted-from-code", "reference"]
---

# `src/` File-by-File Annotated Directory

> **What this page is:** Exhaustive, code-extracted index of every C++ header and source file under `src/`, explaining what each file does and its key structs, namespaces, and `SLUS_209.10` addresses.
> **Applies to:** `eod-recomp` (`main`) + `eod-recomp-shadows` (`pbr-layer2a`) additions.
> **Related:** [Runtime File Directory](02-runtime-file-directory.md) · [Architecture Walkthrough](../01-start-here/02-architecture-walkthrough.md)

## 1. Sub-Packages (`src/assets/`, `src/cooker/`, `src/core/`, `src/editor/`, `src/platform/`)

### `src/assets/` (1 files)

| File | What It Does | Key Symbols |
| :--- | :--- | :--- |
| `src/assets/cooked_format.h` | Cooked asset contract shared by eod_cooker (writer) and eod_core (reader). Spec: docs/CPP20_ARCHITECTURE_SPEC.md "Cooker + native format". Any layout change bumps | `FileKind`, `TexFormat`, `Section`, `SectionEntry`, `Aabb` |

### `src/cooker/` (15 files)

| File | What It Does | Key Symbols |
| :--- | :--- | :--- |
| `src/cooker/archive.cpp` | Defines ns:eod::cooker (archive) | `ns:eod::cooker` |
| `src/cooker/cook.cpp` | Cook orchestration: retail disc -> cooked/&#123;tracks,cars&#125;/*, shared.eodpak, manifest.bin. One job per track archive and per car archive (each job also cooks its own texture batch); | `Sha256`, `StringTable`, `FileBuilder`, `Sec`, `ns:eod::cooker` |
| `src/cooker/cooker.h` | eod_cooker public API: retail disc (read-only) -> cooked/ (src/assets/cooked_format.h). | `CookOptions`, `CookReport`, `ns:eod::cooker` |
| `src/cooker/formats.cpp` | Collision (ground mesh, solids, optional-terrain BSP), route lines and key/value tables. | `ns:eod::cooker` |
| `src/cooker/geometry.cpp` | Defines StripV, ns:eod::cooker (geometry) | `StripV`, `ns:eod::cooker` |
| `src/cooker/nascar_car.cpp` | Implementation of `nascar_car.h`: NASCAR: Dirt to Daytona cars -> Eve of Destruction car packages. Used once, on the owner's machine, to build the | `Box`, `Body`, `Series`, `SourceArchive`, `Disc` |
| `src/cooker/nascar_car.h` | NASCAR: Dirt to Daytona cars -> Eve of Destruction car packages. Used once, on the owner's machine, to build the | `CarPack`, `File`, `ns:eod::cooker` |
| `src/cooker/nascar_track.cpp` | Implementation of `nascar_track.h`: NASCAR: Dirt to Daytona track -> Eve of Destruction track archive. Used once, on the owner's machine, to build the shareable track mods; the game only eve | `Shift`, `Placement`, `Cmd`, `Leaf`, `Item` |
| `src/cooker/nascar_track.h` | NASCAR: Dirt to Daytona track -> Eve of Destruction track archive. Used once, on the owner's machine, to build the shareable track mods; the game only ever sees the finished archive inside a | `SourceMember`, `SourceTrackName`, `TrackConvertReport`, `TrackConvertInput`, `ns:eod::cooker` |
| `src/cooker/retail_formats.h` | Readers for the retail disc files. The cooker is the only consumer of these on the game side; tools/native_kit and the frozen Qt preview reuse them for the asset library. | `ArchiveEntry`, `Archive`, `MeshVertex`, `DentBinding`, `DecodedPart` |
| `src/cooker/retail_writer.cpp` | Implementation of `retail_writer.h`: Writers for the disc's file formats, shared by the source-game converters (nascar_track.cpp, nascar_car.cpp). | `ns:eod::cooker::writer` |
| `src/cooker/retail_writer.h` | Writers for the disc's file formats, shared by the source-game converters (nascar_track.cpp, nascar_car.cpp). | `OutMember`, `ns:eod::cooker::writer` |
| `src/cooker/surface_check.cpp` | Implementation of `surface_check.h`: Coplanar surface layering and surface health report for cooked tracks. assign_layers cook time: where two depth-writing surfaces share a plane, picks whi | `Tri`, `Overlap`, `ns:eod::cooker` |
| `src/cooker/surface_check.h` | Coplanar surface layering and surface health report for cooked tracks. assign_layers cook time: where two depth-writing surfaces share a plane, picks which one shows and | `TrackSurfaces`, `SurfaceIssue`, `SurfaceReport`, `ns:eod::cooker` |
| `src/cooker/textures.cpp` | Defines ns:eod::cooker (textures) | `ns:eod::cooker` |

### `src/core/` (11 files)

| File | What It Does | Key Symbols |
| :--- | :--- | :--- |
| `src/core/arena.cpp` | Implementation of `arena.h`: eod_core memory: reserved-slab bump arenas + string interner. Spec: docs/CPP20_ARCHITECTURE_SPEC.md "eod_core memory/CPU". | `ns:eod::core` |
| `src/core/arena.h` | eod_core memory: reserved-slab bump arenas + string interner. Spec: docs/CPP20_ARCHITECTURE_SPEC.md "eod_core memory/CPU". | `Arena`, `StringInterner`, `Entry`, `PersistentArena`, `TrackArena` |
| `src/core/engine.cpp` | Engine services (see engine.h for the contract). | `Engine`, `ns:eod::engine` |
| `src/core/engine.h` | Engine services: the process-wide job system, arenas, cooked-track cache and cooked dir. Spec: docs/CPP20_ARCHITECTURE_SPEC.md "Paradigm", "eod_core memory/CPU", "Platform" (frame-1-first bo | `BootOptions`, `CookState`, `Status`, `ns:eod::engine` |
| `src/core/hot_path.h` | Hot-path discipline shared by game, cooker and editor (docs/CPP20_ARCHITECTURE_SPEC.md "eod_core memory/CPU"). | `ns:eod::core` |
| `src/core/jobs.cpp` | if defined(__x86_64__) \|\| defined(_M_X64) endif | `ns:eod::core` |
| `src/core/jobs.h` | eod_core work-stealing job system. Spec: docs/CPP20_ARCHITECTURE_SPEC.md "eod_core memory/CPU". Layout: N = max(2, hardware_concurrency-1) Foreground workers (QoS user-initiated -> P-cores), | `CancelToken`, `Generation`, `TaskGroup`, `JobSystem`, `MpmcQueue` |
| `src/core/spatial.cpp` | Implementation of `spatial.h`: eod_core spatial queries: XZ uniform grid (objects / collision tris / barriers), BVH ray casts, ground height, object picking, and the editor overlap queries p | `Bits`, `ns:eod::core` |
| `src/core/spatial.h` | eod_core spatial queries: XZ uniform grid (objects / collision tris / barriers), BVH ray casts, ground height, object picking, and the editor overlap queries ported from | `Vec3`, `XzGrid`, `XzRect`, `RayHit`, `TrackWorld` |
| `src/core/track_world.cpp` | Implementation of `track_world.h`: eod_core cooked-asset reader + TrackWorld SoA + TrackCache. Spec: docs/CPP20_ARCHITECTURE_SPEC.md "eod_core memory/CPU"; format: src/assets/cooked_format.h | `ns:eod::core` |
| `src/core/track_world.h` | eod_core cooked-asset reader + TrackWorld SoA + TrackCache. Spec: docs/CPP20_ARCHITECTURE_SPEC.md "eod_core memory/CPU"; format: src/assets/cooked_format.h. | `Mat4`, `Decomposed`, `CookedFile`, `HotSnapshot`, `TrackWorld` |

### `src/editor/` (4 files)

| File | What It Does | Key Symbols |
| :--- | :--- | :--- |
| `src/editor/editor_document.cpp` | Native C++20 In-Engine World Editor document, undo ring, PIE snapshot, JSON I/O, and spatial queries. | `MapEntry`, `ns:eod::editor` |
| `src/editor/editor_state.h` | Native C++20 In-Engine World Editor state, undo stack, PIE snapshot, and document I/O. Spec: docs/CPP20_ARCHITECTURE_SPEC.md "Editor parity checklist". | `EditorMode`, `EditorTool`, `TransformSpace`, `PieLaunchMode`, `SkyPreset` |
| `src/editor/editor_ui.cpp` | Native C++20 In-Engine World Editor UI (Wreckfest 2 flat dark charcoal + orange theme). | `ScopedWreckfestTheme`, `AxisDef`, `ns:eod::editor` |
| `src/editor/editor_ui.h` | Native C++20 In-Engine World Editor UI entrypoints (Wreckfest 2 dark charcoal + orange theme). | `ns:eod::editor` |

### `src/platform/` (3 files)

| File | What It Does | Key Symbols |
| :--- | :--- | :--- |
| `src/platform/file_io.h` | OS services for eod_core: memory-mapped files, async reads, virtual memory, thread QoS, clock. Every OS call in the engine core lives behind this header (file_io_posix.cpp / file_io_win32.cp | `Priority`, `MappedFile`, `AsyncFile`, `Impl`, `ns:eod::platform` |
| `src/platform/file_io_posix.cpp` | POSIX (macOS + Linux) implementation of src/platform/file_io.h. if defined(__APPLE__) else endif | `ReadSlot`, `AsyncFile`, `ns:eod::platform` |
| `src/platform/file_io_win32.cpp` | Windows implementation of src/platform/file_io.h. PrefetchVirtualMemory needs Windows 8 headers; some toolchains default lower. | `ReadSlot`, `AsyncFile`, `ns:eod::platform` |

## 2. Top-Level `src/` Modules by Subsystem

### Online Multiplayer, Netplay & Streaming (61 files)

| File | What It Does | Key Symbols / Addresses |
| :--- | :--- | :--- |
| `src/audio_lobby_mix.cpp` | Implementation of `audio_lobby_mix.h`: Wave 3 Phase 2 (RT-11 & AUD-001): Shuffled menu/lobby soundtrack, 4 independent volume sliders (Music/SFX/Announcer/Voice), Opus voice ducking, and sof | `ns:eod::audio_mix` |
| `src/audio_lobby_mix.h` | Wave 3 Phase 2 (RT-11 & AUD-001): Shuffled menu/lobby soundtrack, 4 independent volume sliders (Music/SFX/Announcer/Voice), Opus voice ducking, and soft-clip | `MixSettings`, `LobbyAudioMixer`, `ns:eod::audio_mix` |
| `src/join_link.cpp` | ifdef _WIN32 ifndef NOMINMAX define NOMINMAX endif endif | `ns:join_link` |
| `src/join_link.h` | Invite links. A lobby is shared as a web page, kPage#CODE; its button opens eod://join/CODE, which the computer | `ns:join_link` |
| `src/netplay_battle.h` | Defines BattleLife, BattleFrame, BattleFramePage, ns:netplay (netplay battle) | `BattleLife`, `BattleFrame`, `BattleFramePage`, `ns:netplay` |
| `src/netplay_car.cpp` | Implementation of `netplay_car.h`: Netplay car state: read the native car, impose state on a puppet, smooth remote cars. Layout verified in docs/NETPLAY_STATE_SYNC.md (all offsets SLUS_209.1 | `ns:netplay_car` |
| `src/netplay_car.h` | Netplay car state: read the native car, impose state on a puppet, smooth remote cars. Layout verified in docs/NETPLAY_STATE_SYNC.md (all offsets SLUS_209.10): | `State`, `Easing`, `Remote`, `Entry`, `ns:netplay_car` |
| `src/netplay_chicken.h` | Defines ChickenAction, ChickenEvent, ChickenChannel, Pending (netplay chicken) | `ChickenAction`, `ChickenEvent`, `ChickenChannel`, `Pending`, `Send` |
| `src/netplay_content.h` | Compatibility checksum, not an authentication or trust signature. Compare the effective read-only DATA tree in the same overlay order as the IOP. Soundtracks | `ContentSource`, `ContentProfile`, `ContentFingerprint`, `ns:netplay` |
| `src/netplay_control.h` | Defines SeedPair, Control, ns:netplay (netplay control) | `SeedPair`, `Control`, `ns:netplay` |
| `src/netplay_damage_detail.cpp` | Implementation of `netplay_damage_detail.h`: Defines ns:netplay_damage (netplay damage detail) | `ns:netplay_damage` |
| `src/netplay_damage_detail.h` | Defines ns:netplay_damage (netplay damage detail) | `ns:netplay_damage` |
| `src/netplay_design_offer.h` | Defines Target, Offer, Route, PackageRequest (netplay design offer) | `Target`, `Offer`, `Route`, `PackageRequest`, `PackageChunk` |
| `src/netplay_eve.cpp` | see netplay_eve.h. | `ns:netplay::eve` |
| `src/netplay_eve.h` | What an online lobby does between races: the waiting race a host drives until enough people are there, the countdown | `Event`, `Row`, `Finish`, `Stage`, `State` |
| `src/netplay_event_completion.h` | Defines EventCompletionMode, EventFinishState, EventHostClock, RoutePing (netplay event completion) | `EventCompletionMode`, `EventFinishState`, `EventHostClock`, `RoutePing`, `EventResultSlot` |
| `src/netplay_hooks.h` | Function-pointer registry the native hooks call into, so hook files (and their unit tests) need no link dependency on the netplay session. netplay_session.cpp fills it in. | `RaceResults`, `TuneRange`, `StartInfo`, `ns:unified_results`, `ns:netplay_hooks` |
| `src/netplay_impact_fixture.h` | Defines Observation, ns:netplay_impact_fixture (netplay impact fixture) | `Observation`, `ns:netplay_impact_fixture` |
| `src/netplay_impacts.cpp` | ifndef EOD_IMPACTS_PURE_TEST endif | `ns:netplay::impacts` |
| `src/netplay_impacts.h` | Wave 3 Phase 2: 150-250ms bilateral momentum impact sync, impulse/boost/blast clamping (PHY-001, PHY-002, PHY-004, PHY-005), and human+AI damage/totaled parity. | `ClampConfig`, `CarKinematics`, `BilateralResolution`, `ns:netplay::impacts` |
| `src/netplay_invariants.h` | Cross-platform (Windows/macOS/Linux) online lobby, grid-size, bot-count, roster validation, and deterministic tick-step boundary invariants. | `LobbyInvariants`, `ServerTickGate`, `HeadlessTickScheduler`, `ns:netplay` |
| `src/netplay_link.cpp` | ifdef EOD_HAVE_GNS endif | `PeerLink`, `ns:netplay` |
| `src/netplay_link.h` | Defines PeerLink, State, Impl, ns:netplay (netplay link) | `PeerLink`, `State`, `Impl`, `ns:netplay` |
| `src/netplay_livery.h` | Defines Offer, Asset, Request, Chunk (netplay livery) | `Offer`, `Asset`, `Request`, `Chunk`, `Download` |
| `src/netplay_lobby_browser.h` | Public lobby description, carried opaquely by the relay (tools/relay) to every player who opens the lobby list. | `PublicLobby`, `Heir`, `Succession`, `ns:netplay` |
| `src/netplay_lobby_maps.h` | Defines LobbyMaps, ns:netplay::maps (netplay lobby maps) | `LobbyMaps`, `ns:netplay::maps` |
| `src/netplay_map_transfer.h` | Defines TransferKind, Offer, ContentOffer, TransferProgress (netplay map transfer) | `TransferKind`, `Offer`, `ContentOffer`, `TransferProgress`, `Window` |
| `src/netplay_mod_stream.cpp` | Implementation of `netplay_mod_stream.h`: Wave 3 FR-LOB-2 / RT-3 / RT-19 / RT-21: Multi-kind lobby mod & custom game preset streaming (custom maps, custom cars, | `Sha256`, `ns:netplay::mod_stream` |
| `src/netplay_mod_stream.h` | Wave 3 FR-LOB-2 / RT-3 / RT-19 / RT-21: Multi-kind lobby mod & custom game preset streaming (custom maps, custom cars, | `PackageStore`, `SessionManifest`, `PeerStreamState`, `PersistedAsset`, `HostModStreamer` |
| `src/netplay_modes_sync.cpp` | Implementation of `netplay_modes_sync.h`: Wave 3 Phase 2: 26+ modes synchronization (Trailer, Chain, Gauntlet, Detention, Wrangling, Derby, Battle, Soccer, CTF, Battle Royale, Infection, Fie | `ns:netplay::modes_sync` |
| `src/netplay_modes_sync.h` | Wave 3 Phase 2: 26+ modes synchronization (Trailer, Chain, Gauntlet, Detention, Wrangling, Derby, Battle, Soccer, CTF, Battle Royale, Infection, Fiesta), | `TrailerSlotSync`, `ChainPairSync`, `BattleRoyaleHudState`, `SlotControlState`, `ModeSyncEngine` |
| `src/netplay_names.cpp` | Implementation of `netplay_names.h`: Defines Tag, Camera, TerrainFace, Box (netplay names) | `ns:netplay::names` |
| `src/netplay_names.h` | Defines Tag, Camera, TerrainFace, Box (netplay names) | `Tag`, `Camera`, `TerrainFace`, `Box`, `Tube` |
| `src/netplay_online.cpp` | Garage Code internet layer: see netplay_online.h and docs/NETPLAY_INTERNET.md. ifdef _WIN32 | `HostPort`, `Online`, `JobState`, `Tracker`, `ns:netplay_online` |
| `src/netplay_online.h` | Garage Code internet layer (worker threads, own sockets except the game socket, which is only written to for STUN; incoming STUN replies are fed in by the session's poll()). | `Addr`, `Job`, `Report`, `Online`, `Impl` |
| `src/netplay_online_wire.h` | Garage Code internet layer, pure codecs (no sockets): SHA-1, join codes, rendezvous hashes, STUN, BitTorrent UDP tracker (BEP 15), NAT-PMP / PCP and UPnP IGD messages. | `Sha1`, `CodeCheck`, `ns:netplay_online` |
| `src/netplay_peer_activity.h` | Defines PeerActivity, ns:netplay (netplay peer activity) | `PeerActivity`, `ns:netplay` |
| `src/netplay_protocol.h` | Defines MessageKind, Packet, WirePacket, ns:netplay (netplay protocol) | `MessageKind`, `Packet`, `WirePacket`, `ns:netplay` |
| `src/netplay_protocol_v3.h` | Netplay Wave 3 Frozen Protocol Dictionary (Phase 1.5 Lock). Owned solely by integrator; read-only for all Phase 2 workers. | `ModBundleKind`, `ModTransferState`, `ImpactCause`, `ChickenReconcileAction`, `SelectionPolicy` |
| `src/netplay_puppet.h` | Registry of puppet cars (remote players' cars in this game). Header-only so native hooks and their unit tests need no netplay link dependency. | `ns:netplay_car` |
| `src/netplay_referee.cpp` | Implementation of `netplay_referee.h`: The referee: the object that keeps the score of an arena event (soccer, red rover, push-off, detention, ...). Every computer runs its own, fed by sligh | `ns:netplay_referee` |
| `src/netplay_referee.h` | The referee: the object that keeps the score of an arena event (soccer, red rover, push-off, detention, ...). Every computer runs its own, fed by slightly different crashes. Online the host' | `State`, `Region`, `Sender`, `Page`, `Follower` |
| `src/netplay_relay.cpp` | ifdef _WIN32 else endif ifndef EOD_RELAY_ENDPOINT define EOD_RELAY_ENDPOINT "" endif | `GarageRelay`, `ns:netplay` |
| `src/netplay_relay.h` | ifdef _WIN32 else endif | `GarageRelay`, `ListState`, `Resolution`, `Admission`, `ns:netplay` |
| `src/netplay_report.cpp` | The online state as JSON, for the game MCP's online_state (src/agent_mcp.cpp). What a player could see, never the password. | `ns:netplay` |
| `src/netplay_report.h` | Defines ns:netplay (netplay report) | `ns:netplay` |
| `src/netplay_safety.cpp` | Implementation of `netplay_safety.h`: Wave 3 Phase 2 (RT-21): Crash-proof malformed-packet validator & plain-English fallback, 1-click bug report formatter, and lightweight online replay rin | `ns:netplay::safety` |
| `src/netplay_safety.h` | Wave 3 Phase 2 (RT-21): Crash-proof malformed-packet validator & plain-English fallback, 1-click bug report formatter, and lightweight online replay ring buffer. | `PacketAuditResult`, `ReplayFrame`, `ReplayRecorder`, `ns:netplay::safety` |
| `src/netplay_session.cpp` | Online play session: see netplay_session.h and docs/NETPLAY_STATE_SYNC.md. ifdef _WIN32 Include the SDK before the EE register macros; Win64 unwind metadata has a field named R. | `f_001675C0`, `f_00166F48`, `f_001671E8`, `ns:netplay` |
| `src/netplay_session.h` | Online play: lobby, event flow and car-state sync (state sync, host star topology). Everything runs on the EE thread: poll() is called every vblank and from the blocking | `DesignFriend`, `RosterSlot`, `Session`, `Impl`, `ns:netplay` |
| `src/netplay_slot_mask.h` | Per-car bit set shared by netplay, mutators and the lobby: one bit per grid slot, sized by battle_layout::kMaxCars (no fixed 16/32-player cap). Wire form: kSlotMaskBytes bytes, slot 0 = bit | `ns:netplay` |
| `src/netplay_snapshot.h` | Race snapshots: a fixed 32-byte car record and the per-player send schedule. A record is encoded once per tick and copied to every player that needs it. | `Bits`, `Schedule`, `Send`, `ns:netplay::snapshot` |
| `src/netplay_towed.cpp` | Implementation of `netplay_towed.h`: What hangs behind a car online: the trailer of a trailer race, the second car of a chain race. Every computer lets it swing on its own hitch. Its driver' | `ns:netplay_towed` |
| `src/netplay_towed.h` | What hangs behind a car online: the trailer of a trailer race, the second car of a chain race. Every computer lets it swing on its own hitch. Its driver's computer (the host for computer dri | `Writer`, `Reader`, `Link`, `Row`, `Follower` |
| `src/netplay_trace.cpp` | Default-off native diagnostics; separate explicit test controls/seed options modify native inputs only when requested. Normal offline behavior is retained. | `Settled`, `PrevSlotKinematics`, `f_001D3FB8`, `f_00189648`, `f_00177718` |
| `src/netplay_trace.h` | Diagnostic only: observes bytes returned by the native SDK pad read. | `Car`, `Clock`, `ns:motion_watch` |
| `src/netplay_voice.cpp` | ifdef EOD_HAVE_OPUS endif | `Session`, `Entry`, `Peer`, `DecoderSlot`, `ns:netplay::voice` |
| `src/netplay_voice.h` | Defines Packet, Receive, Playback, StereoMixer (netplay voice) | `Packet`, `Receive`, `Playback`, `StereoMixer`, `Session` |
| `src/netplay_wire.h` | Netplay v2 wire format (state sync). Plain UDP datagrams, big endian, no host structs. Car snapshots are disposable. Chicken events have an ordered, acknowledged stream | `Writer`, `Reader`, `ns:netplay` |
| `src/ui_online_hub.cpp` | Implementation of `ui_online_hub.h`: Wave 3 Phase 2 (RT-12, RT-13, RT-17, RT-18, RT-20, NFR-6, Q3=A): 100% Native Gamepad+KBM Online Hub state machine: | `ns:eod::ui_hub` |
| `src/ui_online_hub.h` | Wave 3 Phase 2 (RT-12, RT-13, RT-17, RT-18, RT-20, NFR-6, Q3=A): 100% Native Gamepad+KBM Online Hub state machine: | `Screen`, `NavInput`, `FriendEntry`, `HubSettings`, `OnlineHubController` |

### Mutator Engine & Party Modes (16 files)

| File | What It Does | Key Symbols / Addresses |
| :--- | :--- | :--- |
| `src/battle_royale.h` | Battle Royale: one life each, the last car running wins. Decides on the host (or alone) when it is over and in which order. | `Referee`, `ns:battle_royale` |
| `src/last_man.cpp` | Implementation of `last_man.h`: Last Man Race (event 0x00082118) lap eliminations, scaled to any car and lap count. Retail (0x1B9650 RaceDriverCrossLine, event bit 0x80000 at 0x484FEC): a dr | `ns:last_man` |
| `src/last_man.h` | Last Man Race (event 0x00082118) lap eliminations, scaled to any car and lap count. Retail (0x1B9650 RaceDriverCrossLine, event bit 0x80000 at 0x484FEC): a driver crossing the line with | `ns:last_man` |
| `src/match_rules.h` | Host-chosen match end rules for the next event (offline hub, online lobby, direct start). 0 in any field keeps the game's own rule. Read by the native masters: | `Rules`, `ModeRuleGroup`, `ns:match_rules` |
| `src/mutator_chain.cpp` | Implementation of `mutator_chain.h`: Host-side spring-damper chain tether & mid-match trailer detach controller (RF_CHAIN_TETHER / RF_TRAILER). | `ns:mutator` |
| `src/mutator_chain.h` | Host-side spring-damper chain tether & mid-match trailer detach controller (RF_CHAIN_TETHER / RF_TRAILER). | `ChainSystem`, `ns:mutator` |
| `src/mutator_engine.cpp` | Implementation of `mutator_engine.h`: Defines ResolvedVehicle, Engine, BodyBaseline, ns:mutator (mutator engine) | `ns:mutator` |
| `src/mutator_engine.h` | Defines ResolvedVehicle, Engine, BodyBaseline, ns:mutator (mutator engine) | `ResolvedVehicle`, `Engine`, `BodyBaseline`, `ns:mutator` |
| `src/mutator_hooks.h` | Lightweight header-only bridge between native game hooks (game_patches.cpp, hle_recovery.cpp, car_damage.cpp) and the MutatorEngine. Mirrors | `SlotState`, `WorldCamera`, `HudSnapshot`, `RenderSnapshot`, `ns:mutator_hooks` |
| `src/mutator_native_bridge.cpp` | Native EE runtime bridge for MutatorEngine (Milestone 2). Linked only into the full `eod` executable (picked up by src/*.cpp glob); | `MutatorNativeBridgeInstaller` |
| `src/mutator_presets.h` | Built-in Online Play Gametype Presets for MutatorEngine. Selectable directly by the lobby host via the "GAMETYPE" option in Online Play. | `ns:mutator` |
| `src/mutator_schema.h` | Grounded Gametype & Mutator Schema (SLUS_209.10 + eod-recomp). All bitflags mirror verified retail constants: - RuleFlags low/upper bits: Master Event Registry (0x003C3A70) | `PhysicsTraits`, `RoleId`, `RoleOverride`, `AnchorKind`, `TriggerKind` |
| `src/mutator_triggers.cpp` | Implementation of `mutator_triggers.h`: Dynamic Trigger Volume, Shrinking Battle Royale Storm, CTF Flag & Halo Infection (Tag) evaluator for MutatorEngine. | `ns:mutator` |
| `src/mutator_triggers.h` | Dynamic Trigger Volume, Shrinking Battle Royale Storm, CTF Flag & Halo Infection (Tag) evaluator for MutatorEngine. | `TriggerSystem`, `TickResult`, `ns:mutator` |
| `src/mutator_warp.cpp` | Implementation of `mutator_warp.h`: Atomic in-place vehicle warp & repair (Milestone 2). Relocates RigidBody, WheelSet, Car pose/velocity, scene bounds, HUD latch, | `ns:mutator` |
| `src/mutator_warp.h` | Atomic in-place vehicle warp & repair (Milestone 2). Relocates RigidBody, WheelSet, Car pose/velocity, scene bounds, HUD latch, | `WarpPose`, `ns:mutator` |

### Dares, Feats & Event Lifecycle (12 files)

| File | What It Does | Key Symbols / Addresses |
| :--- | :--- | :--- |
| `src/eve_tracker.cpp` | native EveTracker recording, ranking and standings for every car (config/hle.txt `replace`). Retail kept 20 finishers per event record and 30 rows per Eve standings inside the tracker object | `GuestCalls`, `ApiCalls`, `ns:eve_tracker` |
| `src/eve_tracker.h` | native EveTracker results tables (src/eve_tracker.cpp). The EveTracker (heap 0x2824 bytes, pointer 0x3C4BF8; vtables 0x3EEBC8 Career, 0x3EEC40 Season) kept 20 finishers | `Row`, `Progress`, `RunRaceContest`, `ns:eve_tracker` |
| `src/extras.cpp` | see extras.h. | `ns:extras` |
| `src/extras.h` | the films, prizes and credits of the game's own files, for Settings > Extras. | `Film`, `Prize`, `ns:extras` |
| `src/race_replay.cpp` | plays the recording of the race that just ended, for "Watch the replay" on the results page. The loop of 0x10C8D8 without its buttons, its labels and its fades: the menu draws those and send | `f_0013D460()`, `f_00211230()`, `f_00177248()`, `f_00175600()`, `f_00106998()` |
| `src/race_results.cpp` | final standings collector for the Unified UI results view (see race_results.h). Guest layouts read here (all grown to battle_layout::kMaxCars by tools/recomp.py): | `Row`, `ns:race_results` |
| `src/race_results.h` | final standings of every car (1..battle_layout::kMaxCars) for the Unified UI results view (runtime/ui/results_screen.h). Native reads of the game's own standings; no retail menu involved. | `RunRaceContest`, `ns:race_results` |
| `src/race_setup.cpp` | Live race-setup (world description) registry for the recompiled owner frames (ee.h eod_setup_fix, src/battle_layout.h kSetup*). Frames nest, so registration is a stack; a frame left by longj | `f_00213260`, `f_0012A270`, `f_00179920` |
| `src/session_start.cpp` | Direct session start. See session_start.h and docs RACE_SETUP_MAP.md. Guest facts used (SLUS_209.10): 0x2BEC08 title screen (start.lyt); returns 1 when passed | `Plan`, `f_002BEC08`, `f_002A1298`, `f_00116558`, `f_00270C10` |
| `src/session_start.h` | Direct session start (developer hook for the future in-game front end). EOD_DIRECT_START="mode=action;track=Anoka;event=Battle (8 AI);car=Phantom;paint=0;humans=1" | `SessionRequest`, `PendingOfflineMatch`, `PendingCareerWarp`, `TransitionTarget`, `SessionTransition` |
| `src/special_events.cpp` | Implementation of `special_events.h`: Events the disc holds but its race lists never offer: the thirty dares (championship Eves, four of them hidden even | `f_00205388`, `f_00205230`, `ns:dares` |
| `src/special_events.h` | Events the disc holds but its race lists never offer: the thirty dares (championship Eves, four of them hidden even | `Restored`, `Dare`, `Setup`, `Outcome`, `Finish` |

### Paint Shop, Native Garage & Vinyls (29 files)

| File | What It Does | Key Symbols / Addresses |
| :--- | :--- | :--- |
| `src/hle_paintkit.cpp` | Native C++20 Paint Studio over retail's real indoor 3D Paint Garage, Career livery binder, and Live-Link world/input/UI bridge registrar. | `f_002D4698`, `f_002D5180`, `f_002D5760`, `f_0034E8D0`, `f_00220740` |
| `src/hle_showroom.cpp` | 3D Showroom, Yard Scene Actor Table & Camera Systems Modernization Decompiled reverse-engineering structures and modern 360-degree turntable orbit controls. | `f_001C31A0`, `f_001D2DC8` |
| `src/hle_showroom.h` | 3D Showroom, Yard Scene Actor Table & Camera Systems Modernization Decompiled reverse-engineering structures and modern 360-degree turntable orbit controls. | `Vector3f`, `Matrix4x4f`, `Matrix3x4f`, `YardActorEntry`, `CarMgrTable` |
| `src/menu_car.cpp` | Implementation of `menu_car.h`: any car in the game as the full-detail model the menu turns around (runtime/render/menu_model.h). | `ns:menu_car` |
| `src/menu_car.h` | any car in the game as the full-detail model the menu turns around (runtime/render/menu_model.h). | `Want`, `Car`, `ns:menu_car` |
| `src/native_garage.h` | Defines PaintMaterial, Origin, Page, Request (native garage) | `PaintMaterial`, `Origin`, `Page`, `Request`, `VehicleChoice` |
| `src/native_garage_appearance.h` | Defines InstanceAppearances, InspectionLight, SubmissionAppearance, AppearanceScope (native garage appearance) | `InstanceAppearances`, `InspectionLight`, `SubmissionAppearance`, `AppearanceScope`, `PartLiveries` |
| `src/native_garage_damage.h` | Defines Zone, ns:native_garage, ns:stored_damage (native garage damage) | `Zone`, `ns:native_garage`, `ns:stored_damage` |
| `src/native_garage_parts.h` | Defines Upgrade, ns:native_garage::mechanical (native garage parts) | `Upgrade`, `ns:native_garage::mechanical` |
| `src/native_garage_preview.h` | Defines ScreenPoint, ns:native_garage::preview (native garage preview) | `ScreenPoint`, `ns:native_garage::preview` |
| `src/native_garage_retail_parts.h` | Retail-only inventory and stock assembly inspection. The parts catalogue describes tuning, not interchangeable body meshes. Read from the user's | `CatalogEntry`, `Inspection`, `ns:native_garage::retail_parts` |
| `src/native_garage_scene.h` | Native garage preview scene. Decode the shipped room and wheel models using the same C++ cooker as game assets; keep presentation surfaces outside the | `Texture`, `Face`, `Room`, `WheelFit`, `VAL` |
| `src/paint_gallery_client.cpp` | ifdef EOD_GALLERY_CURL elif defined(_WIN32) ifndef NOMINMAX define NOMINMAX endif endif ifndef EOD_GALLERY_ENDPOINT | `Http`, `ResponseBuffer`, `InternetHandle`, `ns:paint_gallery` |
| `src/paint_gallery_client.h` | Defines Reply, State, Listing, FriendOffer (paint gallery client) | `Reply`, `State`, `Listing`, `FriendOffer`, `Client` |
| `src/paint_group_store.h` | Defines Document, ns:paint_studio::group_store (paint group store) | `Document`, `ns:paint_studio::group_store` |
| `src/paint_interior.h` | Defines ns:native_garage (paint interior) | `ns:native_garage` |
| `src/paint_library.cpp` | Implementation of `paint_library.h`: Defines DesignSummary, Permission, ShareMetadata, SharedRevision (paint library) | `ScratchDirectory`, `ns:paint_library` |
| `src/paint_library.h` | Defines DesignSummary, Permission, ShareMetadata, SharedRevision (paint library) | `DesignSummary`, `Permission`, `ShareMetadata`, `SharedRevision`, `ns:paint_library` |
| `src/paint_network_raster.h` | Defines PartImage, Parts, ns:paint_network_raster (paint network raster) | `PartImage`, `Parts`, `ns:paint_network_raster` |
| `src/paint_png.h` | Shared native bounded PNG decoder and writer for Paint Shop, imported livery packages and gallery service. | `ZlibInflate`, `Huff`, `ns:paint_png` |
| `src/paint_projection.h` | Defines Frame, Sample, Counterpart, MirrorTransform (paint projection) | `Frame`, `Sample`, `Counterpart`, `MirrorTransform`, `Run` |
| `src/paint_sheet.h` | The car's paint unfolded into one flat sheet seen from above: nose at the top, the car's right side to the right, both sides, the nose and the tail folded | `Point`, `Layout`, `Map`, `Row`, `Entry` |
| `src/paint_studio.cpp` | Native C++20 3D Paint Studio core engine, BVH raycaster, 2K/4K/8K non-destructive layer compositor, self-contained PNG codec & SHA-256, | `ns:paint_studio` |
| `src/paint_studio.h` | Native C++20 3D Paint Studio engine, BVH raycaster, 2K/4K/8K non-destructive layer compositor, and cross-platform livery store. | `Parts`, `Art`, `Item`, `Coverage`, `SharedTexels` |
| `src/paint_uv_domain.h` | Defines PaintPart, ns:paint_studio (paint uv domain) | `PaintPart`, `ns:paint_studio` |
| `src/vinyl_library.cpp` | ifdef _WIN32 ifndef NOMINMAX define NOMINMAX endif endif | `Vec`, `Writer`, `Reader`, `ns:vinyl` |
| `src/vinyl_library.h` | Vector vinyls for the Paint Shop: artwork, its rasteriser, the file vinyl packs keep them in, and the reader for every vinyl of the player's | `Shape`, `Art`, `Image`, `Category`, `Placement` |
| `src/vinyl_packs.cpp` | Implementation of `vinyl_packs.h`: The vinyls the Paint Shop offers: everything in the switched-on vinyl packs. A pack is a paint mod (kind "skin") with a VINYLS folder that holds | `ns:vinyl` |
| `src/vinyl_packs.h` | The vinyls the Paint Shop offers: everything in the switched-on vinyl packs. A pack is a paint mod (kind "skin") with a VINYLS folder that holds | `Packs`, `Result`, `ns:vinyl` |

### Battle AI, Bots, Damage & Weapons (18 files)

| File | What It Does | Key Symbols / Addresses |
| :--- | :--- | :--- |
| `src/battle_bots.cpp` | Native Battle participant and weapon construction bridges. These hooks run during session creation; they do not advance physics, weapons or the clock. | `f_0012C158`, `f_0020FD48`, `f_00166B50`, `f_00119428`, `f_00167A88` |
| `src/battle_bots.h` | Snapshot of native type-0x51 records from the most recent world car build. Human identity comes from the native record type, never from slot ordering | `f_0012C158`, `f_0020FD48`, `f_00167C70`, `f_0012AEF0`, `f_001116E0` |
| `src/battle_driver.cpp` | Battle has no native AI controller: arena factory 0x138288 chooses NullDriver. Supply its missing input policy after the native AICar update, not | `State`, `f_0017E000`, `f_001671E8`, `f_001A2D20`, `f_001384C0` |
| `src/battle_driver.h` | Called before a new native world is constructed; guest pointers can be reused. | `PieLiveControlUpdate` |
| `src/battle_events.cpp` | Battle on every map, strictly additive. Native Eve catalogs load per game mode (0x124E08 -> 0x124870 -> 0x1244A8, then | `f_00135BB0`, `f_001244A8`, `f_001252C0`, `f_0010AFA0`, `f_001515B8` |
| `src/battle_events.h` | Appends "Battle (4 AI)" and "Battle (8 AI)" to every visible Action and multiplayer track Eve after the outermost native Eve VAL load. | `f_001244A8`, `f_001252C0`, `f_0010AFA0`, `f_001515B8` |
| `src/battle_layout.h` | Battle layout shared by the runtime hooks and tools/recomp.py (keep the two in step; tools/tests/test_battle_layout.py compares them). | `ns:battle_layout` |
| `src/battle_navigation.cpp` | Implementation of `battle_navigation.h`: Defines Point, Reader, Navigation, Node (battle navigation) | `Projection`, `ns:battle_navigation` |
| `src/battle_navigation.h` | Defines Point, Reader, Navigation, Node (battle navigation) | `Point`, `Reader`, `Navigation`, `Node`, `Choice` |
| `src/bone_pose.cpp` | Skinned-mesh bone palette upload (SLUS_209.10), see docs/EE_RENDER_SUBMISSION.md. 0x34C9F8 BonePaletteUpload(first, bones, count): forwards to 0x35DBD8. | `f_0034C9F8`, `f_0035DBD8`, `f_0035A810`, `f_0035DD28`, `f_0034CA18` |
| `src/car_damage.cpp` | car collision damage and dents (SLUS_209.10), readable C++ replacing the recompiled code. Stage R3 of the native renderer: these functions own the dent offsets the native | `f_0017B918` |
| `src/car_slots.cpp` | Per-car native tables sized by the grid (src/battle_layout.h kMaxCars) instead of twenty. 0x2134A0 CarMgrInit as readable C++ (config/hle.txt replace): native allocates CarMgr::info with | `f_002134A0` |
| `src/chicken_prop.h` | Defines Type, Hit, ns:chicken_prop (chicken prop) | `Type`, `Hit`, `ns:chicken_prop` |
| `src/chicken_replay.cpp` | Online launchers are ordinary native scene objects. The host simulates contacts. Replicas play the native flight, particles, sound and retirement once per host event. | `NativeCall`, `f_0017E718` |
| `src/chicken_weapon.h` | Defines ns:chicken_weapon (chicken weapon) | `ns:chicken_weapon` |
| `src/debris_pool.cpp` | the detached wheel and panel phob pools (SLUS_209.10), readable C++ replacing the recompiled owners. Stage R3 Phase A2 of the native renderer (docs/NATIVE_RENDERER.md "Debris | `Frame`, `Pool`, `f_001B3068`, `f_001B3180`, `f_001B3190` |
| `src/grid_spawn.cpp` | Start-grid expansion for every mode. All initial car placement goes through 0x1D92A8 (StartPose(out_pose, grid_index, arg); caller 0x187248 car init / 0x187210 car reset), which asks the | `Slot`, `Candidate`, `Record`, `f_001D92A8` |
| `src/grid_spawn.h` | Start-grid expansion (src/grid_spawn.cpp, wraps StartPose 0x1D92A8): forget the previous world's start poses. Call before a new race world's cars are placed. | `grid_spawn_reset()` |

### Career, Saves & Progression (10 files)

| File | What It Does | Key Symbols / Addresses |
| :--- | :--- | :--- |
| `src/career_saves.cpp` | see career_saves.h. | `ns:career_saves` |
| `src/career_saves.h` | several Careers side by side. The one being played is always saves/profile.json (native_save.h); the others wait in saves/careers/&lt;id>.json. Changing Career swaps only what belongs to it: op | `Save`, `ns:career_saves` |
| `src/career_upgrades.cpp` | Career Vehicle Upgrades, Garage, and Tuning System Decompiled and extended for Test Drive: Eve of Destruction (eod-recomp) | `f_002DFDF8`, `f_002DED18`, `f_002E1BB0`, `f_002E1BC0`, `f_002E1380` |
| `src/career_upgrades.h` | Career Vehicle Upgrades, Garage, and Tuning System Decompiled and extended for Test Drive: Eve of Destruction (eod-recomp) | `CDBPartEntry`, `CarTuningBlock`, `CarDamagePanelsState`, `CDBGarageSlot`, `CDBupgr` |
| `src/career_warp.cpp` | the free-roam half of EOD_DIRECT_START="mode=career;place=...;eve=..." (src/session_start.h). Once the Career hub has answered Drive Around, the Home Driver (vtable 0x3F8398, per-frame updat | `f_0016FE48` |
| `src/hle_career.cpp` | Career unlocks (docs/CAREER_UNLOCKS.md): native Career functions wrapped so the whole Career is open from the start. Every wrapper does nothing unless its [Cheats] setting is on | `Offer`, `f_002E35F0`, `f_003702F0`, `f_00370608`, `f_0036E9C0` |
| `src/hle_career.h` | Career unlocks (src/hle_career.cpp, docs/CAREER_UNLOCKS.md) Every vblank (game_patches_vblank): the money floor and the rank (while the Career's free-roam world runs), the gate table, the de | `career_vblank()`, `career_save_now()` |
| `src/hle_dev_career.cpp` | developer shortcut: EOD_CAREER_EVE=&lt;Eve index> runs that Eve of the loaded Career (CareerDoEve, 0x2DDC08) right where the Career driver (0x112298) would start the | `f_002D58E8`, `f_00201938`, `f_00167D58` |
| `src/native_save.cpp` | Pure C++20 native PC/macOS JSON save system implementation. ifndef EOD_NATIVE_SAVE_HOST_ONLY | `ns:native_save` |
| `src/native_save.h` | Pure C++20 native PC/macOS JSON save system (&lt;user_data_root>/saves/profile.json). Replaces legacy PS2 Memory Card / icon.sys / HSCM binary saves with a human-editable JSON profile | `SaveSection`, `OptionEdit`, `GarageSlotSummary`, `ExtendedGarageEntry`, `ExtendedGarageData` |

### Native Plume Renderer & Scene Hooks (20 files)

| File | What It Does | Key Symbols / Addresses |
| :--- | :--- | :--- |
| `src/detail_fov_policy.h` | Phase 4B (4.4 Logical Culling, 4K Crispness & Detail Tiers + 4.5 Live FOV) Pure policy & projection/frustum math shared by runtime hooks, Plume renderer, | `Tier`, `Policy`, `FrustumBounds`, `ns:eod_detail` |
| `src/draw_distance.h` | Track draw distance (docs/LOD_CULLING_INVESTIGATION.md, "Draw distance"). Pure helpers shared by the runtime hooks and the CPU contract test. | `ns:eod_draw` |
| `src/hle_camera.cpp` | Display aspect for the Mac renderer's per-frame composition, and an opt-in projection trace. Widescreen follows upstream 1.0 (src/game_patches.cpp): the game's own | `LodViewCounts`, `FreeCamState`, `f_0033C168`, `f_001151B0`, `f_0034E530` |
| `src/hle_draw_distance.cpp` | Track draw distance (docs/LOD_CULLING_INVESTIGATION.md, "Draw distance"). [Video] DrawDistance=1..8 (EOD_DRAW_DISTANCE overrides). Above 1, two | `SavedMlist`, `Mlist`, `f_00214678`, `f_003582B8` |
| `src/hle_hud.cpp` | Native semantic HUD rows: translate their anchor while they build draw data. Never classify or modify GS vertices, world geometry, or generic UI objects. | `ActiveMinimapB`, `f_00119888`, `f_00119F40`, `f_0011DC30`, `f_00381D40` |
| `src/hle_lod.cpp` | EE-thread-only diagnostics. Host locals preserve inputs across the original; helpers never assign g_ee, so native caller/callee register effects survive. | `LodViewCounts`, `Table`, `SavedCarLod`, `f_0021ABF8`, `f_0021C6E0` |
| `src/hle_movie.cpp` | MoviePlay(name): plays data\video\&lt;name>.pss with the ezmpegstr player (libmpeg + IPU). With EOD_SKIP_MOVIES=1 movies are | `f_0039AFB0_orig()`, `f_0039AFB0()`, `f_003670C8()`, `f_00113FF8_orig()`, `f_00113FF8()` |
| `src/hle_stream.cpp` | diagnostics and NVMe turbo-loading hooks around the stream file system. | `env_allows_fast_boot()`, `turbo_loading_enabled()`, `skip_memcard_delays()`, `should_skip_progress_draw()`, `f_0033D4F8()` |
| `src/lod_thresholds.h` | Defines ns:eod_lod (lod thresholds) | `ns:eod_lod` |
| `src/native_effects_imm.cpp` | particles, effect sprites, immediate geometry, sphere-tested immediate geometry, and indexed immediate / cockpit quad (SLUS_209.10), readable C++ replacing the | `f_00363FF8`, `f_00363B98`, `f_003639D0`, `f_00363B68`, `f_00364548` |
| `src/native_fog.cpp` | the game's fog state setters as readable C++ (stage R5, docs/NATIVE_RENDERER.md "Stage R5"), proven against the recompiled originals with EOD_DIFF, feeding the native renderer. | `f_003653F8`, `f_0033ECB8`, `f_00365428`, `f_00365540`, `f_00360E18` |
| `src/native_lod.cpp` | draw distance option and single-car LOD selection as readable C++ (stage R5 Phase A3, P10; docs/NATIVE_RENDERER.md "Stage R5"), proven against the recompiled originals with | `f_00212808` |
| `src/native_material_state.cpp` | Defines f_0035F9A0, f_00361F80, ns:gs (native material state) | `f_0035F9A0`, `f_00361F80`, `ns:gs` |
| `src/native_shadows_flares.cpp` | projected shadows & sun/light flares (SLUS_209.10), readable C++ replacing the recompiled code. Stage R4 Phase A1 of the native renderer; the address, struct, | `f_0034C7D0`, `f_0034C798`, `f_0035D170`, `f_00304D50`, `f_0020F2D8` |
| `src/native_texstate.cpp` | the game's texture LOD and blend state setters as readable C++ (stage R5 Phase A2, docs/NATIVE_RENDERER.md "Stage R5"), proven against the recompiled originals with | `f_003652A8`, `f_003654E0`, `f_00365308`, `f_00365578` |
| `src/native_texture_upload.cpp` | Defines Recipe, RecipeSet, Fence, f_0035FC40 (native texture upload) | `Recipe`, `RecipeSet`, `Fence`, `f_0035FC40`, `f_003896E8` |
| `src/native_world.cpp` | track world renderer, sky and water (SLUS_209.10), readable C++ replacing the recompiled code. Stage R2 of the native renderer; the address / structure / VU1 table is in | `Frame`, `f_00214B68`, `f_00358BD0`, `f_0035DEE0`, `f_0035CBB8` |
| `src/render_queue.cpp` | EE 3D draw queue (SLUS_209.10), readable C++ replacing the recompiled code. See docs/EE_RENDER_SUBMISSION.md for the structures and the evidence. | `DrawRecord`, `OverflowRecord`, `OverflowQueue`, `f_0034CC98`, `f_0034D1F8` |
| `src/render_trace.cpp` | EOD_RENDER_TRACE (diagnostic): runtime evidence for the EE 3D submission path in docs/EE_RENDER_SUBMISSION.md. Queue wrappers call the readable implementations in | `Counts`, `Ctx`, `Sender`, `f_0034C9C0`, `f_0034C930` |
| `src/visual_car_list.cpp` | Defines f_0020F4A0, f_0021C370 (visual car list) | `f_0020F4A0`, `f_0021C370` |

### NASCAR & Custom Mod Content (18 files)

| File | What It Does | Key Symbols / Addresses |
| :--- | :--- | :--- |
| `src/added_car_files.h` | Where files of cars added by mods live, for the menus, the Paint Shop and the Garage. mod_cars.cpp fills these in; | `ns:added_car` |
| `src/arcade_mod_badges.cpp` | SLUS_209.10 display hooks and their inputs are documented in UI_MENU_ENGINE.md. | `Archive`, `Member`, `Profile`, `f_002A8EF0` |
| `src/catalog_cache.h` | Persistent host-side CatalogCache for custom maps (mods/maps/*.eodmap) and custom gametypes (mods/gametypes/*.json). Header-only so both the runtime | `CustomMapEntry`, `CustomGametypeEntry`, `Cache`, `ns:catalog_cache` |
| `src/custom_map_collision.cpp` | Implementation of `custom_map_collision.h`: Defines MapContact, CustomMapCollision, Triangle, Node (custom map collision) | `Visit`, `ns:eod::physics` |
| `src/custom_map_collision.h` | Defines MapContact, CustomMapCollision, Triangle, Node (custom map collision) | `MapContact`, `CustomMapCollision`, `Triangle`, `Node`, `Visit` |
| `src/custom_map_physics.cpp` | Portable mesh contacts at the native wheel sampler and car pose producer. | `BodyBox`, `Chassis`, `f_00212500`, `f_001DE7B0`, `f_00176798` |
| `src/hle_nascar_audio.cpp` | Native NASCAR ESFX multi-gear engine audio & dynamic .gar track-class transmission hooks for SLUS_209.10 (0x23C400, 0x23C8D0, 0x186DC8). | `f_0012E870`, `f_00132638`, `f_00238440`, `f_0023CB10`, `f_0023C400` |
| `src/hle_nascar_audio.h` | Native NASCAR ESFX multi-gear engine audio & dynamic .gar track-class transmission hooks for SLUS_209.10 (0x23C400, 0x23C8D0, 0x186DC8). | `TrackClass`, `GarTransmissionPreset`, `EngineTorqueCurve`, `GearShiftEntry`, `NascarEngineVoiceState` |
| `src/hle_nascar_class.cpp` | Native standalone NASCAR Class 4 & unbounded livery/wheel registry. | `ns:eod::nascar` |
| `src/hle_nascar_class.h` | Native standalone NASCAR Class 4 & unbounded livery/wheel registry. Replaces hardcoded PS2 4-class (0..3), 10-paint-per-chassis, and 8-wheel-class limits. | `VehicleClassDef`, `LiveryPageEntry`, `WheelClassAsset`, `VehicleClassRegistry`, `ns:eod::nascar` |
| `src/hle_nascar_wheels.cpp` | Optional source NASCAR fast wheel geometry resolved via VehicleClassRegistry (cup, truck, modified, dirt, pace + arbitrary custom wheel classes). | `f_001326F8`, `f_0034CEF0`, `f_00220788` |
| `src/mod_cars.cpp` | Implementation of `mod_cars.h`: Cars added by mods: DATA/CAR/&lt;CHASSIS>.CAR bodies the disc does not have plus one DATA/RES/&lt;XX>.RES per mod with their | `f_0012A680`, `f_0012A620`, `f_0012A700`, `f_00112298`, `f_002A7B10` |
| `src/mod_cars.h` | Cars added by mods: DATA/CAR/&lt;CHASSIS>.CAR bodies the disc does not have plus one DATA/RES/&lt;XX>.RES per mod with their | `Car`, `Driver`, `Series`, `ns:mod_cars` |
| `src/mod_tracks.cpp` | Implementation of `mod_tracks.h`: Tracks added by mods: a DATA/TRACKS/&lt;STEM>.TRK whose stem is not one of the disc's tracks and which carries a "mod_track.val" member (an Eve list in the sha | `f_001244A8`, `f_001B1358`, `ns:mod_tracks` |
| `src/mod_tracks.h` | Tracks added by mods: a DATA/TRACKS/&lt;STEM>.TRK whose stem is not one of the disc's tracks and which carries a "mod_track.val" member (an Eve list in the shape of the disc's &lt;track>_eves.val, | `Track`, `ns:mod_tracks` |
| `src/nascar_engine_audio.h` | Source ESFX mixer core. No EE/native hooks are installed by this header. Source SLUS_204.41:1EE9E8 count/stride,1EEEC8 gates/gain,1EF3F8 curve. | `Record`, `Voice`, `AudioRng`, `ns:nascar_audio` |
| `src/workshop_service.cpp` | see workshop_service.h. ifdef EOD_WORKSHOP_CURL elif defined(_WIN32) ifndef NOMINMAX define NOMINMAX endif | `Get`, `Net`, `CurlState`, `Kept`, `Handle` |
| `src/workshop_service.h` | The Workshop's data side: the online catalogue, downloads, installs, automatic updates and pictures. - Two threads of its own (mods, pictures). Every public call is cheap: no network, hashin | `Picture`, `Release`, `Item`, `Shelf`, `Collection` |

### Decompiled SLUS_209.10 Subsystems (`decomp_*`) (34 files)

| File | What It Does | Key Symbols / Addresses |
| :--- | :--- | :--- |
| `src/decomp_asymmetric_events.cpp` | Behaviorally exact C++ decompilation of SLUS_209.10's asymmetric event controllers and remaining BattleMaster lifecycle callees (Wave 3A: w3a-asymmetric-events): | `Frame` |
| `src/decomp_asymmetric_events.h` | Behaviorally exact, portable C++ decompilation of SLUS_209.10's asymmetric event controllers and remaining BattleMaster | `ns:decomp_asymmetric` |
| `src/decomp_battle_ai.cpp` | Behaviorally exact C++ decompilation of SLUS_209.10's Battle Mode spawn/respawn/update pipeline and AICar per-frame update: | `Frame` |
| `src/decomp_battle_ai.h` | Decompiled EE Battle Mode spawn table, respawn pose lookup, SELECT respawn delay gate, initial car grid placement, per-frame | `eod_battle_001671E8()`, `eod_battle_001673B8()`, `eod_battle_00167A88()`, `eod_battle_00167C70()`, `eod_battle_00167D58()` |
| `src/decomp_battle_roster.cpp` | Behaviorally exact C++ decompilation of SLUS_209.10's battle roster, event table loader, kill feed, and scene vehicle/weapon factory: | `Frame` |
| `src/decomp_battle_roster.h` | Behaviorally exact C++ decompilation of SLUS_209.10's battle roster, event table loader, kill feed, and scene vehicle/weapon factory: | `ns:decomp_battle` |
| `src/decomp_career_garage.cpp` | Readable, bit-exact C++ decompilation of SLUS_209.10's Career unlocks, dealership stock, trade-in valuation, garage storage & upgrade | `Frame` |
| `src/decomp_career_garage.h` | Bit-exact C++ decompilation entry points for Task T8: Career Unlocks, Dealership, Extended Garage & Part Upgrades (SLUS_209.10). | `decomp_auto_shop_set_available()`, `decomp_career_check_eve_rank_gate()`, `decomp_career_update_rank_after_eve()`, `decomp_career_calc_depreciation()`, `decomp_career_get_used_value()` |
| `src/decomp_chicken_weapon.cpp` | Behaviorally exact, malleable C++ decompilation of SLUS_209.10's explosive chicken weapon cluster (0x0017DA58..0x0017E968): | `f_0017DA58_orig()`, `f_0017DDB0_orig()`, `f_0017DE30_orig()`, `f_0017DE78_orig()`, `f_0017DFA8_orig()` |
| `src/decomp_chicken_weapon.h` | Native C++ decompilation of SLUS_209.10's explosive chicken weapon subsystem (0x0017DA58..0x0017E968): radial blast shockwave, | `ns:decomp_chicken` |
| `src/decomp_ghost_race.cpp` | ghost race manager (global block at 0x00437DA8) rebuilt as C++. GhostSetupSlots 0x00117CF0(wd, mode_arg), called once by GhostBegin 0x00118348: | `Frame`, `f_00117CF0` |
| `src/decomp_graphics_env.cpp` | Behaviorally exact C++ decompilation of SLUS_209.10's GRAF environment/lighting objects (Cluster A), camera/projection/viewport setup (Cluster B), | `Frame` |
| `src/decomp_graphics_env.h` | Decompiled EE graphics environment, lighting, camera/viewport, and texture-slot distance functions from SLUS_209.10. | `eod_env_0035B3D0()` |
| `src/decomp_hud_audio_cam.cpp` | Bit-exact C++ decompilation of Task T9 functions from SLUS_209.10: 1. 0x00119888 HudDrawLeftRaceRows (left viewport race HUD rows & header cap) | `Frame` |
| `src/decomp_hud_audio_cam.h` | Bit-exact C++ decompilation of SLUS_209.10 HUD rows, modal menu runner, camera director update, engine audio loader/mixer, and | `eod_hud_00119888()`, `eod_hud_00119F40()`, `eod_menu_00270C10()`, `eod_cam_001C31A0()`, `eod_audio_0023C400()` |
| `src/decomp_mmo_broadphase_scol.cpp` | Behaviorally exact C++ decompilation of SLUS_209.10's MMO spatial broadphase, SCOL static/dynamic terrain sampling, | `Frame` |
| `src/decomp_mmo_broadphase_scol.h` | Behaviorally exact C++ decompilation of SLUS_209.10's spatial broadphase, SCOL static/dynamic ground sampling, | `f_001D57A8()`, `f_001ADDD0()`, `f_001BF3F8()`, `f_001BEF40()`, `f_001BFA30()` |
| `src/decomp_mmo_entity_physics.cpp` | Behaviorally exact, portable C++ decompilation of 5 tightly coupled hot physics/collider/rigid-body callees dispatched inside DynamicEntitiesPhysicsStep (0x00177CA0) from SLUS_209.10: | `Frame` |
| `src/decomp_mmo_entity_physics.h` | Behaviorally exact, portable C++ decompilation of 5 hot physics/collider/rigid-body callees of DynamicEntitiesPhysicsStep | `f_0019C110()`, `f_001A12D8()`, `f_0019C288()`, `f_0019A030()`, `f_0017B708()` |
| `src/decomp_mmo_sim.cpp` | Behaviorally exact C++ decompilation of SLUS_209.10's authoritative simulation core inside WorldStepTick (0x00177718): | `Frame` |
| `src/decomp_mmo_sim.h` | Behaviorally exact C++ decompilation of SLUS_209.10's authoritative simulation core inside WorldStepTick (0x00177718) — the pure | `f_001779C0()`, `f_00177B40()`, `f_00177CA0()`, `f_00178258()`, `f_001792E8()` |
| `src/decomp_online_sim.cpp` | Behaviorally exact C++ decompilation of SLUS_209.10's online simulation tick, active driver switcher, 6-byte human input replay recorder, | `Frame` |
| `src/decomp_online_sim.h` | Decompiled EE online simulation-step, active driver switch, 6-byte human input replay recorder, and DetentionMaster participant setup functions | `eod_online_sim_00177718()`, `eod_online_sim_00190A38()`, `eod_online_sim_00191548()`, `eod_online_sim_00165E10()` |
| `src/decomp_physics_collision.cpp` | Behaviorally exact C++ decompilation of SLUS_209.10's vehicle recovery countdown, timed-damage feat / race director | `Frame` |
| `src/decomp_physics_collision.h` | Decompiled EE out-of-bounds recovery countdown, timed-damage feat / race director update, wheel ground query, and vehicle | `eod_physics_001B8370()`, `eod_physics_001B5840()`, `eod_physics_00212500()`, `eod_physics_001DE7B0()` |
| `src/decomp_race_lifecycle.cpp` | Behaviorally exact C++ decompilation of SLUS_209.10's race-start phase/clock, countdown mode query, RNG seeding, crash-orbit pause, | `Frame` |
| `src/decomp_race_lifecycle.h` | Decompiled EE race lifecycle, countdown, RNG seeding, crash-orbit pause, and Eve event-completion functions from SLUS_209.10. | `eod_race_00176698()`, `eod_race_00176798()`, `eod_race_00176918()`, `eod_race_001D3FB8()`, `eod_race_00120FB8()` |
| `src/decomp_race_trailer_chain.cpp` | Bit-exact, portable C++ decompilation of: Group A: RaceMaster / FootballMaster (Red Rover) / DemoDerbyMaster (0x0013F3F0..0x00141B08) | `Frame` |
| `src/decomp_race_trailer_chain.h` | Decompiled RaceMaster (FootballMaster / DemoDerbyMaster), TrailerMaster, Chain Race & Trailer Spring-Damper Tether, Hitch Detach/Reglue, and | `ns:eod::race_trailer_chain` |
| `src/decomp_session_eve.cpp` | Bit-exact C++ decompilation of SLUS_209.10's RaceDay/Contest/Event setup, Single-player & Head-to-Head split-screen flow, | `Frame`, `HudPlayerSetupRas` |
| `src/decomp_session_eve.h` | Session / Eve lifecycle, 2P split-screen entry, 7-unique-chassis cap, heavy-hit slow-mo/pause audit, and exact menu entry-point ABI documentation | `eod_eve_0011F640()`, `eod_eve_00114860()`, `eod_eve_00120650()`, `eod_eve_00120BE8()`, `eod_eve_002A2C98()` |
| `src/decomp_vehicle_control.cpp` | readable, bit-exact C++ replacements for vehicle control, scalar damage, human driver update (turbo boost & weapon trigger), and car-to-car | `Frame` |
| `src/decomp_vehicle_interactions.cpp` | Behaviorally exact, portable C++ decompilation of 8 SLUS_209.10 vehicle interaction, dent/panel commit, damage snapshot, smoke update, and contest credit/impairment functions: | `Frame`, `f_00189D08`, `f_0018C148`, `f_0018C6B8`, `f_0018D878` |
| `src/decomp_vehicle_interactions.h` | Behaviorally exact, portable C++ decompilation of SLUS_209.10 vehicle interaction, deformation, visual damage/smoke, and contest credit/impairment functions (Wave 3A FR-INT-1): | `LiveTraitOverrides`, `RuntimeCallbacks`, `ns:vehicle_interactions` |

### MMO Scaling, Physics & Runtime Patches (9 files)

| File | What It Does | Key Symbols / Addresses |
| :--- | :--- | :--- |
| `src/game_patches.cpp` | values the port keeps in game memory every vblank. Widescreen: the game has its own display modes (its "display_type" | `Poke`, `f_0034D328`, `f_00165E10`, `f_0018AFE0`, `f_0018AD20` |
| `src/game_patches.h` | Defines Config (game patches) | `Config` |
| `src/guest_pool.cpp` | Native fixed-element pools (SLUS_209.10 0x12F690 init, 0x12FBE0 alloc, 0x12FBC0 free, 0x12FB58 reset, 0x12F718 destroy) as readable C++, without their capacity cap: an empty pool grows by an | `f_0012FBE0`, `f_0012FB58`, `f_0012F718`, `f_0012F690` |
| `src/hle_heapcheck.cpp` | developer heap checker for the game's own stack allocator (MemAlloc 0x12DDB8 / MemFree 0x12DB78, pool 0x3CC438). Off unless EOD_HEAP_CHECK is set. | `Site`, `f_0012DDB8`, `f_0012DB78`, `f_0020D220` |
| `src/hle_log.cpp` | hooks that mirror the game's debug output to the log. printf(fmt, ...) | `f_003A60E0()`, `f_00331E48()`, `f_00331DF0()` |
| `src/hle_recovery.cpp` | SLUS-209.10: preserve native recovery detection and SELECT eligibility while disabling only the countdown's automatic relocation for local human cars. | `f_001B8370` |
| `src/mmo_entity_pools.cpp` | Portable host-backed lifted storage & safe bounds for SLUS_209.10's entity, broadphase spatial-hash, and participant-slot ceilings. | `Frame` |
| `src/mmo_entity_pools.h` | Portable host-backed lifted storage & safe bounds for SLUS_209.10's entity, broadphase spatial-hash, and participant-slot ceilings: | `PoolStats`, `ns:mmo_pools` |
| `src/vehicle_dynamics.cpp` | Native eight-substep vehicle dynamics used by the EE producer at 0x1DE7B0. Data layout comes from the three contiguous uploads at 0x1DE8D8..0x1DEA10. | `RigidBody`, `WheelSet`, `Tuning`, `Records`, `Vec` |

### MCP QA, Live Link, Telemetry & UI Core (18 files)

| File | What It Does | Key Symbols / Addresses |
| :--- | :--- | :--- |
| `src/agent_bad_line.cpp` | a bad connection for online tests on one computer: stands between the games and the private relay, keeps every packet for a while, loses some and holds the rest back now and then. A process | `Player`, `Packet`, `ns:agent_online_qa` |
| `src/agent_mcp.cpp` | MCP server for agents testing the game (registered in .mcp.json). This process never becomes the game. game_launch starts a second copy of this executable as an | `Session` |
| `src/agent_mcp.h` | the game's own MCP server, so an agent can play and inspect a real running game. | `ns:agent_mcp` |
| `src/agent_online_qa.cpp` | see agent_online_qa.h. The race is set up and watched as a player would; every judgement is made from what each game shows on its own computer, so a fault only one player sees is found. | `Limits`, `Row`, `Sample`, `Car`, `Player` |
| `src/agent_online_qa.h` | online racing QA for the game MCP (src/agent_mcp.cpp): one call plays a whole online race between games on this computer, over a chosen connection, and says what a player would have seen go | `Line`, `Host`, `ns:agent_online_qa` |
| `src/crash_report_server.h` | The crash server's address and PUBLIC key. Only a key made to be public (sb_publishable_...) may ever stand here: | `ns:crash_reports` |
| `src/crash_report_text.cpp` | the parts of crash_report_upload.h that only read text and files. | `ns:crash_reports` |
| `src/crash_report_upload.cpp` | see crash_report_upload.h. Files in the crash folder: session_&lt;pid>.json (this run; left behind when it does not end well), session_&lt;pid>.jpg | `State`, `ns:crash_reports` |
| `src/crash_report_upload.h` | crash reports to the project's own server. The crashed process never sends: it leaves its crash files (runtime/core/crash_handler.cpp) and a session note; the next start turns both into one | `ns:crash_reports` |
| `src/live_link.cpp` | Localhost length-prefixed JSON-over-TCP Live Link server for PIE. Protocol: [uint32_t LE payload_len][UTF-8 JSON], bound strictly to 127.0.0.1:EOD_LIVE_PORT. | `close_sock()`, `sock_would_block()`, `close_sock()`, `sock_would_block()`, `valid_ram()` |
| `src/live_link.h` | Defines GuestOps, PaintBridgeOps, InspectBridgeOps, UiWidgetNode (live link) | `GuestOps`, `PaintBridgeOps`, `InspectBridgeOps`, `UiWidgetNode`, `WorldStateSnapshot` |
| `src/play_stats.cpp` | see play_stats.h. The file, the row that leaves, and the fixed words in it. | `ns:play_stats` |
| `src/play_stats.h` | play statistics, only after the player said yes (Config::play_stats). One row per player and day: counts under short keys such as "track:Anoka", never a name, chat, code, address, path or ti | `Book`, `Day`, `ns:play_stats` |
| `src/play_stats_watch.cpp` | what play_stats.h counts: looks at the game every two seconds, and takes count() calls. | `Race`, `Watch`, `Net`, `Seen`, `ns:play_stats` |
| `src/ui_menu_engine.cpp` | Implementation of Modernized UI & Menu Engine for eod-recomp | `ns:ui_engine` |
| `src/ui_menu_engine.h` | Modernized UI & Menu Engine for Test Drive: Eve of Destruction (eod-recomp) Reverse engineered from SLUS_209.10: | `PS2Widget`, `PS2MenuItem`, `PS2DialogWindow`, `VehicleClass`, `Drivetrain` |
| `src/ui_mode_huds.cpp` | Implementation of `ui_mode_huds.h`: Wave 3 Phase 2 (RT-14, RT-15, RT-16, RT-19): Pure C++17 Mode HUDs (Battle Royale, Infection, Fiesta 30s countdown, CTF, Derby, | `ns:eod::ui_huds` |
| `src/ui_mode_huds.h` | Wave 3 Phase 2 (RT-14, RT-15, RT-16, RT-19): Pure C++17 Mode HUDs (Battle Royale, Infection, Fiesta 30s countdown, CTF, Derby, | `ModeHudBanner`, `PresetEditorController`, `ns:eod::ui_huds` |

### Additional `src/` Modules (4 files)

| File | What It Does | Key Symbols |
| :--- | :--- | :--- |
| `src/movie_bits.cpp` | ifdef EOD_MOVIE_BITS_TEST | `refill_after_interrupt()`, `movie_bits_advance_fast()` |
| `src/movie_bits.h` | Exact guest-state fast path for the movie player's bit-buffer consumer. False leaves all state untouched, so the generated function can run instead. | `movie_bits_advance_fast()` |
| `src/watch_camera.cpp` | see watch_camera.h | `View`, `ns:watch_camera` |
| `src/watch_camera.h` | the camera of somebody who watches an online race: a late arrival, or a driver who is home or out. Follow cameras are the race's own views (0x3C411C); the free one is flown by hand (hle_came | `Move`, `ns:watch_camera` |
