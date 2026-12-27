---
id: "07-online-joint-play-and-streaming"
title: "Online Multiplayer, Joint Play & Live Mod/Skin Streaming"
sidebar_position: 7
description: "Complete architecture of `eod-recomp`'s online multiplayer stack\u2014covering the non-overlapping UDP wire protocol (`v28` + Wave 3 `v3` + Livery `0x60..0x67`), NAT punch & Sydney Oracle relay, host migration, **Joint Play ("
tags: ["authored-code-verified", "systems"]
---

# Online Multiplayer, Joint Play & Live Mod/Skin Streaming

> **What this page is:** Complete architecture of `eod-recomp`'s online multiplayer stack—covering the non-overlapping UDP wire protocol (`v28` + Wave 3 `v3` + Livery `0x60..0x67`), NAT punch & Sydney Oracle relay, host migration, **Joint Play (2P split-screen online)**, hybrid GitHub/P2P mod streaming, custom QOI-style online skin streaming, and 48 kHz Opus voice chat.
> **Applies to:** `eod-recomp` (`main`).
> **Primary source files:** `src/netplay_{wire,protocol,protocol_v3,online_wire,session,relay,referee,eve,puppet,voice,mod_stream,map_transfer,livery,design_offer}.{h,cpp}`, `src/paint_network_raster.h`, `src/join_link.{h,cpp}`.
> **Prerequisites:** [Gameplay Modes, Battle AI & Career](06-gameplay-ai-modes-and-career.md).

## 1. Connection & Session Sequence

```text
  Host (Slot 0)                  Oracle UDP Relay (:27016)              Guest (1P or 2P Split-Screen)
       |                                    |                                         |
       |-- Register Garage Code ----------->|                                         |
       |-- Share https://.../join/#CODE ----|---------------------------------------->| (Discord/chat link)
       |                                    |<-- Lookup CODE + STUN/NAT-PMP/Punch ----|
       |<========== Direct UDP P2P (preferred) OR Relay Fallback (:27016) ===========>|
       |-- K_WELCOME + K_LOBBY + K_MOD_MANIFEST (0x40) ------------------------------>|
       |                                    |        [Guest checks local mod Library] |
       |                                    |        [Missing? GitHub Release (6s)    |
       |                                    |         -> else K_MOD_REQUEST (0x42)]   |
       |<-- K_SPLIT_JOIN_P2 (0x55) [optional couch Player 2 joins same lobby] --------|
       |<== Livery kOffer (0x60) / kRequest (0x61) / kChunkMessage (0x62) ===========>|
       |-- K_START -> K_GRID -> K_GO ------------------------------------------------>|
       |<== 32B K_SNAP + K_IMPACT_BILATERAL + K_REFEREE + K_VOICE (48kHz Opus) ======>|
       |-- K_STANDINGS + K_EVENT_RESULTS + K_EVENING / K_VOTE ----------------------->|
```

## 2. Wire Protocol Dictionary (Zero Raw Host Structs, Strict 1200 B MTU)

Outer datagram (`src/netplay_wire.h`): `magic = 0x7D3E` (`u16`), `kind` (`u8`), `from` (`u8`), big-endian integers only, `kMaxDatagramBytes = 1200`. Three strictly non-overlapping opcode ranges:

| Range | Header | Opcodes & Responsibilities |
| :--- | :--- | :--- |
| **`0x01..0x2F`** (`kProtocol = 28`) | `src/netplay_wire.h` | `K_JOIN`, `K_WELCOME`, `K_REFUSE`, `K_HEARTBEAT`, `K_LOBBY`, `K_START`, `K_TRACK`, `K_ROSTER`, `K_GO`, `K_END`, `K_LEAVE`, `K_SNAP` (32 B distance-budgeted car records), `K_BEACON`, `K_KICK`, `K_PUNCH`, `K_PROBE`/`REPLY`, `K_VOICE`, `K_GRID`/`ACK`, `K_FINISH_STATE`, `K_EVENT_RESULTS`, `K_IMPACT_STATE`, `K_BATTLE_STATE`/`RESPAWN`, `K_DAMAGE_DETAIL`/`ACK`, `K_CHICKEN`/`ACK`, `K_MUTATOR_*`, `K_SUCCESSION`, `K_CHAT`, `K_STANDINGS`, `K_REFEREE` (page 255 = Soccer ball), `K_TOWED`, `K_EVENING`, `K_VOTE`, `K_LIVE` |
| **`0x40..0x5B`** (Wave 3 `v3`, 28 opcodes) | `src/netplay_protocol_v3.h` | **Mod/Preset (`0x40..0x47`):** `K_MOD_MANIFEST`, `K_MOD_OFFER`, `K_MOD_REQUEST`, `K_MOD_CHUNK`, `K_MOD_STATUS`, `K_PRESET_SYNC`/`ACK`, `K_CONTENT_FALLBACK` · **Combat (`0x48..0x4C`):** `K_IMPACT_BILATERAL`, `K_DAMAGE_SYNC`, `K_KILL_CREDIT`, `K_CHICKEN_RECONCILE`, `K_CAR_SWAP_SYNC` · **Modes (`0x4D..0x53`):** `K_TRAILER_STATE`, `K_CHAIN_STATE`, `K_ROLE_ASSIGN`, `K_MODE_OBJECTIVE`, `K_RACE_PROGRESS`, `K_FIESTA_MODIFIER`, `K_LIVE_TRAITS` · **Lobby/Joint Play (`0x54..0x5B`):** `K_LOBBY_V3`, `K_SPLIT_JOIN_P2`, `K_SPLIT_JOIN_P2_ACK`, `K_EVENT_PHASE`/`ACK`, `K_SCOREBOARD_V3`, `K_SPECTATE_SYNC`, `K_SESSION_ABORT` |
| **`0x60..0x67`** (Skins & Designs) | `src/netplay_livery.h`, `src/netplay_design_offer.h` | **Live Baked Skins (`0x60..0x62`):** `kOffer`, `kRequest`, `kChunkMessage` · **Peer-to-Peer Design Gifting (`0x63..0x67`):** `kRequest`, `kDelivery`, `kPackageRequest`, `kPackageChunk`, `kPackageDone` |

## 3. Joint Play (2P Split-Screen Online Together)

- A guest playing couch 2P split-screen registers Player 2 into the active online room using `SplitJoinP2Packet` (`K_SPLIT_JOIN_P2 = 0x55`, ABI-locked at `sizeof == 28`, `p2_car_id` at `+4`, `p2_name` at `+8`).
- `K_SNAP` (`kProtocol >= 26`) carries **two authoritative local human car records per split-screen guest** over the single UDP socket, sharing one lobby voice/chat stream and mod/skin cache while maintaining separate HUD viewports, puppet exclusions (`netplay_puppet.h`), inputs, and result rows.

## 4. Hybrid Mod Streaming (Workshop First → P2P / Relay Fallback)

1. Host announces up to `16` required session assets (`K_MOD_MANIFEST = 0x40`: `Map`, `Car`, `Gametype`, `Preset`, `ModPackage`) by 64-char SHA-256.
2. Guests skip any asset already verified in `eod::mods::Library` (`.ok` SHA-256 match).
3. Missing Workshop mods first fetch from `catsandsoup/eod-mods` HTTPS mirrors (Releases → Pages → Raw). If no bytes arrive within `kFetchPatienceUs = 6 s`, or for local unpublished mods, the guest switches to host streaming (`K_MOD_REQUEST` / `K_MOD_CHUNK`: `1024 B` chunks, `32`-chunk window, `4` windows in flight, `150 ms` re-request, `15 s` stall timeout).
4. **Hard transport caps (`src/netplay_map_transfer.h`):** `16 MiB` over the Sydney Oracle UDP relay (`relay_transfer_limit`); `64 MiB` over direct P2P/LAN (`direct_transfer_limit`). Corrupt/missing content degrades safely via `K_CONTENT_FALLBACK = 0x47`.

## 5. Online Skin / Livery Streaming (`paint_network_raster.h` & `netplay_livery.h`)

Players see every rival's custom Paint Shop car in both the lobby and the race—**without ever transmitting editable layers, source PNGs, or local paths**:

- **Custom QOI-style lossless RGBA codec (`src/paint_network_raster.h`):** Up to `8192×8192` (auto-downscaled if needed to fit `16 MiB` relay / `64 MiB` direct budget), 4-byte material finish + 1-byte codec tag (`1` = compressed, `0` = raw fallback), using 1-byte tags: `0..63` color hash cache `(3r+5g+7b+11a)&63`, `64..127` 2-bit RGB delta, `128..191` run-length repeat (1–64 px), `192` RGB literal, `193` RGBA literal.
- **Windowed transfer (`src/netplay_livery.h`):** `1024 B` chunks, `8`-chunk bitmask window, `250 ms` retry, strict room budgets (`256 MiB` encoded / `1 GiB` decoded). Verified skins bind directly to the rival's slot via `InstanceAppearances::set(owner, livery_id)`.
- **Explicit design gifting (`src/netplay_design_offer.h`):** Separate `0x63..0x67` flow lets players explicitly send editable `.eodlivery` packages (up to `64 MiB`) or gallery revision IDs with full SHA-256 verification before import.

## 6. Voice Chat & Host Resilience

- **Opus Voice (`src/netplay_voice.h`):** 48 kHz (`960` samples = `20 ms` wall cadence), up to `400 B` payload + `19 B` header, supports `128` peers through a `16`-decoder pool, `16`-frame jitter buffer (`3` startup frames), packet-loss concealment, per-peer mute/deafen, and `StereoMixer` auto-ducking.
- **Host Migration & Referee:** `K_SUCCESSION` hands host authority to a surviving peer mid-Eve with full points intact; `netplay_referee::Follower` (`kKept = 64`, `kWindow = 30`, `kPatience = 12`) heals state drift without snapping jittery clients.

## Next Steps

- **Continue Track 3 →** [Unified Play Hub & 3D Paint Shop](08-unified-ui-and-paint-shop.md)
- **How the Oracle Relay, GitHub Mirrors & Join Links are deployed →** [Infrastructure & Self-Hosting Guide](../02-guides/06-infrastructure-and-self-hosting.md)
- **Exact `.eodmod` & `paint_network_raster` byte formats →** [Mods, Liveries & Saves Format](../04-formats/08-mods-liveries-and-saves.md)
