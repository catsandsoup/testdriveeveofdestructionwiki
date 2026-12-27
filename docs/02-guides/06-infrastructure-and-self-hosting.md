---
id: "06-infrastructure-and-self-hosting"
title: "Guide: Infrastructure, Hosting, Releases, Oracle Relay & Supabase"
sidebar_position: 6
description: "Zero-ambiguity map of EVERY external service and hosting pipeline powering *Eve of Destruction* Remastered\u2014how mods are stored on GitHub and issued to Releases, how the Sydney Oracle Cloud Always Free UDP relay works, ho"
tags: ["authored-code-verified", "guides"]
---

# Guide: Infrastructure, Hosting, Releases, Oracle Relay & Supabase

> **What this page is:** Zero-ambiguity map of EVERY external service and hosting pipeline powering *Eve of Destruction* Remastered—how mods are stored on GitHub and issued to Releases, how the Sydney Oracle Cloud Always Free UDP relay works, how Supabase Free Plan stores crash reports and play stats, how the Native Livery Gallery works, and how Windows/macOS game releases are built and shipped.
> **Applies to:** `eod-recomp` (`main`), `catsandsoup/eod-mods`, `tools/relay/`, `tools/crash_server/`, `tools/native_gallery/`, `tools/join_page/`.
> **Prerequisites:** [Creating & Publishing Mods](03-creating-and-publishing-mods.md).

## Complete Free-Tier Cloud Topology

Hard project constraint: **100% free hosting, always**—no paid plans, no credit-card metered services, no Git LFS (metered).

```text
  [Player's eod.exe / Mac .app]
     |
     +---> 1. WORKSHOP MOD DOWNLOADS (GitHub Free: catsandsoup/eod-mods)
     |        - Catalog:  https://catsandsoup.github.io/eod-mods/catalog.json
     |        - Mirror 1: github.com/catsandsoup/eod-mods/releases/download/files/<mod>.eodmod
     |        - Mirror 2: catsandsoup.github.io/eod-mods/files/<mod>.eodmod
     |        - Mirror 3: raw.githubusercontent.com/catsandsoup/eod-mods/main/files/<mod>.eodmod
     |        (Lobby guests ALWAYS try Workshop mirrors for 6s before P2P/relay host fallback!)
     |
     +---> 2. ONLINE MATCHMAKING & UDP RELAY (Oracle Cloud Always Free - Sydney)
     |        - Host: EOD_RELAY_ENDPOINT (UDP port 27016, tools/relay/eod-garage-relay.service)
     |        - Handles: Garage Codes, public lobby directory, UDP NAT-fallback game/voice relay
     |        - NEVER stores mod files; mod relay transfers hard-capped at 16 MiB (64 MiB P2P)
     |
     +---> 3. CLICKABLE INVITE LINKS (GitHub Pages: catsandsoup.github.io/eod-mods/join/)
     |        - Player pastes https://catsandsoup.github.io/eod-mods/join/#CODE in Discord
     |        - Page button launches eod://join/CODE -> OS opens/hands off to running game
     |
     +---> 4. CRASH REPORTS & OPT-IN PLAY STATS (Supabase Free Plan)
     |        - Client: write-only sb_publishable key -> RPC submit_crash / submit_play ONLY
     |        - Tables locked with RLS (zero direct table access via REST API)
     |        - Devs/Agents read via eod --mcp (crash_reports / play_stats) with SHA-256 reader token
     |
     +---> 5. OPTIONAL LIVERY GALLERY (Self-Hosted C++20 eod_gallery_service)
              - Configured at build time via EOD_GALLERY_ENDPOINT (HTTPS reverse proxy)
              - Empty endpoint = independent local/cache Paint Shop mode
```

---

## 1. GitHub Mod Storage & Automated Release Publishing (`catsandsoup/eod-mods`)

- **Repository structure:**
  - `catalog.json` — Master index (`schema: 1`, `mirrors[]`, `mods[]` with `id`, `kind`, `title`, `summary`, `hero`/`tile` SHA-256s, and `versions[]` with `version`, `date`, `note`, `file`, `sha256`, `size`).
  - `art/<mod_id>/hero.jpg` (`1920×1080`) & `tile.jpg` (`640×360`).
  - `files/<mod_id>-v<N>.eodmod` — Deterministic USTAR v2 packages.
  - `join/` — Deployed copy of `tools/join_page/index.html` for Discord invite deep links.
- **Automated CI (`eod-mods/.github/workflows/publish.yml`):**
  - Triggers on every push to `main`.
  - Extracts every `sha256` from `catalog.json` (`files/*`, `hero`, `tile`) with `jq` and enforces `sha256sum --quiet --check`.
  - Compares `ls files` against assets already on the `files` GitHub Release (`comm -13 have want`) and uploads new `.eodmod` packages via `gh release upload files "files/$f"`.
- **Why files stay in BOTH `files/` and the `files` Release:** For up to ~10 minutes after push, GitHub Pages serves the updated `catalog.json` before release uploads finish; the client (`src/workshop_service.cpp`) automatically falls through from Mirror 1 (Release) → Mirror 2 (Pages) → Mirror 3 (Raw).
- **Space management (1 GB GitHub Pages soft cap):** When `files/` approaches ~700 MB, delete superseded old versions from `files/` and mark them `"withdrawn": true` in `catalog.json` while keeping them archived on the GitHub Release.

## 2. Oracle Cloud Always Free UDP Relay (`tools/relay/`)

Runs on an Always Free Oracle Cloud VM (Sydney region) to provide low-latency Garage Code matchmaking and NAT-traversal fallback without ever touching mod files.

- **Source:** `tools/relay/main.cpp`, `tools/relay/relay_core.h`, `tools/relay/eod-garage-relay.service`.
- **Build & deploy on Linux (`systemd`):**
  ```sh
  c++ -O2 -std=c++20 tools/relay/main.cpp -o /opt/eod/garage_relay
  sudo cp tools/relay/eod-garage-relay.service /etc/systemd/system/
  sudo systemctl daemon-reload
  sudo systemctl enable --now eod-garage-relay
  ```
- **Hardened systemd unit (`eod-garage-relay.service`):** Runs `/opt/eod/garage_relay --port 27016 --state /var/lib/eod-garage-relay/traffic` with `DynamicUser=yes`, `NoNewPrivileges=yes`, `ProtectSystem=strict`, `ProtectHome=yes`, `PrivateTmp=yes`, and `Restart=always`.
- **Client configuration (`CMakeLists.txt`):** Override at configure time with `-DEOD_RELAY_ENDPOINT=your-host:27016`.
- **Bandwidth protection (`src/netplay_map_transfer.h`):** Any mod or custom skin streamed via the UDP relay is hard-capped at `16 MiB` (`relay_transfer_limit`); direct P2P/LAN connections allow up to `64 MiB` (`direct_transfer_limit`).

## 3. Supabase Free Plan: Crash Reports & Opt-In Play Stats (`tools/crash_server/`)

Privacy-preserving telemetry designed so **zero personal identities** are stored and the public client key **cannot read or delete any row**.

### Database Setup (Idempotent SQL)
1. Create a Supabase Free Plan project. Disable **new user sign-up** and **Realtime** in the dashboard.
2. Run `tools/crash_server/schema.sql` in the SQL Editor (creates locked `crash` schema with `reports`, `rate`, `readers`, `salt`, RLS enabled, zero public policies, and write-only RPC `public.submit_crash`).
3. Run `tools/crash_server/play_stats.sql` (creates locked `stats` schema with `days` and `months`, strict JSON validator `stats.good()`, automatic 90-day rollup `stats.roll()` capped at 50,000 rows, and RPC `public.submit_play` / `public.read_play`).
4. Generate a reader bearer token via `./build/eod --agent crash_reports '{"action":"setup"}'`, which prints the exact `INSERT INTO crash.readers (token_sha256) ...` SQL statement (only the SHA-256 digest is stored in Supabase).
5. Put the project URL and **publishable** (`sb_publishable_...`) key into `src/crash_report_server.h` (`kServer`, `kPublicKey`). Leaving `kServer` empty safely queues reports locally in the outbox.

### Client Behavior & Opt-Out
- **Crash reports (`src/crash_report_upload.{h,cpp}`):** On next launch after a crash/freeze, uploads stack trace, hardware/GPU info, log tail, and race screenshot (never player name). Players can disable it in **Settings → Help**.
- **Play statistics (`src/play_stats.{h,cpp}`):** Strictly **opt-in**. Sends 1 anonymous row per player per day (~0.5–1 KB: tracks, modes, cars, online join outcomes, GPU FPS).

## 4. Optional Self-Hosted Community Livery Gallery (`tools/native_gallery/`)

- **Build & run:**
  ```sh
  cmake --build build --target eod_gallery_service
  EOD_GALLERY_ADMIN_TOKEN="<random-secret>" ./build/eod_gallery_service /srv/eod/gallery 27017
  ```
- Place behind an HTTPS reverse proxy (rate-limit `POST /v1/creators` and uploads) and compile clients with `-DEOD_GALLERY_ENDPOINT=https://gallery.example.com`.
- Stores creator token digests + publication metadata in atomic `gallery.json` and immutable `.eodlivery` packages under `livery_share/cache/`.

## 5. Building & Issuing Game Releases (`catsandsoup/eod-recomp`)

- **Windows CI (`.github/workflows/release.yml`, `windows-package-smoke.yml`):** Builds self-contained `Eve-of-Destruction-Windows-x64.zip` (`eod.exe` + all runtime deps, zero CLI scripts) and runs automated smoke probes (`tools/windows-smoke/`).
- **macOS Release Script (`tools/publish_release.sh`):**
  ```sh
  EOD_BUILD_DIR=./build EOD_WINDOWS_ARCHIVE=/path/to/Eve-of-Destruction-Windows-x64.zip \
    ./tools/publish_release.sh v1.2
  ```
  Verifies clean git HEAD matching `origin/main`, runs `tools/recomp.py`, builds, runs `ctest`, bundles `Eve of Destruction.app` (`tools/macos/bundle.py`), ad-hoc codesigns and verifies zero `Mods`/`DATA` inside the bundle, builds `EOD-Creation-Kit-Development-macOS-arm64.zip`, computes `SHA256SUMS`, and publishes the GitHub Release via `gh release create`.

## Track 2 Conclusion — Where To Go Next

You now have every step-by-step recipe for decompiling, testing, modding, Blender editing, NASCAR conversion, and hosting. Ready to understand the internals of how every engine subsystem works?

- **Start Track 3 (Engine Architecture Manual) →** [Core Engine, Memory & Cooker](../03-systems/01-core-memory-and-cooker.md)
- **Jump directly to Online Wire Protocol & Streaming →** [Online, Joint Play & Streaming](../03-systems/07-online-joint-play-and-streaming.md)
