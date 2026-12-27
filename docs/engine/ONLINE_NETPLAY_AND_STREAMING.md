---
id: "ONLINE_NETPLAY_AND_STREAMING"
title: "Online Multiplayer, Mod Streaming, Online Skin Streaming & Joint Play"
tags: ["code-verified-architecture", "engine", "online-multiplayer"]
---

# Online Multiplayer, Mod Streaming, Online Skin Streaming & Joint Play

Complete wire-level and architectural specification of `eod-recomp`'s online multiplayer stack: UDP transport (`kProtocol = 28` + Wave 3 `v3` opcodes), Garage Code relay & NAT traversal, Joint Play (2P split-screen online), Opus voice chat, hybrid P2P/HTTP mod streaming, and online Paint Shop skin/livery streaming.

## 1. Transport, Garage Codes, NAT Traversal & Invite Links

- **Outer UDP Framing (`src/netplay_wire.h`):**
  - Magic `0x7D3E`, protocol version `kProtocol = 28`, big-endian serialization only (zero raw host structs on the wire), strict `1200`-byte MTU cap (`kMaxDatagramBytes = 1200`, 4-byte outer header: `magic u16 + kind u8 + from u8`).
  - Large state packets (`K_GRID`, `K_BATTLE_STATE`, `K_EVENT_RESULTS`, `K_LOBBY`) automatically chunk within the 1200-byte MTU (`kMaxGridCarsPerPacket = 18`, `kMaxResultRowsPerPacket = 28`, `kMaxLobbyPlayersPerPacket = 11`).
- **Internet Discovery & NAT Punch (`src/netplay_online_wire.h`, `src/netplay_online.{h,cpp}`, `tools/relay/`):**
  - Pure header-only codecs (unit-tested in `tests/netplay_online_test.cpp`) for **Garage Codes**, SHA-1 rendezvous hashes, **STUN**, **BitTorrent UDP tracker (BEP 15)**, **NAT-PMP / PCP**, and **UPnP IGD**.
  - Falls back seamlessly to the standalone C++ **Garage Code UDP Relay** (`tools/relay/main.cpp`, `relay_core.h`, `eod-garage-relay.service`) when symmetric NAT blocks direct punch.
- **Clickable Discord / Chat Join Links (`src/join_link.{h,cpp}`, `tools/join_page/index.html`):**
  - Shared as `https://catsandsoup.github.io/eod-mods/join/#CODE`, whose landing button launches `eod://join/CODE`.
  - Registered via URI handler on Windows (`join_link::register_program()`, with single-instance handoff `join_link::hand_over`) and via `Info.plist` URL scheme on macOS.
- **Host Authority, Succession & Referee (`src/netplay_referee.{h,cpp}`, `src/netplay_session.{h,cpp}`, `src/netplay_eve.{h,cpp}`):**
  - Host drives authoritative standings (`K_STANDINGS`), multi-event **Online Eves** with voting (`K_EVENING`, `K_VOTE`), towed trailer chains (`K_TOWED`), and referee memory-word reconciliation (`K_REFEREE`, `kKept = 64`, `kWindow = 30`, `kPatience = 12`, with special page `255` syncing Soccer's ball pose/velocity/spin).
  - If the host disconnects mid-Eve or mid-race, `K_SUCCESSION` migrates host ownership to another player with full standings and Eve points preserved.
  - Late arrivals and wrecked/finished players spectate live (`K_LIVE`, `K_SPECTATE_SYNC`) with free/chase camera cycling before joining the next event.

## 2. Complete Wire Opcode Dictionary (Non-Overlapping Ranges)

### Range A: Base State-Sync Protocol (`src/netplay_wire.h`, `0x01..0x2F`)

| Opcode(s) | Purpose |
| :--- | :--- |
| `K_JOIN`, `K_WELCOME`, `K_REFUSE`, `K_HEARTBEAT`, `K_LOBBY`, `K_START`, `K_TRACK`, `K_ROSTER`, `K_GO`, `K_END`, `K_LEAVE`, `K_KICK` | Session handshake, lobby state, track/roster lock, race start/end lifecycle |
| `K_SNAP`, `K_GRID`, `K_GRID_ACK` | 32-byte distance- & budget-prioritized car snapshots (disposable) + event-scoped initial grid lock |
| `K_BEACON`, `K_PUNCH`, `K_PROBE`, `K_PROBE_REPLY` | LAN discovery, UDP NAT hole-punching, friend-presence probes |
| `K_VOICE` | 48 kHz Opus voice frame (`netplay::voice::Packet`, 19-byte header + up to 400-byte payload) |
| `K_FINISH_STATE`, `K_FINISH_COUNTDOWN`, `K_EVENT_RESULTS`, `K_RESULT_CLOCK`, `K_STANDINGS` | Authoritative finish detection, result rows (laps & times), and live race order |
| `K_IMPACT_STATE`, `K_DAMAGE_DETAIL`, `K_DAMAGE_DETAIL_ACK` | Post-contact rigid-body state and acknowledged detailed bone/panel damage feedback |
| `K_BATTLE_STATE`, `K_BATTLE_RESPAWN`, `K_CHICKEN`, `K_CHICKEN_ACK` | Battle mode scores/respawns and ordered, acknowledged explosive chicken shot stream |
| `K_MAP_REQUEST`, `K_MAP_CHUNK` | Legacy map chunk transfer |
| `K_MUTATOR_CONFIG/ACK`, `K_MUTATOR_ROUND/ACK`, `K_MUTATOR_TRIGGER` | Synced Mutator Engine presets (Tips, Infection, DestructionWare, Fiesta Roulette) |
| `K_SUCCESSION`, `K_CHAT`, `K_REFEREE`, `K_TOWED`, `K_EVENING`, `K_VOTE`, `K_LIVE` | Host migration, triple-sent deduplicated chat, referee sync, towed trailers, Online Eve series & voting, lobby live spectator feed |

### Range B: Wave 3 Frozen Protocol (`src/netplay_protocol_v3.h`, `0x40..0x5B`, 28 opcodes)

| Range | Opcodes | Subsystem |
| :--- | :--- | :--- |
| `0x40..0x47` | `K_MOD_MANIFEST`, `K_MOD_OFFER`, `K_MOD_REQUEST`, `K_MOD_CHUNK`, `K_MOD_STATUS`, `K_PRESET_SYNC`, `K_PRESET_ACK`, `K_CONTENT_FALLBACK` | Multi-kind mod & custom preset streaming with selective retransmit and crash-proof fallback |
| `0x48..0x4C` | `K_IMPACT_BILATERAL`, `K_DAMAGE_SYNC`, `K_KILL_CREDIT`, `K_CHICKEN_RECONCILE`, `K_CAR_SWAP_SYNC` | Bilateral impact impulses, bone dent deltas (up to 64), kill credits, chicken reconciliation, car swaps |
| `0x4D..0x53` | `K_TRAILER_STATE`, `K_CHAIN_STATE`, `K_ROLE_ASSIGN`, `K_MODE_OBJECTIVE`, `K_RACE_PROGRESS`, `K_FIESTA_MODIFIER`, `K_LIVE_TRAITS` | Trailer/chain spring tethers, asymmetric roles (Gauntlet/Detention/Capture/Wrangle), Fiesta modifiers |
| `0x54..0x5B` | `K_LOBBY_V3`, `K_SPLIT_JOIN_P2`, `K_SPLIT_JOIN_P2_ACK`, `K_EVENT_PHASE`, `K_EVENT_PHASE_ACK`, `K_SCOREBOARD_V3`, `K_SPECTATE_SYNC`, `K_SESSION_ABORT` | v3 lobby, **Joint Play (2P split-screen online)**, lockstep event phases, scoreboard, spectate, clean abort |

### Range C: Online Skin / Livery & Design Package Streaming (`0x60..0x67`)

| Range | Opcodes | Header | Subsystem |
| :--- | :--- | :--- | :--- |
| `0x60..0x62` | `kOffer`, `kRequest`, `kChunkMessage` | `src/netplay_livery.h` | Live room baked-RGBA car skin streaming (seen in lobby & on track by all peers) |
| `0x63..0x67` | `kRequest`, `kDelivery`, `kPackageRequest`, `kPackageChunk`, `kPackageDone` | `src/netplay_design_offer.h` | Explicit peer-to-peer Paint Shop `.eodlivery` design gifting / gallery revision sharing |

## 3. Joint Play (Split-Screen + Online Multiplayer Together)

- **Protocol (`K_SPLIT_JOIN_P2 = 0x55`, `K_SPLIT_JOIN_P2_ACK = 0x56`, `src/netplay_protocol_v3.h`):**
  - A local console/PC guest running 2P split-screen joins an online lobby and registers a second local driver via `SplitJoinP2Packet` (28 bytes, `static_assert` ABI-locked: `p2_car_id` at offset `4`, `p2_name` at offset `8`).
  - `netplay_wire.h` (`kProtocol = 26+`) supports **two active human car records per split-screen guest** inside the 32-byte distance-budgeted `K_SNAP` snapshots.
  - Both local players share the guest's single network connection, lobby voice/chat session, and synced mod/skin cache, while maintaining independent local puppet exclusions (`netplay_puppet.h`), inputs, HUD viewports, and race standings (`K_STANDINGS` / `K_EVENT_RESULTS`).
  - Split-screen Dare wins also credit all participating couch players simultaneously (`dist/release-v1.2.md`).

## 4. Hybrid Mod & Map Streaming (`src/netplay_mod_stream.{h,cpp}`, `netplay_map_transfer.h`)

When a host selects custom tracks, cars, gametypes, presets, or `.eodmod` packages (`TransferKind`: `Map=1`, `Car=2`, `Gametype=3`, `Preset=4`, `ModPackage=5`), guests automatically acquire missing assets before race start:

1. **Manifest Broadcast (`K_MOD_MANIFEST = 0x40`):** Host announces up to `kMaxSessionAssets = 16` required assets by 64-char SHA-256 hash, size, and `TransferKind`.
2. **Local Library Check (`PackageStore::has` / `eod::mods::Library`):** Guests check `library/<id>/<version>.ok` by exact SHA-256. Already-installed assets require zero download.
3. **Hybrid HTTP Mirror First → P2P / Relay Fallback:**
   - Published Workshop mods first attempt fast content-addressed HTTPS download from the `catsandsoup/eod-mods` mirrors (`eod-mods` releases / GitHub Pages / raw).
   - If the mod host returns no data within `kFetchPatienceUs = 6 s`, or for unpublished local mods, the guest falls back to direct chunk streaming from the lobby host (`K_MOD_REQUEST = 0x42`, `K_MOD_CHUNK = 0x43`).
4. **Windowed Selective Retransmit & Transport Caps (`netplay_map_transfer.h`):**
   - `chunk_bytes = 1024`, `window_chunks = 32`, `window_blocks = 4` windows in flight, `kDefaultRequestPeriodUs = 150 ms`, `kDefaultStallTimeoutUs = 15 s`.
   - Transport caps prevent relay saturation: **`16 MiB`** over UDP relay (`relay_transfer_limit`), **`64 MiB`** over direct P2P/LAN (`direct_transfer_limit`).
5. **Verification & Clash-Safe Install:**
   - Complete payloads are SHA-256 verified and validated (`MapValidatorFn` or `eod::mods::extract_package`) in `.mod_staging/` before atomic `.ok` commit; corrupt/missing assets trigger `K_CONTENT_FALLBACK = 0x47` (plain-English skip/fallback without crashing the lobby).
   - Background `eod::mods::Worker` (`runtime/mods/mod_worker.h`) persists queued installs in `queue.json` with exponential backoff (`1, 2, 4, 8, 16 s` + jitter, up to 5 attempts) for transient I/O locks.

## 5. Online Skin / Livery Streaming (`netplay_livery.h`, `paint_network_raster.h`, `netplay_design_offer.h`)

Every player's custom Paint Shop livery is automatically visible to every other player in the lobby and on the track—**without ever sending editable layers, source PNGs, or local file paths**:

1. **Baking & Custom Lossless Compression (`src/paint_network_raster.h`):**
   - The sender bakes the car's Paint Shop layers into a flat RGBA texture (up to `dimension_limit = 8192`, auto-downscaled if needed to fit the transport budget: `16 MiB` relay / `64 MiB` direct P2P).
   - Prefixed by 4 material-finish bytes + 1 codec tag (`header_bytes = 5`):
     - `codec = 1`: Custom QOI-style lossless pixel stream using 1-byte opcodes: `0..63` = 64-slot running color cache (`(3r + 5g + 7b + 11a) & 63`), `64..127` = 2-bit/channel RGB delta, `128..191` = run-length repeat (`1..64` pixels), `192` = RGB literal, `193` = RGBA literal.
     - `codec = 0`: Raw RGBA fallback if the compressed stream doesn't shrink.
   - `paint_network_raster::decode(bytes, w, h, nullptr)` validates an entire compressed stream in-place without allocating decoded pixels.
2. **Offer & Windowed Streaming (`src/netplay_livery.h`):**
   - Sender computes a binding SHA-256 digest over `(vehicle, layout_hash, width, height, source_width, source_height, size, encoded_bytes)` and broadcasts `kOffer = 0x60`.
   - Peers missing that hash request missing chunks in 8-chunk bitmask windows (`kRequest = 0x61`, `kWindow = 8`, `kChunk = 1024 B`, `kRetry = 250 ms`), receiving `kChunkMessage = 0x62`.
   - Room memory budgets are strictly bounded (`kRoomEncodedBudget = 256 MiB`, `kRoomDecodedBudget = 1 GiB`). Once verified, the decoded RGBA uploads to a Plume texture and binds to the peer's vehicle slot via `InstanceAppearances::set(owner, livery_id)`.
3. **Explicit Design Package Sharing (`src/netplay_design_offer.h`):**
   - Separate from live skin display, players can explicitly gift editable `.eodlivery` packages or gallery revisions (`kRequest = 0x63`..`kPackageDone = 0x67`, up to `64 MiB`, `1024 B` chunks, 8-chunk window, 10-minute transfer lifetime, 16-item inbox cap). The receiver validates the full SHA-256 revision before importing into their Paint Library or fetching from `tools/native_gallery/`.

## 6. Voice Chat (`src/netplay_voice.h`, `src/audio_lobby_mix.{h,cpp}`)

- **Codec & Framing:** 48 kHz (`FrameSamples = 960`, 20 ms cadence independent of simulation ticks), Opus payloads up to `400 B` + `19 B` header (`MaxPacketBytes = 419 B`).
- **Scaling & Mixing:** Supports up to `MaxPeers = 128` (`kMaxCars`) via a `16`-slot active `DecoderPoolSize`, 16-frame jitter buffer (`StartupFrames = 3`), packet-loss concealment (`Playback::Concealed`), per-peer mute/deafen, and `StereoMixer` auto-ducking of game audio while teammates speak.
