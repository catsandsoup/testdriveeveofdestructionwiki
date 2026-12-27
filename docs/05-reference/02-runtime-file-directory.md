---
id: "02-runtime-file-directory"
title: "`runtime/` File-by-File Annotated Directory"
sidebar_position: 2
description: "Complete file-by-file directory of every subsystem under `runtime/`, showing what each file owns and its key classes/APIs."
tags: ["extracted-from-code", "reference"]
---

# `runtime/` File-by-File Annotated Directory

> **What this page is:** Complete file-by-file directory of every subsystem under `runtime/`, showing what each file owns and its key classes/APIs.
> **Applies to:** `eod-recomp` (`main`) and `eod-recomp-shadows` (`pbr-layer2a`).
> **Related:** [`src/` File Directory](01-src-file-directory.md) · [PS2 to Plume Rendering](../03-systems/02-rendering-ps2-to-plume.md)

## `runtime/app/` (14 files)

Application lifecycle, ISO9660 disc import, macOS/Windows native shell hooks, microphone permissions, online profile storage.

| File | What It Does | Key Symbols |
| :--- | :--- | :--- |
| `runtime/app/disc_import.cpp` | see disc_import.h. ifdef _WIN32 ifndef NOMINMAX define NOMINMAX endif else endif | `SrcFile`, `DepthGuard`, `Source`, `ImportLock`, `FolderSource` |
| `runtime/app/disc_import.h` | checks and installs the player's own game disc files. The source is a disc image (.iso, raw .bin or its .cue) or a folder that | `DiscId`, `DiscStatus`, `DiscResult` |
| `runtime/app/game_frontend.h` | Defines SessionKind, WornPaint, Player, Ending (game frontend) | `SessionKind`, `WornPaint`, `Player`, `Ending`, `Stage` |
| `runtime/app/iso9660.cpp` | see iso9660.h. | `le32()`, `trim_right()` |
| `runtime/app/iso9660.h` | read-only ISO 9660 image reader (no external tools). Enough of ECMA-119 for PS2 game discs: the primary volume descriptor, the | `Iso9660`, `Extent`, `Entry` |
| `runtime/app/macos_app.h` | Defines mac_app_support(), mac_app_apply_bundle_defaults(), mac_app_prepare(), mac_app_prepare() (macos app) | `mac_app_support()`, `mac_app_apply_bundle_defaults()`, `mac_app_prepare()`, `mac_app_prepare()`, `mac_app_install_disc()` |
| `runtime/app/macos_app.mm` | import &lt;Cocoa/Cocoa.h> | `mac_app_apply_bundle_defaults()`, `mac_app_support()`, `mac_app_validate_integrated()`, `mac_app_activate_integrated()`, `mac_app_select_mods()` |
| `runtime/app/microphone_permission.h` | Defines State, ns:microphone_permission (microphone permission) | `State`, `ns:microphone_permission` |
| `runtime/app/microphone_permission.mm` | ifdef __APPLE__ import &lt;AVFoundation/AVFoundation.h> import &lt;Cocoa/Cocoa.h> | `ns:microphone_permission` |
| `runtime/app/online_profile.cpp` | ifdef _WIN32 ifndef NOMINMAX define NOMINMAX endif else endif ifdef __APPLE__ | `ns:online_profile` |
| `runtime/app/online_profile.h` | Defines ns:online_profile (online profile) | `ns:online_profile` |
| `runtime/app/windows_disc.cpp` | First launch uses the same verified, transactional disc importer as macOS. ifndef NOMINMAX define NOMINMAX endif | `windows_utf8_arguments()`, `windows_prepare_disc()` |
| `runtime/app/windows_disc.h` | Normalize Windows UTF-16 arguments to the UTF-8 runtime path convention. | `windows_utf8_arguments()`, `windows_prepare_disc()` |
| `runtime/app/windows_settings.h` | The game and setup share one settings file across versioned installation folders. | — |

## `runtime/core/` (41 files)

CPU/EE state, memory/config, crash handlers, `EOD_DIFF` parity harness, `.eodsave` parser, Tracy profiler hooks, frame pacing, editor frame stream.

| File | What It Does | Key Symbols |
| :--- | :--- | :--- |
| `runtime/core/config.cpp` | eod.ini reading and writing. | `KeyName` |
| `runtime/core/config.h` | user settings (eod.ini next to the executable), shared by the game and the setup program (eodsetup). | `ModernRendererPreference`, `Config` |
| `runtime/core/cpu.cpp` | glue between recompiled code and the runtime: indirect calls, coprocessor 0, FPU control registers and fault reporting. | `CacheEnt` |
| `runtime/core/cpu.h` | runtime side of the EE CPU. | `cpu_init()`, `cpu_dump_state()`, `cpu_cycles()`, `cpu_register_override()` |
| `runtime/core/crash_context.h` | what the engine tells the crash reporter (src/crash_report_upload.cpp). Header only and without dependencies: tests that link one engine file do not need the reporter. | `ns:crash_context` |
| `runtime/core/crash_handler.cpp` | ifdef _WIN32 ifndef WIN32_LEAN_AND_MEAN define WIN32_LEAN_AND_MEAN endif else | `copy_str()`, `format_timestamp_buf()`, `rotate_crash_files()`, `write_windows_crash_stack()`, `write_small_dump()` |
| `runtime/core/crash_handler.h` | automatic crash dump (.dmp on Windows) and text crash report generation on unhandled exceptions, fatal signals, and std::terminate. | `CrashHandlerConfig` |
| `runtime/core/diff_harness.cpp` | see diff_harness.h. | `Config`, `Snapshot`, `Stats`, `Side` |
| `runtime/core/diff_harness.h` | proves a readable C++ replacement equivalent to the recompiled original on live game state (docs/DECOMPILATION.md). | `diff_run()`, `diff_in_original_side()`, `diff_retire_vu0_scratch()`, `diff_report()`, `diff_add_exit_report()` |
| `runtime/core/editor_frame_stream.cpp` | ifdef __APPLE__ | `FrameHeader`, `Stream` |
| `runtime/core/editor_frame_stream.h` | Defines ns:editor_frame_stream (editor frame stream) | `ns:editor_frame_stream` |
| `runtime/core/editor_input.cpp` | if !defined(_WIN32) | `InputSocket`, `ns:editor_input` |
| `runtime/core/editor_input.h` | Defines ns:editor_input (editor input) | `ns:editor_input` |
| `runtime/core/ee_format.cpp` | see ee_format.h | `format()`, `ee_format_regs()`, `ee_format_valist()` |
| `runtime/core/ee_format.h` | printf-style formatting of EE strings/arguments (for HLE logging hooks). Formats with arguments taken from GPRs starting at register first_reg | `ee_format_regs()`, `ee_format_valist()` |
| `runtime/core/eod_tracy.h` | Optional Tracy C++ profiler macros (-DEOD_TRACY=ON, default OFF) and lightweight EOD_PROFILE=1 boot / asset-load phase timers. | `State`, `ns:eod_profile` |
| `runtime/core/eodsave.cpp` | the game's save file (see eodsave.h). | — |
| `runtime/core/eodsave.h` | the game's memory card save file (BASLUS-20910DRIVEN/BASLUS-20910DRIVEN): reading, editing a few known values and writing it back with a valid checksum. | `EodSaveOption`, `EodSave`, `EodVehicle` |
| `runtime/core/frame_pacing.h` | 60 Hz simulation pacing for 60 / 120 / 144 / 240 Hz / uncapped presentation. Every game frame is drawn once at its sim tick; presents above the sim rate re-show that image. | `FramePacer`, `ns:frame_pacing` |
| `runtime/core/func_census.cpp` | opt-in guest function census; see func_census.h. | `Census`, `Init` |
| `runtime/core/func_census.h` | opt-in guest function census (EOD_FUNC_CENSUS). EOD_FUNC_CENSUS=&lt;path> count every generated guest function entry (f_00XXXXXX) | `func_census_vblank_slow()`, `func_census_flush()` |
| `runtime/core/host_file.h` | Host paths are UTF-8 throughout the runtime, including on Windows. host_path() / host_path_utf8() are the only std::string &lt;-> std::filesystem::path conversions: | — |
| `runtime/core/hot_path.h` | Forwarding include: the definition lives in src/core/hot_path.h (eod_core). | — |
| `runtime/core/jpeg_writer.cpp` | Implementation of `jpeg_writer.h`: baseline JPEG (4:4:4, standard tables) from RGBA pixels. For small pictures on a worker thread. | `Code`, `Writer` |
| `runtime/core/jpeg_writer.h` | baseline JPEG (4:4:4, standard tables) from RGBA pixels. For small pictures on a worker thread. | `write_jpeg()` |
| `runtime/core/limit_tracker.cpp` | see limit_tracker.h. | `Limit` |
| `runtime/core/limit_tracker.h` | watches every fixed-size pool, buffer and table the game had on the PS2 (docs/PS2_LIMITS.md), so a run that reaches one says so. | `limit_note()`, `limit_scene()` |
| `runtime/core/log.cpp` | ifdef _WIN32 ifndef WIN32_LEAN_AND_MEAN define WIN32_LEAN_AND_MEAN endif else endif | `current_pid()`, `format_local_timestamp()`, `close_owned_locked()`, `apply_verbose_categories_locked()`, `write_line_locked()` |
| `runtime/core/log.h` | thread-safe structured logging facility for the runtime. | `Config` |
| `runtime/core/memory.cpp` | EE address space. | `mem_init()`, `ee_read32_slow()`, `ee_read128_slow()`, `ee_write8_slow()`, `ee_write16_slow()` |
| `runtime/core/memory.h` | EE/IOP memory helpers for HLE code. | `mem_init()` |
| `runtime/core/mmi.c` | Defines mmi_paddb(), mmi_paddh(), mmi_paddw(), mmi_padduw() (mmi) | `mmi_paddb()`, `mmi_paddh()`, `mmi_paddw()`, `mmi_padduw()`, `mmi_paddsw()` |
| `runtime/core/prof.cpp` | EE / GS thread time by category (see prof.h). | `prof_report()` |
| `runtime/core/prof.h` | where the EE and GS threads spend their time (EOD_FPS statistics). Each thread is always "in" one category; ProfScope switches to another for | `ProfThread`, `ProfScope` |
| `runtime/core/ps2mc.cpp` | PS2 memory card image reader (see ps2mc.h). Layout: a superblock in page 0 ("Sony PS2 Memory Card Format "), clusters | `Card`, `DirEntry` |
| `runtime/core/ps2mc.h` | reads PS2 memory card images (PCSX2 .ps2 files: 8 MB cards, with or without the 16 ECC bytes per page) and copies saves out of them. | `Ps2McFile`, `Ps2McSave` |
| `runtime/core/r7_audit.h` | Lifecycle counters for the native graphics release gate. | `Counter`, `ns:r7_audit` |
| `runtime/core/stall_sampler.cpp` | EOD_STALL_SAMPLE_MS=&lt;ms> (Windows, dev only): when the EE thread goes &lt;ms> without service_events() (vblank + SPU2 mix, runtime/kernel/kernel.cpp), a watcher | `sample()`, `profile()`, `watch()`, `stall_sampler_tick_slow()`, `stall_sampler_profile_this_thread()` |
| `runtime/core/stall_sampler.h` | EOD_STALL_SAMPLE_MS EE-thread stall sampler (runtime/core/stall_sampler.cpp). | `stall_sampler_tick_slow()`, `stall_sampler_profile_this_thread()` |
| `runtime/core/timing_trace.h` | Default-off observation of the existing EE/GS/audio timing policies. All callers run on the EE thread. Counts are neither simulation updates nor | `Trace`, `ns:eod_timing` |
| `runtime/core/trace.h` | Tracy profiler zones (CMake -DEOD_TRACY=ON). Without EOD_TRACY every macro is empty, so the zones cost nothing in release builds. | — |

## `runtime/gs/` (37 files)

Legacy PlayStation 2 Graphics Synthesizer software, Vulkan, and D3D11 replay backends (transitional scaffolding).

| File | What It Does | Key Symbols |
| :--- | :--- | :--- |
| `runtime/gs/d3d11/gs_d3d11.cpp` | Direct3D 11 GS renderer (feature level 10_0 and later). Memory model: gs::vram (the CPU copy of the 4MB GS memory) holds everything | `Stats`, `ns:gs`, `ns:hw`, `ns:d3d11` |
| `runtime/gs/d3d11/gs_shaders.hlsl` | Direct3D 11 shaders of the hardware GS renderer. Shader model 4.0 (feature level 10_0 and later). Compiled ahead of time | `Draw`, `VSIn`, `VSOut`, `PSOut`, `PassConsts` |
| `runtime/gs/gs.cpp` | GIF front end, GS registers, local memory transfers and display. | `GifTraffic`, `TextureUploadRef`, `ns:gs` |
| `runtime/gs/gs.h` | Graphics Synthesizer: GIF packet parsing, GS registers, local memory and rasterisation. | `SceneClear`, `DisplayCopy`, `BootstrapQuad`, `ShadowPass`, `ns:native` |
| `runtime/gs/gs_capture_io.h` | Transport only: decompressing a capture yields the unchanged EODGSD01 ABI. Concatenated gzip members are standard gzip (RFC1952); commit one member per | `Writer`, `Reader`, `ns:gs::capture` |
| `runtime/gs/gs_draw.cpp` | software rasteriser implementing the GS pixel pipeline. Coverage: a pixel (x, y) is drawn when the point (x, y) of the 12.4 | `Env`, `TexKey`, `TexKeyHash`, `TexEntry`, `ns:gs` |
| `runtime/gs/gs_env.h` | the GS drawing state decoded for one primitive (shared by the software rasteriser and the Direct3D 11 renderer). | `TexEntry`, `PageSet`, `Env`, `ns:gs` |
| `runtime/gs/gs_hw.h` | hardware (Direct3D 11) GS renderer interface. With the hardware renderer the GS front end (GIF parsing, registers, | `Store`, `ClutSnapshot`, `NativeSurfaces`, `NativeSubmission`, `ns:gs` |
| `runtime/gs/gs_hw_select.cpp` | Windows builds with both hardware GS backends: Vulkan (the default) and Direct3D 11. Each backend lives in its own namespace | `ClutSnapshot`, `ns:gs`, `ns:hw`, `ns:d3d11`, `ns:vulkan` |
| `runtime/gs/gs_hw_stub.cpp` | no hardware renderer outside Windows. ifndef _WIN32 | `ns:gs`, `ns:hw` |
| `runtime/gs/gs_mem.cpp` | GS local memory layouts (block/column tables as documented for the GS; identical to those used by other GS implementations). | `ns:gs` |
| `runtime/gs/gs_mem.h` | GS local memory (4MB) and the swizzled pixel layouts. | `ShadowSlot`, `ShadowVramStats`, `ns:gs` |
| `runtime/gs/gs_pixel_math.h` | Defines ns:gs (gs pixel math) | `ns:gs` |
| `runtime/gs/gs_replay_types.h` | Native replay state layouts shared with procedural fixture generation. EODGSD01 stores these host ABI structures; changing their layout invalidates | `PathState`, `Transfer`, `ns:gs` |
| `runtime/gs/gs_sprite_edges.h` | whole native pixels at the scissor edges of upscaled sprites. The GS covers pixel x of a sprite when ceil(x0) &lt;= x &lt; ceil(x1) (12.4 | `SpriteSegment`, `ns:gs` |
| `runtime/gs/gs_state.h` | GS register state shared by the GIF front end and the rasteriser. | `Vertex`, `Context`, `State`, `Stats`, `ns:gs` |
| `runtime/gs/gs_swizzle.h` | precomputed address tables for fast pixel addressing. For every pixel format the GS address of (x, y) decomposes into | `SwizzleTab`, `ns:gs` |
| `runtime/gs/gs_transfer_chunk.h` | Rectangles occupied by pixels actually supplied in one atomic CPU write chunk. | `TransferWriteRect`, `TransferWriteRegions`, `ns:gs` |
| `runtime/gs/material_state.h` | Ordered PATH1 state from TextureBindBuild and RenderStateCommit. The only supported register sequences are those emitted by these two EE producers. | `MaterialState`, `Write`, `MaterialPacket`, `ns:gs` |
| `runtime/gs/modern_scene.cpp` | GS-thread side of EOD_MODERN (modern_scene.h). ifdef EOD_PLUME endif | `ns:modern` |
| `runtime/gs/modern_scene.h` | EOD_MODERN=1: the modern renderer draws the race's 3D scene (sky, world, cars, props) from the decoded VU1 batches (runtime/vu/scene_emit), | `Env`, `Vertex`, `Mesh`, `Batch`, `Frame` |
| `runtime/gs/resident_vram.h` | R0.2a Resident Native GPU Texture & Shadow GS VRAM Registry. Eliminates the 4 MB PS2 GS VRAM per-frame paging/swizzle loop when Native Plume | `ShadowUploadMeta`, `ResidentLinearStore`, `Buffer`, `ShadowSlot`, `ShadowVramStats` |
| `runtime/gs/texture_replacements.cpp` | see texture_replacements.h. ifdef _WIN32 else endif | `ns:gs`, `ns:hosttex` |
| `runtime/gs/texture_replacements.h` | host high-resolution texture replacement (overlay HOSTTEX/, docs/CREATION_KIT_TEXTURE_CONTRACTS.md sections 2 and 4). | `HtxHeader`, `Entry`, `Stats`, `Store`, `ns:gs` |
| `runtime/gs/texture_upload.h` | Host transfer built by EE texture manager 0x35FC40. A cached chain can be called many frames after creation, so its source bytes are read at DMA time. | `UploadQword`, `ns:gs` |
| `runtime/gs/vulkan/alpha_order.h` | Exact fast path for alpha-test FB_ONLY failure: color is always written, while only passing fragments write depth. All draws keep primitive order. | `Test`, `ns:alpha_order` |
| `runtime/gs/vulkan/alpha_range.h` | Conservative bounds only: no texture, shader or visible pixel is changed. | `Range`, `ns:alpha_order` |
| `runtime/gs/vulkan/alpha_tiles.h` | Conservative screen-space proof: primitives touching different physical pixel tiles cannot affect each other's color/depth/alpha test results. | `Bounds`, `Tiles`, `ns:alpha_order` |
| `runtime/gs/vulkan/display_history_vk.hlsl` | 0x35BBD0 blends over a persistent CT32 display target. Use a separate snapshot of the prior target and preserve the GS integer blend equation. | `PassConsts` |
| `runtime/gs/vulkan/gpu_upload_blocks.h` | Defines UploadBlockRect, ns:gs::hw (gpu upload blocks) | `UploadBlockRect`, `ns:gs::hw` |
| `runtime/gs/vulkan/gs_page_coverage.h` | Exact physical GS pages touched by a pixel rectangle, including unaligned BP. | `PageCoverage`, `ns:gs::hw` |
| `runtime/gs/vulkan/gs_shaders_vk.hlsl` | shaders of the Vulkan GS renderer (runtime/gs/vulkan). A copy of runtime/gs/d3d11/gs_shaders.hlsl kept separate so the Direct3D 11 | `Draw`, `VSIn`, `VSOut`, `PSOut` |
| `runtime/gs/vulkan/gs_vulkan.cpp` | Vulkan GS renderer: the surface ownership, batching and texture cache are ported from gs_d3d11.cpp; vk_compat.h maps its small state API to Vulkan. | `Stats`, `ns:gs`, `ns:hw`, `ns:vulkan` |
| `runtime/gs/vulkan/modern_vk.hlsl` | the EOD_MODERN pass for the Vulkan GS backend (modern_vk.inc). tools/build_modern_vk_shaders.py compiles each entry to SPIR-V with DXC | `Frame`, `BatchConsts`, `VIn`, `VOut`, `SOut` |
| `runtime/gs/vulkan/overlay_vk.hlsl` | the in-game front end (Dear ImGui draw lists) for the Vulkan presenter: window-pixel positions, one texture (font atlas or decoded game UI | `Overlay`, `OverlayIn`, `OverlayOut` |
| `runtime/gs/vulkan/present_timing.h` | CPU-only scheduling policy for VK_GOOGLE_display_timing. Inspired by the refresh-grid approach identified in RoadTripAdventure-recomp; | `PresentCadence`, `ns:vkgs` |
| `runtime/gs/vulkan/vk_compat.h` | Private, deliberately small adapter for the GS surface algorithm inherited from gs_d3d11.cpp. These are CPU state descriptions, not a Direct3D runtime: | `D3D11_TEXTURE2D_DESC`, `D3D11_SUBRESOURCE_DATA`, `D3D11_BUFFER_DESC`, `D3D11_MAPPED_SUBRESOURCE`, `D3D11_BOX` |

## `runtime/hw/` (6 files)

PS2 hardware registers, DMAC chain runner (including `native::dma_batch_ref` VIF/VU1 bypass), timers, and interrupts.

| File | What It Does | Key Symbols |
| :--- | :--- | :--- |
| `runtime/hw/hw.cpp` | EE hardware register file: timers, INTC, DMAC, SBUS, FIFOs. | `Timer`, `DmaChan`, `IpuDma` |
| `runtime/hw/hw.h` | EE hardware registers (0x10000000-0x1000FFFF) and DMA controller. | `hw_init()`, `hw_read32()`, `hw_read128()`, `hw_write8()`, `hw_write16()` |
| `runtime/hw/ipu.cpp` | Image Processing Unit: the MPEG-2 decoding assist used by libmpeg (sceMpeg) for the game's movies. The IPU decodes from an 8-quadword input FIFO (fed by DMA channel 4, | `VlcCode`, `VlcEnt`, `Vlc`, `Decoder` |
| `runtime/hw/ipu.h` | Image Processing Unit (MPEG decoding for FMV). | `ipu_init()`, `ipu_read32()`, `ipu_write32()`, `ipu_in_fifo()`, `ipu_out_fifo()` |
| `runtime/hw/offload.cpp` | the VIF1/VU1, GIF DMA and GS command stream on a worker thread (see offload.h). if defined(__linux__) endif | `worker()`, `offload_start()`, `offload_active()`, `offload_in_worker()`, `offload_run()` |
| `runtime/hw/offload.h` | the VIF1/VU1, GIF DMA and GS command stream on a worker thread. On the PS2 these run alongside the EE: the EE kicks a DMA chain and goes | `offload_start()`, `offload_shutdown()`, `offload_active()`, `offload_in_worker()`, `offload_run()` |

## `runtime/include/` (7 files)

Shared runtime header contracts.

| File | What It Does | Key Symbols |
| :--- | :--- | :--- |
| `runtime/include/ee.h` | Defines EEState (ee) | `EEState` |
| `runtime/include/matrix_producer.h` | endif | `eod_matrix_product_column()`, `eod_matrix_identity_rows()`, `eod_matrix_seed_camera_row()`, `eod_vif1_worker_status()` |
| `runtime/include/physics_transfer.h` | 0x1DE7B0 transfers body, contact and parameter records into qwords [0,66). | — |
| `runtime/include/sse_compat.h` | the SSE/SSE2 intrinsics the runtime uses, on hosts without them (arm64: Apple Silicon), implemented with NEON. | — |
| `runtime/include/vehicle_dynamics.h` | One gravity per physics car body (0x494D28 bodies, src/battle_layout.h kMaxCars; asserted in mutator_engine.cpp). | `vehicle_dynamics_step()`, `vehicle_dynamics_step_with_gravity()`, `vehicle_dynamics_set_body_gravity()`, `vehicle_dynamics_get_body_gravity()`, `vehicle_dynamics_reset_gravity()` |
| `runtime/include/visual_car_list.h` | Visual-car scene slots used by the recompiled EE readers and writers. endif | `VisualCarTraversal` |
| `runtime/include/vu.h` | Defines VUFlagUpd, VUState, VuLaunch, MaterialState (vu) | `VUFlagUpd`, `VUState`, `VuLaunch`, `MaterialState`, `ns:gs` |

## `runtime/iop/` (23 files)

PlayStation 2 I/O Processor emulation: `padman` (libpad 4.x), SPU2 ADPCM sound synthesizer, memory card I/O.

| File | What It Does | Key Symbols |
| :--- | :--- | :--- |
| `runtime/iop/chord_guard.h` | keeps the menu chord (Start+Select) away from the game (header-only, unit-tested). The in-game menu opens when Start and Select are held together. Fingers rarely land on the same | `Guard`, `ns:chord_guard` |
| `runtime/iop/custom_music.cpp` | ifdef __APPLE__ | `Lib`, `Job`, `Pending`, `Slot`, `Item` |
| `runtime/iop/custom_music.h` | the custom music library: finds the player's songs, decodes them on a background thread into a cache, keeps the per-song on/off state, and plays the chosen | `State`, `Song`, `Progress`, `Pack`, `ns:custom_music` |
| `runtime/iop/fileio.cpp` | IOP FILEIO service (RPC 0x80000001) as used by the SDK 2.8 EE library (sceOpen/sceRead/...). Protocol (reverse engineered from the EE side, see sceFsInit at 003B3B28 | `rd32()`, `strip_device()`, `resolve()`, `complete()`, `file_open()` |
| `runtime/iop/iop.h` | HLE IOP: RPC server registry used by the module emulations. An RPC call as seen by an HLE server. | `RpcCall` |
| `runtime/iop/mc.cpp` | memory card server (mcserv.irx, RPC 0x80000400), backed by a host directory per port: &lt;game dir>/memcard/port0, port1. | `McFile` |
| `runtime/iop/menu_music.cpp` | see menu_music.h. | `Pick`, `ns:menu_music` |
| `runtime/iop/menu_music.h` | every song in the menus: the thirteen on the disc and the player's own, shuffled, read a block at a time from their files and added to the finished mix. It fades out for a race or a film and | `Own`, `ns:menu_music` |
| `runtime/iop/misc.cpp` | small IOP services: iopheap, multitap, Logitech USB devices. | `rd32()`, `wr32()`, `iop_port_has_multitap()`, `iop_misc_init()` |
| `runtime/iop/modules.cpp` | IOP module loading (loadfile RPC server) and registry of the HLE replacements for each IRX the game loads. | `basename_lower()`, `iop_load_module()`, `iop_modules_init()` |
| `runtime/iop/music_blocks.h` | The two stream voices use the top 48 KiB of SPU RAM. Mark each ADPCM block as it is filled, because speech and songs can share a ring. | `ns:music_blocks` |
| `runtime/iop/music_core.cpp` | Implementation of `music_core.h`: pure parts of the custom music feature (no threads, no OS, no game state): SPEECH.BNK music records, the shuffle that mixes custom songs in with the | `ns:music` |
| `runtime/iop/music_core.h` | pure parts of the custom music feature (no threads, no OS, no game state): SPEECH.BNK music records, the shuffle that mixes custom songs in with the | `BankRecord`, `ShuffleBag`, `LoudnessMeter`, `CacheHeader`, `HostVoice` |
| `runtime/iop/music_decode.cpp` | ifdef __APPLE__ elif defined(_WIN32) define WIN32_LEAN_AND_MEAN endif | `ns:music` |
| `runtime/iop/music_decode.h` | decode any audio file the OS can play to 48 kHz interleaved stereo int16. macOS: AudioToolbox ExtAudioFile (MP3, AAC/M4A, ALAC, FLAC, AIFF, WAV, CAF). | `DecodeStatus`, `DecodeResult`, `ns:music` |
| `runtime/iop/pad.cpp` | padman.irx HLE (RPC 0x80000100/0x80000101) for the SDK 2.8 "libpad" (protocol version 4). Commands arrive as a 128-byte block with the command code in word 0 and | `Port` |
| `runtime/iop/sif.cpp` | IOP side of the SIF command / RPC protocol. The EE libraries (libkernel's sifcmd/sifrpc, libcdvd, libpad, ...) run | `Server`, `EeClient` |
| `runtime/iop/sif.h` | SIF (EE&lt;->IOP interface) and the HLE IOP behind it. | `sif_init()`, `sif_set_dma()`, `sif_dma_stat()`, `sif_set_dchain()`, `sif_set_reg()` |
| `runtime/iop/sound.cpp` | HLE of sdrdrv.irx ("SDR driver", RPC 0x80000701): the EE's libsdr forwards libsd calls to the IOP as command numbers | `rd32()`, `wr32()`, `post_callbacks()`, `on_trans_done()`, `on_irq()` |
| `runtime/iop/spu2.cpp` | SPU2 emulation at the libsd level. Voices play 4-bit ADPCM ("VAG") from the 2MB sound RAM with pitch, ADSR envelope and volume; the AutoDMA input plays 16-bit PCM streamed | `Envelope`, `Voice`, `BlockTrans`, `Core` |
| `runtime/iop/spu2.h` | SPU2 sound processor (2 cores x 24 voices, 2MB sound RAM), programmed at the level of the IOP's libsd (sceSd*) API. | `spu2_init()`, `spu2_set_param()`, `spu2_set_switch()`, `spu2_get_switch()`, `spu2_set_addr()` |
| `runtime/iop/stream.cpp` | HLE of Monster Games' stream.irx ("MGI_Streamer", RPC 0x8000021A): disc access and audio streaming for the game. | `DiscFile`, `TocEntry`, `Node` |
| `runtime/iop/stubs_tmp.cpp` | Temporary: module emulations not written yet. | `iop_cdvd_init()` |

## `runtime/kernel/` (4 files)

EE kernel syscalls, thread scheduler, semaphores, and heap allocators.

| File | What It Does | Key Symbols |
| :--- | :--- | :--- |
| `runtime/kernel/kernel.cpp` | EE kernel HLE. EE threads map 1:1 onto host fibers. There is a single CPU state (g_ee); switching threads saves it into the outgoing thread's control | `Thread`, `Sema`, `Handler`, `Alarm` |
| `runtime/kernel/kernel.h` | high level emulation of the EE kernel (threads, semaphores, interrupt handlers, alarms) on top of host fibers. | `kernel_init()`, `kernel_run()`, `kernel_interrupts_enabled()`, `kernel_set_interrupts_enabled()`, `kernel_in_interrupt()` |
| `runtime/kernel/vblank_input.h` | Shared vblank host-input publication step, also exercised with real pad DMA in the hardware-free input test. | `FinishGraphics` |
| `runtime/kernel/vblank_pacing.h` | deterministic VBlank debt-cap and post-stall resync helpers (BUG-004). Maximum missed VBlanks allowed to run as immediate catchup before resyncing | — |

## `runtime/mods/` (7 files)

Deterministic `.eodmod` USTAR v2 packager, SHA-256 `Library` manager, and persistent background `Worker`.

| File | What It Does | Key Symbols |
| :--- | :--- | :--- |
| `runtime/mods/mod_library.cpp` | Installed mod library, legacy folder conversion and the local ActiveProfile mount stack. | `ns:eod::mods` |
| `runtime/mods/mod_library.h` | Installed mods: on-disk library, load order, enable flags, local mount stack. Layout under root (the mods root, overlay_platform_mods_root()): | `Library`, `Installed`, `Entry`, `ns:eod::mods` |
| `runtime/mods/mod_package.cpp` | mod.json schema 2, SHA-256, and the .eodmod USTAR reader/writer (see mod_package.h). ifdef _WIN32 else endif | `Sha256`, `Member`, `TarIn`, `ns:eod::mods` |
| `runtime/mods/mod_package.h` | .eodmod packages: USTAR archive, member 0 = mod.json, optional preview.png, then content/&lt;path>. Package fingerprint = sha256 of the whole .eodmod file (streamed, 64 KiB buffer). Members car | `Failure`, `ns:eod::mods` |
| `runtime/mods/mod_types.h` | Mod manifest (mod.json, schema 2): the data model shared by packages, the library and the UI. Invariants (enforced by parse_manifest/validate_manifest, mod_package.cpp): | `Kind`, `FileEntry`, `Manifest`, `ns:eod::mods` |
| `runtime/mods/mod_worker.cpp` | Background mod job queue (see mod_worker.h). | `ns:eod::mods` |
| `runtime/mods/mod_worker.h` | Background mod jobs (install a package file, uninstall, clean up old versions). One thread, started on the first job, sleeping on a condition variable; never polls. Jobs are keyed | `JobStatus`, `Worker`, `Hooks`, `Type`, `Job` |

## `runtime/platform/` (16 files)

OS abstractions for SDL3 (primary), POSIX, and Win32.

| File | What It Does | Key Symbols |
| :--- | :--- | :--- |
| `runtime/platform/display_rect.h` | The four original frame codes are kept for recorded GS command streams. A custom ratio carries its reduced numerator and denominator in the frame | `AspectRatio`, `DisplayRect` |
| `runtime/platform/editor_test_startup.h` | Editor test-drive presentation only. Asset loading and native initialization still run in full; readiness follows the ordered native race drawing stream. | `NativeFrameGate`, `State`, `ns:editor_test_startup` |
| `runtime/platform/headless_controller.h` | LiveLink controller input for headless UI verification and agent-driven runs (EOD_VIRTUAL_PADS, src/agent_mcp.cpp). It takes the same HostPadState route as a | `Button`, `TapQueue`, `Tap`, `ns:headless_controller` |
| `runtime/platform/keyboard_input.h` | Keyboard-only PC racing preset. Gamepad mappings are independent. | `Context`, `Binding`, `Mapper`, `ns:keyboard_input` |
| `runtime/platform/pad_script.h` | scripted controller input for automated testing. EOD_PAD_SCRIPT = port 0 (player 1) EOD_PAD_SCRIPT1 = port 1 (player 2) | `PadScriptEntry` |
| `runtime/platform/platform.h` | host OS abstraction (Win32 for the real target, POSIX for development/testing). | `DisplayMode`, `PlatformConfig`, `HostPadState`, `HostFiber`, `DirEntryInfo` |
| `runtime/platform/posix/platform_posix.cpp` | Darwin's Intel fiber backend uses the explicit POSIX ucontext declarations. if defined(__APPLE__) && defined(__x86_64__) && !defined(_XOPEN_SOURCE) | `platform_configure_display()`, `platform_init()`, `platform_shutdown()`, `platform_fatal_message()`, `platform_pump()` |
| `runtime/platform/posix/watch_posix.cpp` | debugging aid (Linux/x86-64): EOD_WATCHW=&lt;EE address> traps every host store to the 16 bytes at that address (page protection | `huge()`, `on_segv()`, `on_trap()`, `debug_watch_init()`, `debug_watch_init()` |
| `runtime/platform/presentation.h` | Per-composed-frame aspect. Only the EE chooses game context; the GS worker receives its snapshot in command order, without reading guest RAM. | `ns:presentation` |
| `runtime/platform/screenshot_size.h` | Defines ScreenshotSize (screenshot size) | `ScreenshotSize` |
| `runtime/platform/sdl3/audio_gain.h` | SPU2 already applies the user's percentage to every mixed sample, shared with the Windows backend. SDL must only mute, never apply it a second time. | — |
| `runtime/platform/sdl3/platform_sdl3.cpp` | window, audio and controllers through SDL3 (macOS; also builds on Linux). Time, fibers, files and the ticker stay in | `ns:frontend` |
| `runtime/platform/sdl3/sdl_input.cpp` | SDL3 game controllers on the two player ports (see sdl_input.h). | `Rumble`, `Buzz`, `ns:sdl_input` |
| `runtime/platform/sdl3/sdl_input.h` | SDL3 game controllers on the two DualShock 2 player ports. Split out of platform_sdl3.cpp so tools/input_test can drive it with SDL | `ns:sdl_input` |
| `runtime/platform/trigger_driving_map.h` | which controller button does what while driving (Config::drive_pad). A place on the controller is a PadButton bit; PAD_L2 and PAD_R2 mean the left and right trigger. The game's own | `DriveSet`, `ns:pad_mapping` |
| `runtime/platform/win32/platform_win32.cpp` | Windows backend (Windows 7 and later). Uses only components that ship with Windows 7: GDI for presentation, waveOut for audio, XInput (loaded dynamically, optional) and the | `XINPUT_GAMEPAD_`, `XINPUT_STATE_`, `XINPUT_VIBRATION_` |

## `runtime/remaster/` (12 files)

Earlier remaster renderer prototype (`graf_loader`, `asset_registry`, `ee_texture_decoder`, `scene_bridge`).

| File | What It Does | Key Symbols |
| :--- | :--- | :--- |
| `runtime/remaster/asset_registry.cpp` | runtime/remaster/asset_registry.cpp Halo 2 Anniversary / Saber3D-style Asset Injection Registry implementation. | `AuthoredMaterialRecord`, `MaterialTableDb`, `Entry`, `ns:remaster` |
| `runtime/remaster/asset_registry.h` | runtime/remaster/asset_registry.h Halo 2 Anniversary / Saber3D-style Asset Injection Registry. Keys every mesh and texture by clean semantic asset_id: | `CpuImageRgba8`, `PbrTextureSet`, `AssetRegistry`, `ns:remaster` |
| `runtime/remaster/ee_texture_decoder.cpp` | runtime/remaster/ee_texture_decoder.cpp Self-contained retail PS2 texture decoder reading directly from EE RAM (*(0x4D2D30)). | `ns:remaster` |
| `runtime/remaster/ee_texture_decoder.h` | runtime/remaster/ee_texture_decoder.h Decodes real retail RGBA8 textures directly from the EE Texture Slot Table (*(0x4D2D30), | `ns:remaster` |
| `runtime/remaster/graf_loader.cpp` | runtime/remaster/graf_loader.cpp Self-contained GRAF + 4SPS geometry loader for the Remaster engine. ZERO #include of runtime/gs/*, runtime/vu/*, or vif_mesh.h. | `WeldKey`, `WeldKeyHash`, `RawTriVertex`, `ns:remaster` |
| `runtime/remaster/graf_loader.h` | runtime/remaster/graf_loader.h Loads static track geometry directly from resident GRAF (0x003D1C18) and embedded mrModel | `LoadedWorld`, `ns:remaster` |
| `runtime/remaster/remaster_renderer.cpp` | runtime/remaster/remaster_renderer.cpp Self-contained Plume Forward+ Linear HDR PBR Renderer (Halo 2 Anniversary / Saber3D architecture). | `Vec3`, `Frustum`, `ns:remaster` |
| `runtime/remaster/remaster_renderer.h` | runtime/remaster/remaster_renderer.h Foundational Forward+ Linear HDR PBR Renderer (Halo 2 Anniversary / Saber3D architecture). | `CsmCascadeSet`, `ns:remaster` |
| `runtime/remaster/scene_bridge.cpp` | runtime/remaster/scene_bridge.cpp Pure EE Scene Graph Bridge — ZERO VU1 / VIF1 / GS dependency. | `CachedModelPart`, `RecordedBonePalette`, `BridgeState`, `ns:remaster` |
| `runtime/remaster/scene_bridge.h` | runtime/remaster/scene_bridge.h Pure EE Scene Graph Bridge (ZERO VU1 / VIF1 / GS dependency). Extracts camera, GRAF environment/lights, static world geometry, dynamic vehicles/props, | `Override`, `ns:editor_environment`, `ns:remaster`, `ns:ee_addr` |
| `runtime/remaster/scene_types.h` | runtime/remaster/scene_types.h Pure semantic 3D scene types for the Halo 2 Anniversary / Saber3D-style Remaster engine. | `PbrVertex`, `MaterialClass`, `PbrMaterial`, `SceneEnvironment`, `SceneCamera` |
| `runtime/remaster/shaders/remaster_pbr.hlsl` | runtime/remaster/shaders/remaster_pbr.hlsl Halo 2 Anniversary / Saber3D-style Forward+ Linear HDR PBR Shaders. | `FrameUBO`, `DrawPC`, `VSIn`, `VSOut`, `CsmVSOut` |

## `runtime/render/` (31 files)

Native Plume Classic & PBR renderer (`plume_device`, `plume_scene`, `native_renderer`, `scene_tap`, `sun_cascades`, `vif_mesh`, HLSL shaders, `material_table.inc`).

| File | What It Does | Key Symbols |
| :--- | :--- | :--- |
| `runtime/render/bootstrap_quad.hlsl` | The retail 0x35BE08 PATH2 quad uses fixed UVs and bilinear CT32 sampling. Match the Vulkan GS frontend's half-pixel offset, UV quantization and | `QuadConstants`, `VOut`, `POut` |
| `runtime/render/cooked_interior.h` | Defines Interior, InteriorPlacement, WorldSubmission, ns:native (cooked interior) | `Interior`, `InteriorPlacement`, `WorldSubmission`, `ns:native` |
| `runtime/render/custom_world_raster.h` | Homogeneous clipping for the legacy GS rasterizer. Plume clips its static mesh on the GPU. | `ClipVertex`, `ClipView`, `Emit`, `ns:native::custom_world` |
| `runtime/render/draw_batcher.h` | R0.2b: Static Mega-VBO + Merged Index Draw Batcher. Pure, deterministic draw-order-preserving batching for Plume flush() and flush_shadows(). | `BatchItemMeta`, `BatchRun`, `BatchScratch`, `ns:native::batch` |
| `runtime/render/editor_environment.h` | Defines Override, ns:editor_environment (editor environment) | `Override`, `ns:editor_environment` |
| `runtime/render/hud_trace.cpp` | see hud_trace.h | `ns:hud_trace` |
| `runtime/render/hud_trace.h` | UI/HUD layer presentation tracer (BUG-013 HUD flicker RCA). The native 2D HUD (KIND_HUD) is drawn into the display buffer (FBP 0) AFTER the | `State`, `ns:hud_trace` |
| `runtime/render/menu_model.cpp` | Implementation of `menu_model.h`: one lit 3D model drawn into a picture the menu shows (runtime/render/menu_model.hlsl). The menu publishes a View; the overlay pass draws it when its texture | `Constants`, `DrawConstants`, `Texture`, `Old`, `Gpu` |
| `runtime/render/menu_model.h` | one lit 3D model drawn into a picture the menu shows (runtime/render/menu_model.hlsl). The menu publishes a View; the overlay pass draws it when its texture kOverlayModelTex (runtime/ui/over | `Image`, `Vertex`, `Material`, `Range`, `Mesh` |
| `runtime/render/menu_model.hlsl` | The menu's 3D car: one lit model on a dark studio floor, drawn into the page's hero picture. | `Scene`, `Draw`, `Surface` |
| `runtime/render/native_feed.cpp` | EE and VIF1 side of the native renderer (native_renderer.h). define XXH_INLINE_ALL | `ns:gs`, `ns:native` |
| `runtime/render/native_modern.hlsl` | 2026 Remaster Linear-HDR PBR & Automotive Shading Engine. Compiled by tools/build_native_shaders.py into native_modern_spv.inc. | `Object`, `AuthoredEnvironment`, `SceneInputs`, `VIn`, `VOut` |
| `runtime/render/native_renderer.cpp` | GS-thread side of the native renderer (native_renderer.h): which GS draws belong to native objects, the objects' GS state, and the plume renderer that draws them. | `FrameStats`, `Parity`, `DropKey`, `DropStat`, `StripDecline` |
| `runtime/render/native_renderer.h` | the native renderer (docs/NATIVE_RENDERER.md, stage R1): the game's queued 3D objects (draw queue 0x34AF98, src/render_queue.cpp) drawn with plume from the game's own data | `Env`, `Vertex`, `Override`, `CustomMap`, `SceneClearTarget` |
| `runtime/render/native_scene_types.h` | Geometry and object data shared by the native game and standalone renderers. | `Vertex`, `EffectBillboard`, `PushConstants`, `ns:native::scene` |
| `runtime/render/native_shaders.hlsl` | the native renderer's PS2 look (docs/NATIVE_RENDERER.md, stage R1). tools/build_native_shaders.py compiles each entry with DXC to SPIR-V (native_shaders_spv.inc, | `Object`, `VIn`, `VOut`, `POut`, `vs_main()` |
| `runtime/render/native_sun_cascades.hlsl` | Native depth-only + alpha-tested foliage caster passes and linear-HDR shadow mask receiver. 2026 UE5-Grade Remaster: Alpha-tested tree/fence dappled shadows + capped-resolution R8 shadow mas | `Constants`, `CasterAteOut` |
| `runtime/render/plume_budget.h` | Pure-C++ Plume S5 memory, shadow-target, scene-capture and VRAM hash-memoization budgets. | `ShadowTargetExtent`, `ShadowPassCoverage`, `SceneCaptureExtent`, `ns:native` |
| `runtime/render/plume_device.cpp` | plume owns the Vulkan instance and device; see plume_device.h. ifdef EOD_PLUME ifdef __APPLE__ | `DeviceRequest`, `ns:plume`, `ns:plume_device` |
| `runtime/render/plume_device.h` | The one Vulkan instance and device, owned by plume (docs/NATIVE_RENDERER.md, stage R0). The Vulkan GS (runtime/gs/vulkan/vk_compat.h) borrows these handles instead of creating | `RenderDevice`, `ns:plume`, `ns:plume_device` |
| `runtime/render/plume_scene.cpp` | Implementation of `plume_scene.h`: Shared Classic/Modern Plume scene pipeline. Callers own the camera, draw list, geometry, textures and presentation or offscreen target. | `ns:native::scene` |
| `runtime/render/plume_scene.h` | Shared Classic/Modern Plume scene pipeline. Callers own the camera, draw list, geometry, textures and presentation or offscreen target. | `StaticQueueProjection`, `PipelineCache`, `ns:native::scene` |
| `runtime/render/scene_tap.cpp` | see scene_tap.h. | `ns:scene_tap` |
| `runtime/render/scene_tap.h` | the native renderer's per-frame input, taken from the game's own render data (docs/NATIVE_RENDERER.md, "Data in"). Filled by the decompiled draw queue (src/render_queue.cpp) | `Object`, `View`, `Frame`, `ns:scene_tap` |
| `runtime/render/static_immediate.h` | Layout written by ImmStatic (0x361C98) and updated per emitted vertex (0x364BC8). | `StaticImmediateChunk`, `ns:native` |
| `runtime/render/sun_cascades.h` | Fixed camera-relative directional shadow volumes and native depth reprojection. | `Box`, `View`, `Reprojection`, `Bounds`, `ns:native::sun_cascades` |
| `runtime/render/vif_mesh.cpp` | see vif_mesh.h and docs/VIF_MESH_DECODER.md. The VIF interpreter follows tools/vif_mesh.py run_vif/decode_part step for step (including its | `Decoder`, `Emit`, `BatchEmitter`, `ns:vifmesh` |
| `runtime/render/vif_mesh.h` | decodes EOD model geometry (4SPS parts: prebuilt VIF1 streams for the VU1 model programs) into renderer-ready meshes. C++ port of tools/vif_mesh.py; format and evidence in | `Status`, `Vertex`, `Attr`, `Skin`, `Batch` |
| `runtime/render/visual_inspector.cpp` | Pure C++20 F9 In-Game Visual & Geometry Inspector. | `Glyph5x7`, `ns:visual_inspector` |
| `runtime/render/visual_inspector.h` | Pure C++20 F9 In-Game Visual & Geometry Inspector. Click any 3D surface, car, track mesh, or HUD/UI widget to dump | `UiRect`, `InspectHit`, `ZFightingPair`, `ZFightingSummary`, `CaptureReport` |
| `runtime/render/world_visibility.h` | if defined(__aarch64__) \|\| defined(_M_ARM64) define EOD_VIS_SIMD_NEON 1 elif defined(__SSE2__) \|\| defined(_M_X64) \|\| (defined(_M_IX86_FP) && _M_IX86_FP >= 2) | `Vec3`, `Frustum`, `Result`, `ns:world_visibility` |

## `runtime/ui/` (59 files)

Unified Play Hub & Paint Shop UI screens (complete replacement for all legacy PS2 retail menus).

| File | What It Does | Key Symbols |
| :--- | :--- | :--- |
| `runtime/ui/board.cpp` | see board.h. | `ns:board` |
| `runtime/ui/board.h` | draws a menu page from a description, and moves the selection in it by controller, keyboard and mouse. menu_screens.cpp describes every page that is not Home, Quick Race, Dares or the Worksh | `Item`, `Group`, `Words`, `Box`, `Screen` |
| `runtime/ui/crisp.cpp` | see crisp.h. if defined(__ARM_NEON) \|\| defined(__aarch64__) | `FaceFile`, `Candidate`, `Letters`, `ns:crisp`, `ns:tt` |
| `runtime/ui/crisp.h` | the drawing kit for full-screen menus: type, pictures, shadows and motion at browser quality. - Text is rasterized at the exact pixel size it is shown at (never one big atlas shrunk), with C | `Face`, `Style`, `Shadow`, `Glide`, `ns:crisp` |
| `runtime/ui/dares_page.cpp` | see dares_page.h. | `View`, `Tile`, `Shelf`, `Row`, `DaresPage` |
| `runtime/ui/dares_page.h` | Dares, Feats and Lost Events as one full-screen place: the shelves, setting a dare up, choosing one for a lobby, and how it went. Look: page_kit.h. What it shows and starts: src/special_even | `ns:dares_page` |
| `runtime/ui/event_pictures.cpp` | Implementation of `event_pictures.h`: every dare and every kind of event has a picture of its own: a still of the original event films on the player's disc ("film:&lt;FILE>@&lt;byte>", track_film: | `Pick`, `ns:event_pictures` |
| `runtime/ui/event_pictures.h` | every dare and every kind of event has a picture of its own: a still of the original event films on the player's disc ("film:&lt;FILE>@&lt;byte>", track_film::still), or a photo taken in the game | `ns:event_pictures` |
| `runtime/ui/frontend.cpp` | the front end's model (see frontend.h). | `ns:frontend` |
| `runtime/ui/frontend.h` | what the menu knows and does: settings, mods, set-up of a race, online play. No ImGui and no OS calls. The pages (play_ui, menu_screens, race_screens, online_screens) draw themselves and ask | `ImDrawList`, `GametypeConfig`, `Tab`, `Glyphs`, `Input` |
| `runtime/ui/local_play.cpp` | see local_play.h. | `ns:frontend` |
| `runtime/ui/local_play.h` | local split-screen seats: "Press A to join" seat screen and the mid-match controller watch. Pure model (no OS, no ImGui): fed per-device button edges each frame; unit-tested by tests/fronten | `PadType`, `SeatFrame`, `SeatJoin`, `Seat`, `Result` |
| `runtime/ui/menu_input.h` | controller edges for the front end (header-only, unit-tested). Start+Select (pressed together, in either order) toggles the menu. (L3+R3 is | `PadFrame`, `PadEdges`, `ns:menu_input` |
| `runtime/ui/menu_pictures.cpp` | see menu_pictures.h. EOD_MENU_PICTURES is the folder, EOD_MENU_PICTURE_LIST the list made from it (CMakeLists.txt). | `ns:menu_pictures` |
| `runtime/ui/menu_pictures.h` | the menu's own pictures (runtime/ui/pictures/*.jpg), built into the program. | `ns:menu_pictures` |
| `runtime/ui/menu_screens.cpp` | see menu_screens.h. The words and the order are docs/mockups/unified_ui/to-build/index.html. | `Screens`, `Keep`, `ns:menu_screens` |
| `runtime/ui/menu_screens.h` | every menu page that is not Home, Quick Race, Dares or the Workshop, described for board.h. | `ns:menu_screens` |
| `runtime/ui/mod_manager.cpp` | see mod_manager.h. | `ns:frontend` |
| `runtime/ui/mod_manager.h` | what the menus do with mods outside the Workshop: the order they load in, bringing files in and out, installs that are running, and what came from online lobbies. No drawing: Mod settings (m | `ModManager`, `Received`, `ns:frontend` |
| `runtime/ui/online_screens.cpp` | see online_screens.h. What it shows comes from game_frontend::Snapshot; what it does are game_frontend::Command. The words and the order are docs/mockups/unified_ui/to-build/index.html (mult | `OnlineError`, `Who`, `Online`, `Place`, `ns:online_screens` |
| `runtime/ui/online_screens.h` | Multiplayer: the lobby list, joining, the lobby itself, chat, and the menu over an online race. | `ns:online_screens` |
| `runtime/ui/overlay.cpp` | Win32 plumbing of the in-game front end (see overlay.h): window messages to the shared menu (overlay_core.cpp) and the platform hooks it calls. | `build_key_map()`, `overlay_wndproc()`, `overlay_platform_pad()`, `overlay_platform_keys_held()`, `win32_sdl_device()` |
| `runtime/ui/overlay.h` | the in-game front end (recomp settings, mods, online setup) and the frame-rate counter, drawn with Dear ImGui draw lists over the game. | `OverlayVertex`, `OverlayCmd`, `OverlayDraw`, `OverlayTexture`, `Command` |
| `runtime/ui/overlay_core.cpp` | the platform-independent half of the in-game front end (see overlay.h): ImGui context, fonts, textures, controller/keyboard/mouse | `PaintPartTarget`, `f_00176710`, `f_001766F8`, `f_002E2EC8`, `f_002E1D18` |
| `runtime/ui/page_kit.cpp` | see page_kit.h. | `Drawn`, `ns:page_kit` |
| `runtime/ui/page_kit.h` | what every full-screen menu page shares: the look (docs/mockups/workshop/README.md), button prompts, the picture behind the page, tabs, dialogs, toasts, the selection ring and the "Starting | `Key`, `Option`, `Dialog`, `Area`, `Kit` |
| `runtime/ui/paint_gallery_preferences.h` | Defines ns:paint_gallery_preferences (paint gallery preferences) | `ns:paint_gallery_preferences` |
| `runtime/ui/paint_place_view.cpp` | see paint_place_view.h. | `ns:paint_place` |
| `runtime/ui/paint_place_view.h` | what stands around the car in the Paint Shop and Garage (docs/mockups/paint_shop/README.md): `draw` while a vinyl is being placed (the sides of the car are the tabs, the values stand along t | `Tile`, `State`, `Button`, `Page`, `Control` |
| `runtime/ui/paint_shop_desktop.h` | ifdef _WIN32 else | `ns:paint_shop_desktop` |
| `runtime/ui/paint_shop_input.h` | Defines Mode, CancelScope, Widget, Region (paint shop input) | `Mode`, `CancelScope`, `Widget`, `Region`, `ns:paint_shop_input` |
| `runtime/ui/paint_shop_reference_cards.h` | Reference 12 and 21 use 1920 x 1080 coordinates relative to the dock (20,738). Native UI wrapper callbacks own input/focus and action registration. | `Button`, `SetLabel`, `Select`, `Hover`, `Card` |
| `runtime/ui/paint_shop_reference_color.h` | Defines Channel, Color, ns:paint_shop_reference_color (paint shop reference color) | `Channel`, `Color`, `ns:paint_shop_reference_color` |
| `runtime/ui/paint_ui_anim.h` | Retained per-widget animation state for ImGui Paint Shop. Lightweight, zero-allocation steady state, ticked once per frame by io.DeltaTime. | `WidgetAnim`, `AnimBank`, `ns:paint_ui` |
| `runtime/ui/paint_ui_assets.h` | Auto-generated single-exe embedded brushed-chrome crest sprite. All other HUD elements use resolution-independent ImDrawList vector geometry. | `ns:paint_ui_assets` |
| `runtime/ui/paint_ui_icons.h` | Defines ns:paint_ui::kit (paint ui icons) | `ns:paint_ui::kit` |
| `runtime/ui/paint_ui_kit.h` | Zero-chrome resolution-independent ImDrawList widgets matching the approved Garage Bay 03 Paint Shop visual direction. | `ControlTone`, `ns:paint_ui::kit` |
| `runtime/ui/paint_ui_samples.h` | Defines ns:paint_ui::kit (paint ui samples) | `ns:paint_ui::kit` |
| `runtime/ui/paint_ui_surfaces.h` | Generated by tools/embed_paint_ui_assets.py. | `ns:paint_ui_assets` |
| `runtime/ui/paint_ui_tokens.h` | Design tokens for the zero-chrome EoD Paint Shop HUD. Single source of truth for palette, spacing grid, radii, alpha tiers, and timings. | `ns:paint_ui::tokens` |
| `runtime/ui/play_ui.cpp` | see play_ui.h. | `Words2`, `RuleWords`, `ns:play_ui` |
| `runtime/ui/play_ui.h` | HOME and QUICK RACE as one full-screen place: the race being set up, the choosers for track, mode and car, custom rules and the split-screen seats. The design is docs/mockups/main_menu/READM | `ns:play_ui` |
| `runtime/ui/quick_eve.cpp` | see quick_eve.h. | `ns:quick_eve` |
| `runtime/ui/quick_eve.h` | an Eve of Destruction outside Career: several events on one track, one after the other, with points for every finishing place. The pages are in race_screens.cpp; Quick Race (play_ui.cpp) sta | `Stage`, `Night`, `Eve`, `ns:quick_eve` |
| `runtime/ui/race_screens.cpp` | see race_screens.h. The words and the order are docs/mockups/unified_ui/to-build/index.html (career, saves, eves, whichcar, pause, pnet, pcareer, results, first, find, install, fault, lostPa | `Spot8`, `RacePages`, `Show`, `ns:race_screens` |
| `runtime/ui/race_screens.h` | the pages around driving: Career and its saves, Pause, the Eve choice, results, the first start, a lost controller and faults. | `Label`, `Area`, `Ending`, `Said`, `ns:race_screens` |
| `runtime/ui/results_screen.cpp` | state and input of the Unified UI results view (see results_screen.h). | `ns:unified_results` |
| `runtime/ui/results_screen.h` | the Unified UI end-of-event results view (every car, 1..battle_layout::kMaxCars). Replaces the retail post-race screen ("You Finished Nth In The Event / Continue / View Replay"), whose | `Input`, `Status`, `Entry`, `Kind`, `RaceResults` |
| `runtime/ui/screen_kit.h` | what the described pages (menu_screens.cpp, online_screens.cpp) share: setting lines, writing with the on-screen keyboard, button names, and the steps of one frame. | `Spotted`, `ScreenPage`, `Typing`, `ns:screen_kit` |
| `runtime/ui/setup_screen.cpp` | see setup_screen.h. The words and the order are docs/mockups/first_run/current/index.html. | `Listing`, `SetupPage`, `ns:setup_screen` |
| `runtime/ui/setup_screen.h` | the first start: getting the game's files from a copy the player has (docs/mockups/first_run). Shown while Menu::error_offers_disc(). Choosing sets Effects::choose_disc; the overlay runs the | `Job`, `Host`, `ns:setup_screen` |
| `runtime/ui/track_film.cpp` | Implementation of `track_film.h`: the game's own fly-by film of each track (DATA/VIDEO/&lt;TRACK>.M2V), playing in the menu. Decoded and enlarged on a background thread; nothing runs while nobo | `VlcCode`, `Entry`, `Table`, `Decoder`, `ns:track_film` |
| `runtime/ui/track_film.h` | the game's own fly-by film of each track (DATA/VIDEO/&lt;TRACK>.M2V), playing in the menu. Decoded and enlarged on a background thread; nothing runs while nobody asks for a picture. | `Decoder`, `Picture`, `Bits`, `ns:track_film` |
| `runtime/ui/ui_art.cpp` | see ui_art.h. | `ns:ui_art` |
| `runtime/ui/ui_art.h` | the game's own front-end art and menu sounds, decoded at runtime from the player's disc (DATA/RES/UIACTION.RES). Nothing is committed or cached: | `Image`, `Archive`, `Entry`, `Sprite`, `Spr` |
| `runtime/ui/ui_preview.cpp` | see ui_preview.h. | `Index`, `Inflate`, `Huff`, `ns:ui_preview` |
| `runtime/ui/ui_preview.h` | pictures for the online lobby, decoded at runtime from the player's own disc (nothing is stored or committed): | `Pic`, `ns:ui_preview` |
| `runtime/ui/workshop_ui.cpp` | see workshop_ui.h. | `Cell`, `Row`, `Workshop`, `ns:workshop_ui` |
| `runtime/ui/workshop_ui.h` | the Workshop: a full-screen place on the hub's MODS tab (docs/WORKSHOP_SPEC.md section 4). Data and downloads: src/workshop_service.h. Drawing kit: crisp.h. Layout is in units of a 1080-unit | `ns:workshop_ui` |

## `runtime/vfs/` (4 files)

Layered Virtual File System (`layered_vfs`) mounting retail disc archives underneath enabled `.eodmod` overlays and custom maps.

| File | What It Does | Key Symbols |
| :--- | :--- | :--- |
| `runtime/vfs/custom_map.cpp` | ifdef __APPLE__ elif defined(_WIN32) else endif | `ns:eod::vfs` |
| `runtime/vfs/custom_map.h` | Defines MapSpawn, CustomMap, MapHashPolicy, ns:eod::vfs (custom map) | `MapSpawn`, `CustomMap`, `MapHashPolicy`, `ns:eod::vfs` |
| `runtime/vfs/layered_vfs.cpp` | Thread-safe live hot-mountable 4-layer VFS implementation. | `ns:eod::vfs` |
| `runtime/vfs/layered_vfs.h` | Live hot-mountable 4-layer virtual filesystem for Eve of Destruction. | `CustomMap`, `Layer`, `LayeredVfs`, `MountSlot`, `ns:eod::vfs` |

## `runtime/vu/` (9 files)

PlayStation 2 Vector Unit (VU0/VU1) and VIF unpack emulation (bypassed when Native Plume draws objects directly).

| File | What It Does | Key Symbols |
| :--- | :--- | :--- |
| `runtime/vu/reference_control.cpp` | COP2 control accesses for reference and development builds. | `vu_reference_control_access()`, `float_bits()` |
| `runtime/vu/scene_capture.cpp` | see scene_capture.h. Format (little endian): "EODSCN01", then records &#123;u32 tag, u32 bytes, payload&#125;: 'VBLK' u64 frame | `ns:scene_capture` |
| `runtime/vu/scene_capture.h` | EOD_SCENE_CAPTURE: records the VU1 inputs and GS packets of a few frames so an external renderer can rebuild the 3D scene | `VUState`, `ns:scene_capture` |
| `runtime/vu/scene_emit.cpp` | see scene_emit.h. Producer stream (little endian): "EODEMIT1", then records &#123;u32 tag, u32 bytes, payload&#125;: 'GEOM' u64 id, u32 n, u32 0, then n x &#123;f32 x, y, z, s, t; u8 a, b, c, flags&#125; | `Batch`, `ns:scene_emit` |
| `runtime/vu/scene_emit.h` | EOD_SCENE_EMIT: the decoded-batch emitter (docs/SCENE_CAPTURE.md, "Decoded-batch emitter"). Each frame it emits the game's 3D scene as a modern | `VUState`, `ns:scene_emit` |
| `runtime/vu/unretired.cpp` | Release-only fault entries. Generated code can still name an unconverted guest producer. Include the EE caller and exact operation when one executes. | `vu_reject_launch()` |
| `runtime/vu/vif.cpp` | VIF0/VIF1 command processors. Words arriving through DMA or the FIFOs are queued until a complete command (code + payload) is available, then executed. Micro programs | `Vif` |
| `runtime/vu/vif.h` | VIF0/VIF1 command processors. | `VUState`, `WorldTextureLod`, `QueueDentChunk`, `ns:native` |
| `runtime/vu/vu.cpp` | Vector Unit interpreter (VU0 macro + micro mode, VU1 micro mode). Instruction pairs execute as on hardware: the upper (FMAC) result is | `Scoreboard`, `Ctx` |
