---
id: "01-decompiling-with-eod-diff"
title: "Guide: Decompiling a `SLUS_209.10` Function with `EOD_DIFF=1`"
sidebar_position: 1
description: "Exact step-by-step recipe to replace a statically recompiled MIPS R5900 function (`gen/rec_*.c`) with clean portable C++20 in `src/decomp_*.cpp` and prove **0-mismatch bit-exact equivalence** on live gameplay."
tags: ["authored-code-verified", "guides"]
---

# Guide: Decompiling a `SLUS_209.10` Function with `EOD_DIFF=1`

> **What this page is:** Exact step-by-step recipe to replace a statically recompiled MIPS R5900 function (`gen/rec_*.c`) with clean portable C++20 in `src/decomp_*.cpp` and prove **0-mismatch bit-exact equivalence** on live gameplay.
> **Applies to:** `eod-recomp` (`main`).
> **Primary source files:** `runtime/core/diff_harness.h`, `runtime/core/diff_harness.cpp`, `config/hle.txt`, `config/symbols.txt`, `src/decomp_*.{h,cpp}`.
> **Prerequisites:** [Quick-Start Build](../01-start-here/04-quick-start-build.md).

## How `EOD_DIFF` Works

`diff_run(addr, replacement, f_XXXXXXXX_orig, flags)` executes **both** the recompiled MIPS original and your C++ replacement from the exact same captured guest state, then compares every caller-observable output:
- Return registers (`$v0`, plus `$v1`/`$f0` when `kDiffRet64` / `kDiffFloatRet` is set) and callee-saved registers (`$s0–$s7`, `$gp`, `$sp`, `$fp`, `$ra`, `$f20–$f31`).
- Guest RAM (low `EOD_DIFF_RAM_MB`, default `64 MB`, plus live stack above `$sp`), EE scratchpad, and VU0 registers/memory.
- **Safety guarantee:** The original's output is always kept during comparison, so a mismatch is logged immediately without corrupting or crashing the running game. Host timestamps (`TimerGetMs` `0x00337718`) are frozen via `diff_frozen_time_us()`.

## Step 1: Register the Function as `wrap` in `config/hle.txt`

Never use `replace` until `EOD_DIFF=1` proves zero mismatches. Registering `wrap` causes `tools/recomp.py` to rename the recompiled function to `f_XXXXXXXX_orig` so both versions exist in the binary:

```text
# config/hle.txt
0018C6B8 wrap     # CarDentBone as readable C++ (src/decomp_vehicle_interactions.cpp; EOD_DIFF)
```

Also record the verified function name in `config/symbols.txt`:

```text
# config/symbols.txt
0018C6B8 CarDentBone [V]  # Deforms Bone.mvl dents & propagates across spring links
```

## Step 2: Implement the Replacement and Wire `diff_run()`

Write the portable C++ implementation using EE FPU helpers (`fadd_ps2`, `fmul_ps2`, `ee_r32`, `ee_w32`) so floating-point rounding and guest memory writes match PS2 hardware bit-for-bit:

```cpp
// src/decomp_example.cpp
#include "core/cpu.h"
#include "core/diff_harness.h"
#include "core/memory.h"

extern "C" void f_0018C6B8_orig(void);

static void car_dent_bone_cpp(void) {
    const uint32_t car = arg_u32(0);
    const uint32_t bone_idx = arg_u32(1);
    // ... exact portable C++ translation of 0x0018C6B8 ...
    // If host-side bookkeeping runs here, guard it with:
    // if (!diff_in_original_side()) { /* host-only hooks */ }
}

extern "C" void f_0018C6B8(void) {
    // Pass kDiffFloatRet for float returns ($f0) or kDiffRet64 for 64-bit returns ($v0:$v1)
    diff_run(0x0018C6B8, car_dent_bone_cpp, f_0018C6B8_orig, 0);
}
```

### Important Invariants & Traps
- **No direct hardware kicks inside a diffed function:** Do not issue DMA kicks, GS/VIF writes, or IOP syscalls inside a function verified with `diff_run()`.
- **Guard host-only side effects:** While comparing, nested wrapped calls run twice (once for original, once for replacement). Check `diff_in_original_side()` to avoid double-advancing host-side state.
- **VU0 scratch omission:** If your C++ replacement skips writing dead VU0 VF scratch registers, call `diff_retire_vu0_scratch(mask)` for that comparison.
- **Keep exact nested call order:** Make the same guest calls in the same order with the same stack frame and arguments so sub-callees observe identical RAM.

## Step 3: Regenerate, Rebuild & Run Live `EOD_DIFF` Verification

```sh
# 1. Regenerate gen/ wrappers for the new wrap entry
python3 tools/recomp.py

# 2. Rebuild build/eod
cmake --build build --target eod

# 3. Verify a single function (or comma-separated list, or EOD_DIFF=all) on live gameplay
EOD_DIFF=0018C6B8 ./build/eod

# Optional: deterministic replay (re-run each checked call 3x from the exact entry state)
EOD_DIFF=0018C6B8 EOD_DIFF_REPLAY=0018C6B8:3 EOD_DIFF_EVERY=1 ./build/eod
```

Check stderr at exit for the `[diff]` summary (`diff_report()`): `mismatches=0` confirms bit-exact parity. Once verified across multiple tracks/modes, add a unit test under `tools/tests/decomp_*_test.cpp` and register it in `CMakeLists.txt`.

## Next Steps

- **Verify your decomp changes automatically in live races →** [Guide: Automated QA with MCP](02-automated-qa-with-mcp.md)
- **See all 34 decompiled modules & 356 symbols →** [Decompiled Modules & Symbols Reference](../05-reference/05-decomp-modules-and-symbols.md)
