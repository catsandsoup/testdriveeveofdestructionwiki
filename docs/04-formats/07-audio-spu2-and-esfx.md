---
id: "07-audio-spu2-and-esfx"
title: "Proprietary Format: PS2 SPU2 ADPCM, `SFX0`, `SPEECH.BNK`, `.pss` & ESFX"
sidebar_position: 7
description: "Binary audio format reference for PlayStation 2 SPU2 ADPCM hardware-filtered sound blocks, `SFX0` sound effects, `SPEECH.BNK` voice banks, `.pss` MPEG-2 streams, and NASCAR `ns*.ens` ESFX engine audio profiles."
tags: ["authored-code-verified", "formats"]
---

# Proprietary Format: PS2 SPU2 ADPCM, `SFX0`, `SPEECH.BNK`, `.pss` & ESFX

> **What this page is:** Binary audio format reference for PlayStation 2 SPU2 ADPCM hardware-filtered sound blocks, `SFX0` sound effects, `SPEECH.BNK` voice banks, `.pss` MPEG-2 streams, and NASCAR `ns*.ens` ESFX engine audio profiles.
> **Applies to:** `SLUS_209.10`, `eod-recomp` (`main`).
> **Primary source files:** `tools/audio.py`, `runtime/iop/spu2.cpp`, `src/hle_nascar_audio.{h,cpp}`, `src/nascar_engine_audio.h`.

## 1. PS2 SPU2 16-Byte ADPCM Block Format (`tools/audio.py`, `runtime/iop/spu2.cpp`)

Every retail sound effect and speech sample uses Sony's hardware 16-byte SPU2 ADPCM blocks (encoding 28 16-bit PCM samples per 16 bytes — 3.5× compression):

| Byte Offset | Size | Field | Meaning |
| :--- | :---: | :--- | :--- |
| `0x00` | `1` | `shift_filter` | Low nibble (`0..12`) = right-shift factor; high nibble (`0..4`) = hardware IIR predictor filter index (`K_FILTER`) |
| `0x01` | `1` | `flags` | Bit `0` = loop end; bit `1` = loop repeat; bit `2` = loop start |
| `0x02..0x0F` | `14` | `nibbles[14]` | 28 signed 4-bit ADPCM deltas (low nibble first, then high nibble) |

Hardware filter table matches `runtime/iop/spu2.cpp` and `tools/audio.py`:
- Filter `0`: `(0, 0)`
- Filter `1`: `(60/64, 0)`
- Filter `2`: `(115/64, -52/64)`
- Filter `3`: `(98/64, -55/64)`
- Filter `4`: `(122/64, -60/64)`

## 2. Game Audio Containers & Custom Soundtracks

| Format | Extension | Tool / Runtime Support |
| :--- | :--- | :--- |
| **`SFX0` Sound Effects** | `.sfx` | Full bidirectional decompiler & compiler (`.sfx ↔ .wav`) via `tools/audio.py` |
| **Speech Sound Banks** | `SPEECH.BNK` | Extracts all clips to `.wav` + `manifest.json` and recompiles back to `.bnk` via `tools/audio.py` |
| **Streamed Music / FMV** | `.pss` | MPEG-2 / PSS audio stream extraction (`.pss → .wav`) via `tools/audio.py` |
| **Custom PC Soundtrack** | `.mp3`, `.aac`, `.flac`, `.wav` | Native host playback with independent music volume slider and shuffled 10% menu music default (`runtime/ui/`) |
| **NASCAR ESFX Profiles** | `ns*.ens` + `.sfx` | Multi-gear RPM-pitched engine voice state loaded by `src/hle_nascar_audio.{h,cpp}` (`0x0023C400`, `0x0023C8D0`) |

```sh
# Decompile or recompile retail SPU2 audio assets
python3 tools/audio.py --help
```

## Next Steps

- **Continue Track 4 →** [Mods (`.eodmod` v2), Liveries (`paint_network_raster`) & Saves (`.eodsave`)](08-mods-liveries-and-saves.md)
