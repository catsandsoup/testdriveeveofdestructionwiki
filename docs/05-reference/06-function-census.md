---
id: "06-function-census"
title: "SLUS_209.10 Static Function Census (13,890 Functions)"
sidebar_position: 6
description: "Address-space map of every statically recompiled MIPS R5900 function in `SLUS_209.10` (`gen/funcs.h`) grouped into 64 KiB buckets alongside symbol, HLE, and portable C++ decomp coverage."
tags: ["extracted-from-code", "reference"]
---

# SLUS_209.10 Static Function Census (13,890 Functions)

> **What this page is:** Address-space map of every statically recompiled MIPS R5900 function in `SLUS_209.10` (`gen/funcs.h`) grouped into 64 KiB buckets alongside symbol, HLE, and portable C++ decomp coverage.
> **Applies to:** `SLUS_209.10` / `eod-recomp` (`main`).
> **Related:** [Decompiled Modules & Symbols](05-decomp-modules-and-symbols.md) · [Decompiling with EOD_DIFF](../02-guides/01-decompiling-with-eod-diff.md)

| Metric | Value |
| :--- | ---: |
| Total lifted functions (`gen/funcs.h`) | 13,481 (`0x00100000`–`0x003BBD48`) |
| Named symbols (`config/symbols.txt`) | 356 |
| HLE `wrap` / `replace` hooks | 405 wrap / 29 replace |
| Referenced in `src/decomp_*.cpp` | 650 |

## Coverage by 64 KiB Code Region

| Address Range | Total Functions | Named Symbols | HLE `wrap` | HLE `replace` | In `decomp_*` |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `0x00100000`–`0x0010FFFF` | 247 | 3 | 4 | 0 | 8 |
| `0x00110000`–`0x0011FFFF` | 349 | 9 | 18 | 0 | 54 |
| `0x00120000`–`0x0012FFFF` | 424 | 16 | 23 | 15 | 55 |
| `0x00130000`–`0x0013FFFF` | 463 | 3 | 5 | 0 | 27 |
| `0x00140000`–`0x0014FFFF` | 321 | 0 | 23 | 0 | 41 |
| `0x00150000`–`0x0015FFFF` | 341 | 1 | 5 | 0 | 14 |
| `0x00160000`–`0x0016FFFF` | 432 | 10 | 20 | 0 | 23 |
| `0x00170000`–`0x0017FFFF` | 380 | 19 | 42 | 0 | 70 |
| `0x00180000`–`0x0018FFFF` | 193 | 11 | 15 | 0 | 29 |
| `0x00190000`–`0x0019FFFF` | 285 | 2 | 6 | 0 | 9 |
| `0x001A0000`–`0x001AFFFF` | 304 | 1 | 6 | 0 | 9 |
| `0x001B0000`–`0x001BFFFF` | 348 | 8 | 12 | 0 | 29 |
| `0x001C0000`–`0x001CFFFF` | 89 | 1 | 2 | 0 | 2 |
| `0x001D0000`–`0x001DFFFF` | 271 | 3 | 26 | 0 | 35 |
| `0x001E0000`–`0x001EFFFF` | 105 | 3 | 3 | 0 | 4 |
| `0x001F0000`–`0x001FFFFF` | 110 | 0 | 0 | 0 | 2 |
| `0x00200000`–`0x0020FFFF` | 227 | 6 | 7 | 0 | 21 |
| `0x00210000`–`0x0021FFFF` | 319 | 16 | 14 | 1 | 25 |
| `0x00220000`–`0x0022FFFF` | 424 | 4 | 26 | 0 | 27 |
| `0x00230000`–`0x0023FFFF` | 385 | 2 | 2 | 0 | 14 |
| `0x00240000`–`0x0024FFFF` | 109 | 0 | 0 | 0 | 0 |
| `0x00250000`–`0x0025FFFF` | 275 | 0 | 1 | 0 | 8 |
| `0x00260000`–`0x0026FFFF` | 287 | 0 | 2 | 0 | 11 |
| `0x00270000`–`0x0027FFFF` | 354 | 1 | 1 | 0 | 6 |
| `0x00280000`–`0x0028FFFF` | 237 | 0 | 0 | 0 | 0 |
| `0x00290000`–`0x0029FFFF` | 386 | 0 | 0 | 0 | 5 |
| `0x002A0000`–`0x002AFFFF` | 361 | 3 | 6 | 0 | 10 |
| `0x002B0000`–`0x002BFFFF` | 382 | 2 | 2 | 0 | 4 |
| `0x002C0000`–`0x002CFFFF` | 445 | 5 | 3 | 0 | 14 |
| `0x002D0000`–`0x002DFFFF` | 344 | 3 | 4 | 2 | 14 |
| `0x002E0000`–`0x002EFFFF` | 407 | 14 | 11 | 2 | 18 |
| `0x002F0000`–`0x002FFFFF` | 215 | 0 | 0 | 1 | 0 |
| `0x00300000`–`0x0030FFFF` | 353 | 1 | 7 | 0 | 7 |
| `0x00310000`–`0x0031FFFF` | 233 | 0 | 0 | 0 | 0 |
| `0x00320000`–`0x0032FFFF` | 238 | 4 | 4 | 0 | 2 |
| `0x00330000`–`0x0033FFFF` | 476 | 6 | 6 | 8 | 11 |
| `0x00340000`–`0x0034FFFF` | 259 | 26 | 32 | 0 | 10 |
| `0x00350000`–`0x0035FFFF` | 302 | 23 | 23 | 0 | 10 |
| `0x00360000`–`0x0036FFFF` | 280 | 35 | 35 | 0 | 4 |
| `0x00370000`–`0x0037FFFF` | 267 | 3 | 3 | 0 | 0 |
| `0x00380000`–`0x0038FFFF` | 373 | 4 | 4 | 0 | 2 |
| `0x00390000`–`0x0039FFFF` | 240 | 1 | 1 | 0 | 6 |
| `0x003A0000`–`0x003AFFFF` | 345 | 1 | 1 | 0 | 10 |
| `0x003B0000`–`0x003BFFFF` | 296 | 0 | 0 | 0 | 0 |
