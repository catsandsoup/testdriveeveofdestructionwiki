---
id: "GAMEPLAY_MODES_AND_SERVICES"
title: "Custom Party Modes, Restored Dares & Community Backend Services"
tags: ["engine", "extracted-from-code", "modes-and-services"]
---

# Custom Party Modes, Restored Dares & Community Backend Services

Technical reference for the built-in Mutator Engine gametypes, restored disc Dares & cut events, and the self-hostable C++/SQL backend services shipped with `eod-recomp`.

## 1. Mutator Engine & Online Party Modes (`src/mutator_*`)

Track-anchored spatial zones (`arena_center` / `spline_pct`) let every preset run cleanly across Homebase and all 16 retail tracks (plus custom/NASCAR tracks).

| Preset Enum | ID | Notes |
| :--- | ---: | :--- |
| `PRESET_STANDARD` | `0` | Active built-in gametype preset |
| `PRESET_RETIRED` | `1` | was Battle Royale; saves and lobbies carry these numbers, so a retired one stays unused |
| `PRESET_TIPS_TAG` | `2` | Active built-in gametype preset |
| `PRESET_INFECTION` | `3` | Active built-in gametype preset |
| `PRESET_DESTRUCTIONWARE` | `4` | Active built-in gametype preset |
| `PRESET_FIESTA_ROULETTE` | `5` | Active built-in gametype preset |
| `PRESET_RETIRED_2` | `6` | was Chain Gang; it comes back as a Chain Race with players chained together |
| `PRESET_CUSTOM_JSON` | `7` | Active built-in gametype preset |
| `PRESET_COUNT` | `8` | Active built-in gametype preset |

- **Key source files:** `src/mutator_engine.{h,cpp}`, `src/mutator_schema.h`, `src/mutator_presets.h`, `src/mutator_triggers.{h,cpp}`, `src/mutator_warp.{h,cpp}`, `src/mutator_hooks.h`, `src/mutator_native_bridge.cpp`, `src/battle_royale.h`, `src/last_man.{h,cpp}`, `src/netplay_modes_sync.{h,cpp}`, `src/ui_mode_huds.{h,cpp}`.

## 2. Restored Dares, Feats & Cut Retail Events (`src/special_events.*`)

Exposes all 30 disc Dares (including 4 hidden championship Eves) and cut retail events directly into the Unified UI and online lobbies, with honest completion tracking in `<user data>/saves/dares.json`.

## 3. Standalone Backend Services & Community Infrastructure

### Garage Code Multiplayer Relay (`tools/relay/`)
- **Components:** `tools/relay/main.cpp`, `tools/relay/relay_core.h`, `tools/relay/eod-garage-relay.service` (systemd unit).
- **Client integration:** `src/netplay_relay.{h,cpp}`, `src/netplay_link.{h,cpp}`, `src/join_link.{h,cpp}`, and `tools/join_page/index.html` (shareable Discord/chat invite URLs that deep-link straight into the lobby).
- **Local QA isolation:** `online_start` in `src/agent_mcp.cpp` spawns a private loopback relay so multi-client automated tests never touch public lobbies unless `live: true` is set.

### Native Livery Gallery Service (`tools/native_gallery/`)
- **Binary target:** `eod_gallery_service <storage_dir> <port>` (configured client-side via `EOD_GALLERY_ENDPOINT`; local/offline fallback when unset).
- **Storage:** Atomic `gallery.json` metadata + immutable content-addressed `.eodlivery` packages under `livery_share/cache/`.

| Endpoint | Behaviour |
| :--- | :--- |
| `POST /v1/creators` | Register a unique creator alias and issue a private creator token. |
| `GET /v1/creator` | Validate a Bearer token and return its creator identity. |
| `GET /v1/creator/listings` | Return the signed-in creator’s published, pending, private and declined revisions. |
| `GET /v1/listings?stem=&layout=&query=&creator=&finish=&sort=&offset=` | Browse approved public compatible listings, including creator and finish filters, package byte size, 48-result pages and total. Sort with `newest`, `title`, `creator`, or `most_liked`. |
| `POST /v1/revisions?revision=&visibility=&rights_ack=` | Authenticated binary upload. Validate the content digest, layout and remix lineage. Public/unlisted publication requires an explicit artwork sharing acknowledgement and stays pending moderation. |
| `GET /v1/previews/<sha256>` | Fetch a bounded, package-derived preview PNG for an accessible published revision. Listings advertise SHA-256, exact size and material properties; the client checks digest and decoded dimensions before caching independently of full design packages. |
| `GET /v1/revisions/<sha256>` | Download a published immutable revision. Private revisions require the owner's token. |
| `POST /v1/likes` | Signed-in creator sets or removes their like on an accessible published revision. JSON body contains `revision` and boolean `liked`. Counts are persisted and mutations are idempotent. |
| `POST /v1/reports` | Register a creator's bounded reason against an accessible revision. |
| `POST /v1/unlist` | Listing owner makes a revision private. |

### Privacy-Preserving Crash Report & Play-Stats Backend (`tools/crash_server/`)
- **Architecture:** Supabase PostgreSQL schema with Row-Level Security enabled and no public web API table exposure; clients submit via RPC (`submit_crash`) while authenticated readers inspect reports via hashed bearer tokens (`crash.readers`) through `eod --mcp`'s `crash_reports` and `play_stats` tools.
- **Crash schema tables (`schema.sql`):** `crash.reports`, `crash.rate`, `crash.readers`, `crash.salt`
- **Crash RPC functions:** `crash.admit`, `public.submit_crash`, `crash.check_reader`, `public.read_crashes`, `public.fetch_crash`, `public.delete_crashes`
- **Opt-in play-stats tables (`play_stats.sql`):** `stats.days`, `stats.months`

### Asset & Mod Authoring MCP Server (`tools/eod_mcp/`)
- **Purpose:** Separate Python MCP server exposing the disc asset census, mip-0 texture previews, export manifests, mod packages, and background job queues.

| Resource URI Template | Description | MIME Type |
| :--- | :--- | :--- |
| `eod://census/assets{?role,type,archive}` | Filtered census assets | `application/json` |
| `eod://asset/{archive}/{member}` | One census record | `application/json` |
| `eod://asset/{archive}/{member}/preview.png` | Mip-zero preview | `image/png` |
| `eod://manifest/{run_id}` | Export manifest | `application/json` |
| `eod://export/{run_id}/{path}` | Exported file | `application/octet-stream` |
| `eod://project/{name}` | Project edits | `application/json` |
| `eod://profile/{name}` | Profile description | `application/json` |
| `eod://package/{path}` | Validated package manifest | `application/json` |
| `eod://jobs/{job_id}` | Job state | `application/json` |
| `eod://run/{run_id}/capture.png` | Capture | `image/png` |
| `eod://run/{run_id}/game.log` | Game log (redacted) | `text/plain` |
| `eod://run/{run_id}/meta.json` | Run meta | `application/json` |
| `eod://docs/{name}` | Whitelisted docs | `text/markdown` |
