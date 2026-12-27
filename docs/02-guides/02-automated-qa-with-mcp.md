---
id: "02-automated-qa-with-mcp"
title: "Guide: Automated QA & Testing with `eod --mcp`"
sidebar_position: 2
description: "Practical, copy-pasteable recipes for driving real isolated builds of `build/eod` via the built-in Model Context Protocol server (`eod --mcp`) or direct CLI (`build/eod --agent`)\u2014covering menus, solo races, multi-client "
tags: ["authored-code-verified", "guides"]
---

# Guide: Automated QA & Testing with `eod --mcp`

> **What this page is:** Practical, copy-pasteable recipes for driving real isolated builds of `build/eod` via the built-in Model Context Protocol server (`eod --mcp`) or direct CLI (`build/eod --agent`)—covering menus, solo races, multi-client online network torture, Paint Shop mouse/controller conformance, crash/stats inspection, and `pbr-layer2a` Puppet-Master DevTools.
> **Applies to:** `eod-recomp` (`main`) & `eod-recomp-shadows` (`pbr-layer2a`).
> **Primary source files:** `src/agent_mcp.cpp`, `src/agent_online_qa.cpp`, `src/live_link.cpp`, `.mcp.json`.
> **Prerequisites:** [Quick-Start Build](../01-start-here/04-quick-start-build.md).

## How the Game MCP Server Works

- **Server entrypoint:** `build/eod --mcp` (registered as `eod-game` in `.mcp.json`). The MCP process itself never opens a window; `game_launch` spawns an isolated child copy of `build/eod` running against private copied settings, saves, and liveries (muted and cut off from the internet unless explicitly requested).
- **Direct CLI mode (identical tools without an MCP client):**
  ```sh
  ./build/eod --agent <TOOL_NAME> '<JSON_ARGS>'
  ```
- **Golden rule after rebuilding:** A running game and running MCP server stay on the old binary until restarted. After `cmake --build build --target eod`, call `game_launch {"restart": true}`.

## Recipe 1: Test a Solo Race or Dare End-to-End

Skip menus directly into any track, event, car, AI grid size (up to 127 AI), and lap count, then measure car motion and physics stability:

```sh
# 1. Launch straight into a 40-car race at Hastings with AI driving the player seat
./build/eod --agent game_launch '{"race":{"mode":"action","track":"Hastings","event":"Shortcut Race","car":"Hurricane","ai":39,"laps":3},"ai_drives":true}'

# 2. Wait deterministically until the race is live (never use blind sleep!)
./build/eod --agent game_wait '{"screen":"race_live","timeout_s":40}'

# 3. Measure FPS, game speed, stuck/fallen cars, and per-tick hop/rotation checks (3 cm / 2 deg gate)
./build/eod --agent race_measure '{"jumps":true,"per_car":false}'

# 4. Run to completion and verify results screen + dare/feat recording
./build/eod --agent race_finish '{"win":true,"timeout_s":90}'

# 5. Always close your launched game cleanly
./build/eod --agent game_stop '{}'
```

## Recipe 2: Multi-Client Online Multiplayer QA (Simulated Network Torture)

`online_qa` spins up a real host and guest(s) over a **private loopback relay** (zero internet traffic), injects configurable latency/jitter/packet-loss/hiccups, plays a complete online event, and compares host vs. guest state tick-by-tick:

| `connection` Preset | Simulated One-Way Delay + Jitter | Packet Loss | Hiccup | Approx Ping |
| :--- | :--- | ---: | :--- | ---: |
| `none` | Direct loopback (0 ms) | 0% | None | ~0 ms |
| `good` | `5 + 0..2 ms` | 0% | None | ~24 ms |
| `typical` | `12 + 0..4 ms` | 0.2% | None | ~56 ms |
| `bad` | `20 + 0..8 ms` | 1.0% | None | ~96 ms |
| `awful` | `45 + 0..20 ms` | 3.0% | 120 ms blackout every 5 s | ~220 ms |

```sh
# One-call full online QA run (poll with {"check":true} until done:true)
./build/eod --agent online_qa '{"connection":"bad"}'
./build/eod --agent online_qa '{"check":true}'

# Or drive a custom private 2-player lobby by hand:
./build/eod --agent online_start '{"guests":1,"ai_drives":true,"connection":"bad"}'
./build/eod --agent online_race '{"start":true}'
./build/eod --agent online_state '{"game":"host","full":true}'
./build/eod --agent online_state '{"game":"guest","full":true}'
./build/eod --agent online_stop '{}'
```

## Recipe 3: Paint Shop Mouse & Controller Conformance

Required after any Paint Shop UI, projection, or compositing change. Both runs must return `"ok": true`:

```sh
./build/eod --agent paint_check '{"input":"mouse"}'
./build/eod --agent paint_check '{"input":"controller"}'
```

`paint_check` enters the Paint Shop, chooses, moves, cancels, places, undoes, and redoes a vinyl using real mouse or gamepad events, measures frame/repaint timing, and compares the live canvas against a fresh full repaint.

## Recipe 4: Validate a `.eodmod` or Track Without Launching a Window

```sh
# Validate a .eodmod archive (manifest schema, SHA-256, safe paths, limits)
./build/eod --agent mod_check '{"path":"path/to/my_track-v1.eodmod"}'

# Pack a mod folder into a deterministic .eodmod USTAR v2 package
./build/eod --agent mod_pack '{"src":"path/to/mod_dir","out":"path/to/my_track-v1.eodmod"}'
```

## Recipe 5: Inspect Live Player Crash Reports & Opt-In Play Stats

Requires the local reader token configured for your Supabase `tools/crash_server/` instance (`crash_reports {"action":"setup"}` prints the SQL reader insert):

```sh
# Group player crashes/freezes by stack fingerprint (most affected players first)
./build/eod --agent crash_reports '{"action":"groups","kind":"crash","limit":15}'

# Inspect opted-in gameplay telemetry (tracks, modes, cars, online success, GPU FPS)
./build/eod --agent play_stats '{"question":"overview","days":30}'
./build/eod --agent play_stats '{"question":"performance","days":30}'
```

## Recipe 6: PBR & Graphics DevTools (`pbr-layer2a` Puppet-Master Suite)

On `eod-recomp-shadows`, `src/agent_mcp.cpp` exposes 7 additional graphics inspection tools:
- `puppet_freeroam` — Live track switching and catalog lookup across all 14 tracks.
- `puppet_landmarks` — Jump directly to roofs, water, stadium flares, dark pockets, colored walls, or props.
- `puppet_car` — Safe ground-snapped car teleport, tilt, stack, freeze, or isolation.
- `puppet_dent` — Trigger real `Bone.mvl` collision deformation on demand for PBR material/normal-map checks.
- `puppet_camera` — Orbit `look_at` camera positioning for reproducible A/B captures.
- `puppet_render` — Toggle sun presets and `ShadowLabStats` debug buffers (`0=Final PBR+GI`, `1=Cascade/AO`, `2=Indirect GI`, `3=Stock PS2 A/B`, `4=Normals`, `5=Roughness`, `6=Metallic`, `7=Specular`).
- `puppet_telemetry` — Read live shadow caster counts, `pbr_frames`, `revert_frames` (must stay `0`), flare counts, and per-pass draw counts.

## Next Steps

- **Full parameter schema for all 35+ MCP tools →** [MCP Tools Reference](../05-reference/07-mcp-tools-reference.md)
- **Ready to package & publish a mod? →** [Guide: Creating & Publishing Mods](03-creating-and-publishing-mods.md)
