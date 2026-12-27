---
id: "VALT_AND_MOD_FORMATS"
title: "VALT Tuning Schema, Mod Packages (`.eodmod`), Saves & Low-Level Formats"
tags: ["extracted-from-code", "file-formats", "retail"]
---

# VALT Tuning Schema, Mod Packages (`.eodmod`), Saves & Low-Level Formats

Deep format specifications extracted directly from `tools/formats/valt_schema_rules.py`, `runtime/mods/mod_types.h`, `runtime/mods/mod_package.h`, `runtime/core/eodsave.h`, and `tools/{rst0,trk,modl,vif_mesh,tex,audio,valt,world_graf,world_collision}.py`.

## 1. `.eodmod` Package & Manifest Format (Schema v2)

Defined in `runtime/mods/mod_types.h` and `runtime/mods/mod_package.h`:

- **Container:** Deterministic USTAR tar archive (`mtime = 0` on all members so identical inputs produce byte-identical packages).
- **Member Order:** Member 0 = `mod.json` (UTF-8 manifest, `schema = 2`), optional `preview.png`, followed by sorted `content/<relative_path>` payload entries.
- **Identity & Integrity:** `id` = 32 lowercase hex chars (permanent across versions); package fingerprint = streamed SHA-256 of the entire `.eodmod` file; every `files[]` entry stores relative forward-slash path, byte size, and 64-char SHA-256.
- **Safety Limits:** Maximum `100,000` files (`kMaxFiles`) and `8 GiB` (`kMaxTotalBytes`) per package; rejects `..` traversal, absolute/drive paths, symlinks, and unlisted members (atomic extract with rollback on failure).
- **Mod Kinds:** `track`, `car`, `skin`, `mode`, `gameplay`, `texture`, `music`, `audio`, `interface`. Cosmetic kinds (`skin`, `texture`, `music`, `audio`, `interface`) remain mountable even when "Allow gameplay mods" is disabled.
- **Retail Asset References:** `retail_refs[]` lists SHA-256 digests of retail disc files a mod depends on—retail assets are never bundled inside `.eodmod` packages.

## 2. PS2 Memory Card Save Format (`.eodsave` / `HSCM` v3)

Defined in `runtime/core/eodsave.h` (`BASLUS-20910DRIVEN/BASLUS-20910DRIVEN`):

```text
eodsave.h - the game's memory card save file (BASLUS-20910DRIVEN/BASLUS-20910DRIVEN):
reading, editing a few known values and writing it back with a valid checksum.

Layout: a 0x90-byte header ("HSCM", version 3, header size, payload size,
checksum, section count, then tag/version/size per section) followed by the
sections in order. Sections: OPTs (the game's named settings), Idnt
(player names), Chmp, Rep0 (reputation), Feat, MVid, Crer (career: money at
+0x84, a copy of the upgrades data from +0x80 and of the standings from
+0xCE8), CCar and Pant (paint jobs).
```

## 3. Low-Level Format Tool Specifications (`tools/*.py`)

### `tools/rst0.py`

```text
0TSR archive container unpacker and repacker for Test Drive: Eve of Destruction (PS2 / Xbox).

Handles .car, .res, and .trk files.
Computes bit-exact CRCs using the game's polynomial and table at f_00135FC8.
```

### `tools/trk.py`

```text
Track archive, geometry, collision, and AI tool for Test Drive: Eve of Destruction.

Supported inspection and serialization tools:
1. Track container archives (.trk <-> directory with rst0).
2. AI racing lines and splines (.ild <-> JSON / Wavefront OBJ line tracks).
3. Unverified fixed-stride SOL record inspection (.sol -> JSON / OBJ values).
4. Track retexturing and asset manipulation.
```

### `tools/modl.py`

```text
MODL (3D Model v9) parser and manipulator for Test Drive: Eve of Destruction.

Inspects, decompiles, and updates PS2 SPS4/VIF mesh models (.mod).
Supports retexturing and metadata/bounding-box inspection. OBJ export contains
only the model bounds; VIF mesh decoding and geometry compilation are not implemented.
```

### `tools/vif_mesh.py`

```text
MODL v9 (Monster Games PS2 engine: TDEOD 2004 / NASCAR Dirt to Daytona 2002)
VIF geometry decoder + OBJ/MTL exporter + tiny software renderer.

Pure Python 3 (no numpy). Run with `python3 -I` on untrusted disc data.

File layout (both games)
------------------------
0x00 u32 sub_version          0x04 u32 header size (0x58)
0x08 u32 1                    0x0C u32 file offset of the part-table slot that holds the TJRM chunk
0x10 u32 runtime record count (50)   0x14 u32 offset of runtime record table (0xE8)
0x18 f32 radius, f32 centre[3], f32 bbox min[3]?? (stored as minx,maxx,miny,maxy,minz,maxz)
0x40 u32 file size            0x44.. 0xE3 padding
0x58 u32 part offsets[(hdr[0x14]-0x58)/4] (36 slots, 0xE3E3E3E3 = empty)
hdr[0x14] u32 offsets[50] -> 0x80-byte runtime records (zero in files)

4SPS part ("SPS4"):
+0x00 '4SPS'  +0x04 u32 size  +0x08 char texture[16]  +0x18 u32 group
      (low 16 bits = damage/visibility group 0..31, bit 16 = body panel that uses the
       paintable base texture, bit 18 seen on NASCAR SPlate)
+0x1C..+0x37 unknown (counts / a float), +0x38 VIF stream to part end.

VIF stream, per batch (one VU1 call), retail TDEOD MSCAL 0x5C, NASCAR MSCAL 0x2D:
  [UNPACK V1-32 @0]    vertex count | 0x8000 (written before the batch's MSCAL)
  STCYCL cl=3 wl=1, STMOD offset, STMASK 0x40404040, STROW (256,256,1024,1)
  UNPACK V3-16 usn @2  -> position:  f32(rowbits + u16) per axis  (stride 3 qwords)
  STROW (65536,65536,65536,0x7F80)
  UNPACK V4-8  usn @1  -> normal xyz (u8, 128 = 0) + w bit7 = ADC (no-kick, strip restart)
       (NASCAR: V4-5 @1, 5-bit per channel, bit15 = ADC)
  STMASK 0x50505050, STROW (2^k,16,1,0x8000)
  UNPACK V2-16 usn @3  -> texcoord st: f32(rowbits + u16)
  STROW (0,0,32768,32768), STCYCL 1/1
  UNPACK V4-8 usn @150 -> per-vertex skin: bone_a, bone_b, weight_a, weight_b (wa+wb ~ 254)
  STMOD normal
  UNPACK V4-32 @198    -> qword198 = (st offset s, t offset, flags, 1)
                          qword199 = (position offset x, y, z, 0)
  MSCAL / MSCNT
The VU1 program (config/vu/vu1_fd0ce30ab0ec263c.bin @0x388) does
  pos = mem[2+3i].xyz + mem[199].xyz ; st = mem[3+3i].xy + mem[198].xy
then the model matrix. So local position = row_float + offset (metres, +Y up, +Z forward).
Primitive: triangle strip; a vertex with ADC set does not emit a triangle.
```

### `tools/tex.py`

```text
PS2 TEX texture decompiler and compiler for Test Drive: Eve of Destruction.

Supports 8-bit indexed textures in native upload order (.tex, .tm0).
Dimensions: powers of two 16-1024, with height at most twice width.
Decompiles to PNG image and metadata JSON.
Compiles PNG or raw image to PS2 .tex/.tm0.
```

### `tools/audio.py`

```text
Audio and speech tool for Test Drive: Eve of Destruction.

Full decompiler and compiler for:
1. PS2 SPU2 ADPCM codec (Sony 16-byte blocks with hardware filter prediction).
2. SFX0 sound effects (.sfx <-> .wav).
3. SPEECH.BNK sound banks (extraction to .wav + manifest.json, compilation back to .bnk).
4. MPEG-2 / PSS stream music extraction (.pss -> .wav).
```

### `tools/valt.py`

```text
VALT key/value table compiler and decompiler for Test Drive: Eve of Destruction.

Handles .val, .va0, .mvl, and .pln files.
Converts between binary VALT format and human-readable text / JSON.
```

### `tools/world_graf.py`

```text
Native GRAF (track.grf, directory version 18) world scene parser.

Every structure here follows the retail loader, not a guessed schema. See
docs/WORLD_FORMAT.md for the evidence ledger. Summary:

* f_00214678 loads member type GRAF, panics unless directory version == 18,
  relocates header word 0 (display-list root) and calls
  f_00214258 (fixup_display_list) / f_00214468 (init_display_list). Header
  words 1 and 2 are two self-relative "mlist" draw lists relocated by
  f_00358F50; f_00214B68 draws word 1, or word 2 when global 0x3D1B0C != 0.
* Display nodes (all offsets file-relative, 0 = null):
    +0 u32 type, +4 u32 next sibling
    type 0     LOD/group: +8 vec3 centre, +0x14 u32 count,
               then count x {+0x18 f32 maxDistanceSquared, +0x1C u32 child}
    type 0x101 condition: +8 child, +0xC s32 value (-500 sentinel)
    type 0x102 cull sphere: +8 child, +0xC vec3 centre, +0x18 f32 radius
    type 0x103 condition: +8 child, +0x1C s32 value
    type 4     leaf: +8 u32 model record
* Model record: +0 u32 kind (0 = simple model, 1 = display object),
  +4 runtime instance handle (stale in file), +8 u32 embedded model offset
  relative to the record, +0x10 subtype (kind 1, table 0x406B40),
  +0x14 per-subtype index. Dyno (subtype 3) extends the record with a
  spawn block at +0x2C (mode bit, dyno kind, 'dyno' tag, 4x3 matrix at
  +0x38, three floats at +0x68).
* Embedded model (mrModel, fixed up by f_0034B530 "simple_model"):
  +0 nParts, +4 partTable, +8 nExtras, +0xC extraTable, +0x10 nInstances,
  +0x14 instanceTable (all offsets relative to the model), +0x18 radius,
  +0x1C centre, +0x28 bbox (minX,maxX,minY,maxY,minZ,maxZ). Parts are the
  same 4SPS VIF parts decoded by tools/vif_mesh.py.

Pure Python, read-only. Run with `python3 -I` on disc data.
```

### `tools/world_collision.py`

```text
Track collision and boundary inspector/editor (track.sol SOBL, track.bsc SCOL).

Every layout here follows the retail SLUS_209.10 loaders and consumers; the
evidence ledger is docs/COLLISION_AND_BOUNDARIES.md. Summary:

* track.sol, member type SOBL, directory version 3. Loader f_001A00B8
  (called from world setup f_00176768 at 0x00176BC4; result stored in
  0x004473FC). Header: u32 record count, u32 index-list length, three runtime
  pointer words (zero in the file). Then count x 0x108-byte records, the u16
  index list, then 8-byte quadtree nodes {u16 first, u16 end, u16 child, u16 0}.
  Record: +0x00 3x3 float rows (local X/Y/Z axes in world space), +0x24 vec3
  centre, +0x30 s32 link (kept), +0x34 u32 surface_type, +0x38 u32 shape tag
  ('BOX ', 'TUBE', 'POLY', 'SPHR', 'RING'), +0x40 shape object built in place by
  f_001A18E8. BOX (ctor f_001A06D0, field names from serializer f_0019E820):
  shape+0x20 rx, +0x24 ry, +0x28 rz (half extents, metres), +0x2C sphere_radius
  (= |r| + 0.2 in every retail record), +0x30 box_flags. TUBE (ctor f_0019E368):
  shape+0x20 radius, +0x24 half_length along local Z, with two cached end
  spheres; read-only here.
  Broadphase f_00177CA0 converts each moving body's X/Z to decimetres and walks
  the quadtree from root bounds +-40,000,000 (child = 2*(Z>midZ) + (X>midX)),
  testing every static shape listed on the visited nodes. A second set built at
  run time from event props (SolBuilder::StaticObjectList, f_001C0878 ->
  f_00179AF8 -> 0x00447400) is tested the same way; it is not in this file.
* track.bsc, member type SCOL, directory version 4 (f_00226768 panics "bad
  scol version"; pointer 0x003D2098). Header u32 count, u32 table1 offset (12),
  u32 table2 offset. Table 1, 32 bytes per triangle: three edges
  {i16 nx, i16 nz, f32 d} (inside when nx*x+nz*z+d >= 0, n scaled 1/32767),
  three i16 neighbours (-1 = open edge), u16 optional-terrain bits
  (f_00227830; tested against the event mask 0x003D1C70 by f_00217240).
  Table 2, 20 bytes: plane a,b,c,d (height y = -(a*x + c*z + d)/b, f_00227AE0),
  i16 terrain surface id (+0x10, returned by f_00227878/f_00227950), two u8
  per-triangle bytes (+0x12/+0x13, f_002277E8; meaning unverified).

Units are metres, Y up, native world coordinates (no axis flips).
Pure Python, no third-party modules. Run with `python3 -I` on disc data.
```

## 4. Complete `VALT` Key & Section Rules (353 traced rules)

Key lookup contract (`0x00135C80` in `SLUS_209.10`): comparisons are case-insensitive, the first matching pair in a section wins, and missing keys inherit from the parent section. `#` matches any integer index; `*` matches any string.

| Family | Section | Key | Label | Group | Unit | In-Game Effect |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `physics` | `*` | `//` | Comment | Notes | `` | Free text left by the original authors. The game ignores it. |
| `physics` | `Chassis` | `mass` | Car weight | Body | `lb` | Weight of the whole car. Also shown as "Weight" in the part shop. Heavier cars accelerate, brake and turn more slowly. |
| `physics` | `Chassis` | `mx` | Roll inertia (x) | Body | `lb in2` | Resistance of the body to rotating about its x axis. Larger values make the car slower to pitch. |
| `physics` | `Chassis` | `my` | Spin inertia (y) | Body | `lb in2` | Resistance of the body to rotating about its vertical axis. Larger values make the car slower to yaw. |
| `physics` | `Chassis` | `mz` | Pitch inertia (z) | Body | `lb in2` | Resistance of the body to rotating about its z axis. Read together with mx and my. |
| `physics` | `Chassis` | `cm_height` | Centre of mass height | Body | `in` | Height of the centre of gravity above the ground. |
| `physics` | `Chassis` | `wheelbase` | Wheelbase | Body | `in` | Distance between front and rear axles. |
| `physics` | `Chassis` | `ftrack` | Front track width | Body | `in` | Distance between the front wheels. |
| `physics` | `Chassis` | `rtrack` | Rear track width | Body | `in` | Distance between the rear wheels. |
| `physics` | `Chassis` | `model_offset` | 3D model offset | Body | `in` | Shifts the car's 3D model relative to its physics origin (x, y, z). |
| `physics` | `Chassis` | `grip` | Tyre grip multiplier | Handling | `x` | Scales the grip of every tyre on the car. Above 1 sticks better. |
| `physics` | `Chassis` | `slip` | Tyre slip setting | Handling | `` | Optional per-car tyre slip setting; the car setup reads it with a default when absent. Exact formula not decoded. |
| `physics` | `Chassis` | `load_factor` | Tyre load setting | Handling | `` | Optional per-car tyre load setting; the car setup reads it with a default when absent. Exact formula not decoded. |
| `physics` | `Chassis` | `brake_factor` | Brake strength factor | Handling | `x` | Optional multiplier on braking, read with a default when absent. |
| `physics` | `Chassis` | `spring_factor` | Suspension stiffness factor | Handling | `x` | Scales spring stiffness. Higher is stiffer. |
| `physics` | `Chassis` | `air_drag` | Air drag (override) | Aerodynamics | `` | Optional override of the car's air drag. Only one retail car sets it. |
| `physics` | `Chassis` | `drag` | Air drag coefficient | Aerodynamics | `` | Drag from air resistance; higher lowers top speed. |
| `physics` | `Chassis` | `damage_tweak` | Collision damage multiplier | Damage | `x` | Scales how much damage this car takes in a crash. |
| `physics` | `Chassis` | `damage_scale` | Damage scale | Damage | `x` | Not read by the game; crash damage uses damage_tweak and the bone weakness values. |
| `physics` | `Chassis` | `(cp_height\|cp_long)` | Aero centre of pressure | Aerodynamics | `in` | Left over from the physics engine this game is built on. Nothing reads it. |
| `physics` | `Chassis` | `(front_lift\|rear_lift)` | Aerodynamic lift | Aerodynamics | `` | Left over from the source physics engine. Nothing reads it. |
| `physics` | `Chassis` | `(fspoiler_drag\|fspoiler_lift\|rspoiler_drag\|rspoiler_lift\|rspoiler_angle)` | Spoiler aerodynamics | Aerodynamics | `` | Spoiler drag, lift or angle values from the source engine. Nothing reads them. |
| `physics` | `Chassis` | `(frontal_area\|lat_drag\|vert_drag)` | Aerodynamic area and drag | Aerodynamics | `` | Frontal area or sideways/vertical drag from the source engine. Nothing reads it. |
| `physics` | `Chassis` | `fuel_capacity` | Fuel tank size | Body | `gal` | Tank size in the source engine. The game does not read it, so fuel capacity cannot be changed here. |
| `physics` | `Chassis` | `(min_extents\|max_extents)` | Body bounding box | Body | `in` | Box corners from the source engine. Nothing reads them; collision uses the car model. |
| `physics` | `Chassis` | `wheel_lock` | Steering lock | Handling | `deg` | Steering range limit from the source engine's setup sheets. Nothing reads it. |
| `physics` | `Chassis` | `height` | Body height | Body | `in` | Overall height. No reader was traced. |
| `physics` | `Chassis` | `width` | Body width | Body | `in` | Overall width. No reader was traced for this section. |
| `physics` | `Chassis` | `head_pos` | Driver eye position | Cockpit camera | `in` | Where the driver's-eye camera sits (x, y, z) relative to the car. |
| `physics` | `Chassis` | `head_pitch` | Driver eye tilt | Cockpit camera | `deg` | Downward or upward tilt of the driver's-eye camera. |
| `physics` | `Chassis` | `lookback_head_pos` | Look-back eye position | Cockpit camera | `in` | Camera position while the player looks backwards. |
| `physics` | `Chassis` | `chase_camera_dist` | Chase camera distance | Chase camera | `` | Distance of the behind-the-car camera. Only some cars set it; others use a default. |
| `physics` | `Chassis` | `chase_camera_height` | Chase camera height | Chase camera | `` | Height of the behind-the-car camera. Only some cars set it. |
| `physics` | `Chassis` | `shifter_offset` | Shifter lever position | Cockpit model | `` | Where the gear lever model sits in the cockpit. |
| `physics` | `Chassis` | `shifter_throw` | Shifter lever travel | Cockpit model | `` | How far the gear lever model moves between gears. |
| `physics` | `Chassis` | `(speedometer\|tachometer\|fuel_gauge\|oil_pressure_gauge\|oil_temp_gauge\|water_temp_gauge\|volt_gauge)` | Gauge needle pivot | Cockpit gauges | `px` | Pixel position where the needle of this dial is pinned on the cockpit art (x, y). |
| `physics` | `Chassis` | `speedometer#` | Speedometer calibration point | Cockpit gauges | `mph, px` | Needle tip pixel (x, y) at the given speed. The needle is interpolated between points. |
| `physics` | `Chassis` | `tachometer#` | Tachometer calibration point | Cockpit gauges | `rpm, px` | Needle tip pixel (x, y) at the given engine speed. |
| `physics` | `Chassis` | `fuel_gauge#` | Fuel gauge calibration point | Cockpit gauges | `gal, px` | Needle tip pixel (x, y) at the given fuel level. |
| `physics` | `Chassis` | `oil_pressure_gauge#` | Oil pressure gauge calibration point | Cockpit gauges | `psi, px` | Needle tip pixel (x, y) at the given oil pressure. |
| `physics` | `Chassis` | `oil_temp_gauge#` | Oil temperature gauge calibration point | Cockpit gauges | `F, px` | Needle tip pixel (x, y) at the given oil temperature. |
| `physics` | `Chassis` | `water_temp_gauge#` | Water temperature gauge calibration point | Cockpit gauges | `F, px` | Needle tip pixel (x, y) at the given coolant temperature. |
| `physics` | `Chassis` | `volt_gauge#` | Voltage gauge calibration point | Cockpit gauges | `V, px` | Needle tip pixel (x, y) at the given voltage. |
| `physics` | `Chassis` | `speedo_slider` | Speedometer needle shift | Cockpit gauges | `` | Link to the table that shifts the needle position with speed. |
| `physics` | `speedo_slider` | `val#` | Needle shift at a speed | Cockpit gauges | `mph, px` | Speed followed by the x and y pixel shift applied to the speedometer needle at that speed. |
| `physics` | `Engine.*` | `power_max` | Peak power | Engine | `hp` | Maximum engine power. Shown as "Power" in the part shop. |
| `physics` | `Engine.*` | `power_rpm` | Peak power engine speed | Engine | `rpm` | Engine speed at which peak power is reached. |
| `physics` | `Engine.*` | `torque_max` | Peak torque | Engine | `lb-ft` | Maximum engine torque. |
| `physics` | `Engine.*` | `torque_rpm` | Peak torque engine speed | Engine | `rpm` | Engine speed at which peak torque is reached. Shown as "Peak Torque" in the part shop. |
| `physics` | `Engine.*` | `redline` | Redline | Engine | `rpm` | Highest engine speed before the rev limiter. |
| `physics` | `Engine.*` | `idle_speed` | Idle speed | Engine | `rpm` | Engine speed with the throttle released in neutral. |
| `physics` | `Engine.*` | `drag` | Engine drag | Engine | `` | Engine braking when off the throttle. |
| `physics` | `Engine.*` | `engine_sound` | Engine sound table | Sound | `file` | Name of the engine sound table (a .val in the RACE archive). |
| `physics` | `Engine.*` | `sound` | Engine sound set | Sound | `` | Name of the engine sound set. |
| `physics` | `Engine.*` | `idle_sound` | Idle sound | Sound | `file` | Idle sample name from the source engine. Nothing reads it. |
| `physics` | `Engine.*` | `(cold_idle_speed\|displacement\|engine_temp\|fuel_consumption\|inertia\|oil_pressure)` | Engine data (source engine) | Engine | `` | Value from the source physics engine. Nothing in the game reads it. |
| `physics` | `Engine.*` | `mass` | Engine mass | Engine | `lb` | No reader was traced for the engine's own mass. |
| `physics` | `Transmission` | `g#` | Gear ratio | Gearbox | `x` | Gear ratio for this gear (the key name gives the gear number). Higher ratios accelerate harder and run out of speed sooner. |
| `physics` | `Transmission` | `num_gears` | Number of gears | Gearbox | `` | How many forward gears the car has. |
| `physics` | `Transmission` | `rear_end_ratio` | Final drive ratio | Gearbox | `x` | Ratio of the axle gears; multiplies every gear. Defaults to 5.0 when absent. |
| `physics` | `Transmission` | `torque_balance` | Drive torque to rear axle | Gearbox | `0 to 1` | Share of engine torque sent to the rear wheels: 0 front-drive, 1 rear-drive. Same convention as diff.val (FWD 0, AWD 0.6, standard 1). |
| `physics` | `Transmission` | `(clutch_rpm\|clutch_torque\|cstiff\|fstiff\|rstiff\|inertia\|ratio_factor\|ratio\|drag)` | Drivetrain data (source engine) | Gearbox | `` | Value from the source physics engine. Nothing in the game reads it. |
| `physics` | `(Front\|Rear\|FrontDirt\|RearDirt)` | `magic_b` | Tyre curve stiffness (B) | Tyre model | `` | Stiffness factor of the tyre force curve ("magic formula"). |
| `physics` | `(Front\|Rear\|FrontDirt\|RearDirt)` | `magic_c` | Tyre curve shape (C) | Tyre model | `` | Shape factor of the tyre force curve ("magic formula"). |
| `physics` | `(Front\|Rear\|FrontDirt\|RearDirt)` | `magic_d` | Tyre curve peak (D) | Tyre model | `` | Peak factor of the tyre force curve ("magic formula"). |
| `physics` | `(Front\|Rear\|FrontDirt\|RearDirt)` | `magic_e` | Tyre curve curvature (E) | Tyre model | `` | Curvature factor of the tyre force curve ("magic formula"). |
| `physics` | `(Front\|Rear\|FrontDirt\|RearDirt)` | `frict_load#` | Friction curve load point | Tyre model | `lb` | Tyre load at which the matching friction value applies. Two points define how grip changes with load. |
| `physics` | `(Front\|Rear\|FrontDirt\|RearDirt)` | `frict_k#` | Friction at load point | Tyre model | `` | Grip coefficient at the matching load point. |
| `physics` | `(Front\|Rear\|FrontDirt\|RearDirt)` | `stiff_load#` | Cornering stiffness load point | Tyre model | `lb` | Tyre load at which the matching cornering stiffness applies. |
| `physics` | `(Front\|Rear\|FrontDirt\|RearDirt)` | `stiff_c#` | Cornering stiffness at load point | Tyre model | `` | Cornering stiffness of the tyre at the matching load point. |
| `physics` | `(Front\|Rear)` | `camber_stiff` | Camber stiffness | Tyre model | `` | Sideways force gained per degree of camber. |
| `physics` | `(Front\|Rear)` | `camber_peak` | Camber peak angle | Tyre model | `deg` | Camber angle at which the camber effect peaks. |
| `physics` | `(Front\|Rear)` | `camber_grip` | Camber grip gain | Tyre model | `` | Grip change caused by camber. |
| `physics` | `(Front\|Rear)` | `long_stiff` | Braking and traction stiffness | Tyre model | `` | Stiffness of the tyre in the driving direction. |
| `physics` | `(Front\|Rear)` | `long_frict` | Braking and traction friction | Tyre model | `` | Friction of the tyre in the driving direction. |
| `physics` | `(Front\|Rear)` | `ref_width` | Reference tyre width | Tyre model | `mm` | Tyre width the grip values were tuned for. |
| `physics` | `(Front\|Rear)` | `tire_diameter` | Tyre diameter | Wheels | `in` | Outer diameter of the tyre. |
| `physics` | `(Front\|Rear)` | `wheel_class` | Wheel model class | Wheels | `class` | Which wheel model set the car uses: com, mid, mus, bus or busrear (the .val of that name in the RACE archive). |
| `physics` | `(Front\|Rear)` | `ride` | Ride height range | Suspension | `in` | Lower and upper ride height values. Read by the car preview. |
| `physics` | `(Front\|Rear)` | `model` | Tyre type | Wheels | `` | Tyre model name. Reader not traced. |
| `physics` | `(Front\|Rear)` | `(width\|diameter\|friction\|mass\|moment\|resistance)` | Tyre or wheel property | Wheels | `` | Wheel property. No reader was traced for this section. |
| `physics` | `(Front\|Rear\|FrontDirt\|RearDirt)` | `(anti_pitch\|aspect\|brake_force\|bump\|bump_camber\|bump_toe\|camber\|caster\|compliance_camber\|compliance_steer\|damage_impulse\|rate\|rebound\|removal_impulse\|rubber_height\|rubber_rate\|solid_axle\|sway\|toe\|torque_steer\|rc_height\|trackbar_split)` | Suspension and setup value (source engine) | Suspension | `` | Value from the source engine's setup system. Nothing in the game reads it (see docs/SETU_CAR_SETUP.md). |
| `shadow` | `ellipse` | `brightness` | Light level (centre and edge) | Shading | `` | Link to the table with the centre and edge light levels. Old files that put a single number here are rejected ("unsupported old-school ellipse format"). |
| `shadow` | `brightness` | `center` | Light level at the centre | Shading | `0 to 1+` | How bright the road is at the middle of the shadow. 1 leaves the road unshadowed; lower is darker. |
| `shadow` | `brightness` | `perimeter` | Light level at the edge | Shading | `0 to 1+` | How bright the road is at the rim of the shadow. Set close to 1 for a soft edge. |
| `shadow` | `(ellipse\|arc\|parallelogram)` | `origin` | Position | Placement | `m` | Centre of the shadow on the track (x, z) in metres in the track's own coordinates. |
| `shadow` | `(ellipse\|arc\|parallelogram)` | `bx` | Direction | Placement | `` | Direction of the shadow's long axis as a unit vector (x, z). 1.00, 0.00 points along x. |
| `shadow` | `ellipse` | `a` | Half-length | Size | `m` | Radius of the ellipse along its direction. |
| `shadow` | `ellipse` | `b` | Half-width | Size | `m` | Radius of the ellipse across its direction. |
| `shadow` | `(inner\|outer)` | `a` | Half-length | Size | `m` | Radius along the arc's direction. |
| `shadow` | `(inner\|outer)` | `b` | Half-width | Size | `m` | Radius across the arc's direction. |
| `shadow` | `arc` | `(inner\|outer)` | Arc ellipse | Size | `` | Link to the nested table with the ellipse radii. An arc needs both ("arcs require two ellipses"). |
| `shadow` | `arc` | `line0` | First cut line | Shape | `` | Direction (x, z) of the line that ends one side of the arc. |
| `shadow` | `arc` | `line1` | Second cut line | Shape | `` | Direction (x, z) of the line that ends the other side of the arc. |
| `shadow` | `(arc\|parallelogram)` | `brightness` | Light level | Shading | `0 to 1+` | How bright the road is inside the shadow. 1 leaves the road unshadowed; lower is darker. Arcs report "invalid arc brightness" for bad values. |
| `shadow` | `parallelogram` | `length` | Side lengths | Size | `m` | Lengths of the two sides (along, across) in metres. |
| `shadow` | `parallelogram` | `tilt` | Slant | Shape | `` | How far the shape is sheared from a rectangle. 0 is a rectangle. |
| `shadow` | `global` | `brightness` | Baseline light level | Shading | `` | Brightness read once before the areas load and kept as the table-wide setting. The per-track option trkshad_force_brightness overrides all areas. |
| `lod` | `*` | `model` | 3D model for this level | Models | `` | Name of the model set used for this detail level (resolved as &lt;car>.car/&lt;name>&lt;n>.mod). |
| `lod` | `low` | `base_tex` | Body texture | Textures | `file` | Texture used on the low-detail body. |
| `lod` | `low` | `base_texa` | Alternate body texture | Textures | `file` | Second texture for cars with two paint layouts (bus). |
| `lod` | `(low\|shadow)` | `lod#` | Switch distance for detail level | Detail levels | `m, on/off` | Distance at which this detail level applies, followed by y or n. The line is parsed as a number and a word ("Lod table: bad value"). |
| `lod` | `detail#` | `use` | Model set used | Detail levels | `` | Which model set this detail setting uses. |
| `lod` | `detail#` | `min` | Lowest detail level | Detail levels | `` | Lowest detail level allowed at this setting. |
| `lod` | `detail#` | `scale` | Distance scale | Detail levels | `x` | Scales the distances at which detail levels switch. |
| `lod` | `detail#` | `mirror` | Mirror detail level | Detail levels | `` | Detail level used when the car is seen in a mirror. |
| `lod` | `detail#` | `shadow` | Shadow detail level | Detail levels | `` | Detail level used for the car's shadow. |
| `event_props` | `object` | `dyno` | Prop type | Prop | `` | Name of the prop to place. Matches a section of obstacle.val, which defines its model, weight and surface. |
| `event_props` | `object` | `unfloat_frame64` | Position and rotation | Prop | `` | The prop's position and orientation packed into 64 characters (12 numbers). Decoded here to metres. |
| `event_props` | `ewob_cam` | `frame64` | Camera position and rotation | Camera | `` | The camera's position and orientation packed into 64 characters. Decoded here to metres. |
| `event_props` | `object` | `sound` | Ambient sound | Prop | `file` | Sound that plays from this prop (name of a .sf_ file). |
| `event_props` | `object` | `volume` | Ambient sound volume | Prop | `0 to 1` | Volume of the prop's sound. |
| `event_props` | `object` | `live_radius` | Active radius | Prop | `m` | Distance within which the prop is active. Name only. |
| `event_props` | `objects` | `autogen` | Auto-generated props | Prop | `` | Marks props the editor generated. Meaning of 0, 1 and 2 not decoded. |
| `event_props` | `(bound.*\|centerline\|start_finish\|safe_bound\|home_endzone\|away_endzone\|play_area\|ringout\|malt_bound\|home_bound\|next_eve_bound\|junkyard_bound\|paintshop_bound\|placer_help)` | `(bound#\|point#)` | Outline point | Outline | `m` | One corner (x, z) of the outline, in metres on the map. Points are joined in order. |
| `event_props` | `.*` | `winding_ok` | Corner order checked | Outline | `yes/no` | Marks that the outline's corners were verified to run in the right direction. |
| `event_props` | `(checkpoints\|points)` | `point#` | Checkpoint | Checkpoints | `m` | One checkpoint position (x, z) in metres. Checkpoints are passed in order. |
| `event_props` | `home_positions` | `home_pos#` | Start position | Start | `m` | Starting position (x, z) in metres. |
| `event_props` | `home_positions` | `home_orient#` | Start direction | Start | `` | Direction the car faces at this start. |
| `bones` | `bone_#` | `travel_min` | Lowest bend limit | Deformation | `in` | Smallest offset (x, y, z) this bone may move when the body is crushed. |
| `bones` | `bone_#` | `travel_max` | Highest bend limit | Deformation | `in` | Largest offset (x, y, z) this bone may move when the body is crushed. |
| `bones` | `bone_#` | `link_center` | Link centre | Deformation | `in` | Point (x, y, z) around which this bone's links act. |
| `bones` | `bone_#` | `weakness` | Weakness | Deformation | `x` | How easily this bone gives way. Larger bends sooner. |
| `bones` | `bone_#` | `dmg_dist` | Damage distance | Deformation | `` | Distance used when spreading crash damage from this bone. |
| `bones` | `bone_#` | `is_welded` | Welded | Deformation | `yes/no` | A welded bone does not come loose. |
| `bones` | `link` | `(i\|j)` | Linked bone | Links | `` | Number of one of the two bones this link joins. |
| `bones` | `link` | `(linear\|planar\|pop)` | Link stiffness setting | Links | `` | Setting of the link between two bones (linear, planar, pop). Exact formula not decoded. |
| `bones` | `wheel_(lf\|rf)` | `bone_id` | Wheel bone | Wheels | `` | Bone number that carries this wheel. |
| `bones` | `wheel_(lf\|rf)` | `(x\|y\|z)_scale` | Wheel scale | Wheels | `x` | Scale applied to the wheel along this axis. |
| `bones` | `bounds` | `(min\|max)_#` | Body bound corner | Bounds | `in` | Box corner (x, y, z) of the body region. |
| `car_lights` | `info` | `texture` | Light texture | Lights | `file` | Texture drawn for each light. |
| `car_lights` | `info` | `type` | Light type | Lights | `` | Blink style (e.g. flashing). |
| `car_lights` | `seq` | `name` | Pattern name | Blink pattern | `` | Name that lights refer to. |
| `car_lights` | `seq` | `t#` | Blink time | Blink pattern | `s` | Time in seconds of one step of the pattern. |
| `car_lights` | `.*light` | `loc` | Position | Light | `m` | Where the light sits on the car (x, y, z). |
| `car_lights` | `.*light` | `normal` | Facing | Light | `` | Direction the light faces. |
| `car_lights` | `.*light` | `radius` | Size | Light | `m` | Size of the light's glow. |
| `car_lights` | `.*light` | `color` | Colour | Light | `rgb 0 to 1` | Red, green and blue of the light. |
| `car_lights` | `light` | `seq` | Blink pattern | Light | `` | Name of the pattern this light follows. |
| `camera` | `namedcam\|raceday\|house` | `(location_x\|location_y\|location_z)` | Camera position | Placement | `m` | One coordinate of the camera position. |
| `camera` | `namedcam\|raceday\|house` | `basis_.*` | Camera rotation | Placement | `` | One element of the 3x3 rotation matrix that points the camera. |
| `camera` | `namedcam\|raceday\|house` | `fov` | Field of view | Lens | `rad` | Width of the camera's view in radians. |
| `camera` | `namedcam` | `name` | Camera name | Placement | `` | Name events use to select this camera. |
| `camera` | `cam` | `(x\|y\|z)` | Camera position | Placement | `m` | One coordinate of the camera position. |
| `camera` | `cam` | `(x\|y\|z)_a` | Alternate camera position | Placement | `m` | Position used for the alternate shot. |
| `camera` | `cam` | `new_fov` | Field of view | Lens | `deg` | Camera field of view. |
| `camera` | `cam` | `new_fov_a` | Alternate field of view | Lens | `deg` | Field of view for the alternate shot. |
| `camera` | `cam` | `(funky_fov\|shakey\|rumble)` | Camera effect | Lens | `yes/no` | Turns a camera effect on or off (unusual lens, shake, controller rumble). |
| `camera` | `cam` | `type` | Camera type | Placement | `` | Style of shot, e.g. CLOSEUP. |
| `camera` | `cam` | `ex_#` | Extra camera setting | Placement | `` | Extra number that tunes the shot of this camera type. |
| `camera` | `region_sphere` | `(location_x\|location_y\|location_z)` | Region centre | Region | `m` | One coordinate of the sphere that triggers this camera. |
| `camera` | `region_sphere` | `radius` | Region radius | Region | `m` | Size of the region. |
| `camera` | `region_sphere` | `group` | Region group | Region | `` | Group this region belongs to. |
| `interlude` | `.*` | `duration` | Length | Timing | `s` | How long the sequence runs, in seconds. |
| `interlude` | `action` | `accel` | Accelerating move | Camera move | `yes/no` | The camera move speeds up instead of moving steadily. |
| `interlude` | `action` | `av` | Camera turn rate | Camera move | `` | Turn rate of the camera move (x, y, z). |
| `interlude` | `action` | `(type\|dt\|order\|msg\|fov\|origin\|dir\|duration\|sample\|speech\|sound_type\|overlap\|immediate\|speed\|who\|where\|world_pt\|offset\|spacing\|yaw\|pt)` | Sequence step setting | Sequence | `` | Setting of this step. Read by the interlude loader; use of the value not decoded. |
| `obstacles` | `.*` | `mass` | Prop weight | Physics | `` | Weight of the prop. Heavier props are pushed less. |
| `obstacles` | `.*` | `(mx\|my\|mz)` | Rotation inertia | Physics | `` | Resistance to rotating about one axis. |
| `obstacles` | `.*` | `friction` | Surface friction | Physics | `` | Grip between the prop and the ground. |
| `obstacles` | `.*` | `surf_type` | Surface material | Physics | `` | Material (metal, rubber, plastic, wall) used for hit sounds and sparks. Invalid names are rejected. |
| `obstacles` | `.*` | `hit` | Hit response | Physics | `` | Bounce/impact response when something hits the prop. |
| `obstacles` | `.*` | `(rad\|bottom_rad\|top_rad\|inner_rad\|ring_rad)` | Prop radius | Size | `m` | Radius of the prop's collision shape. |
| `obstacles` | `.*` | `(wid\|len\|dx\|dy\|dz)` | Prop size | Size | `m` | Width, length or half-extent of the collision shape. |
| `obstacles` | `.*` | `type` | Collision shape | Physics | `` | Shape class of the prop (barrel, box, animation...). |
| `obstacles` | `.*` | `model` | 3D model | Appearance | `file` | Model file drawn for the prop. |
| `obstacles` | `.*` | `name` | Prop name | Appearance | `` | Name event files use to place the prop (the "dyno" value). |
| `obstacles` | `.*` | `drop_height` | Drop height | Physics | `m` | Height from which the prop settles onto the ground at spawn. |
| `obstacles` | `.*` | `flammable` | Can burn | Damage | `yes/no` | The prop can catch fire. |
| `obstacles` | `.*` | `fire_flags` | Fire behaviour flags | Damage | `` | Bit flags controlling burning. |
| `obstacles` | `.*` | `palette_rad` | Palette radius | Size | `m` | Radius used when the prop is chosen from the event editor palette. |
| `ai_lines` | `.*exception.*` | `on_lon` | Exception starts | Rules | `m` | Distance along the track where the exception begins. |
| `ai_lines` | `.*exception.*` | `off_lon` | Exception ends | Rules | `m` | Distance along the track where the exception ends. |
| `ai_lines` | `.*exception.*` | `on_t` | Blend-in time | Rules | `s` | Time to blend into the exception. |
| `ai_lines` | `.*exception.*` | `width` | Allowed width | Rules | `` | Sideways room the AI has in the exception. |
| `ai_lines` | `.*exception.*` | `lookahead_f` | Look-ahead factor | Rules | `x` | Scales how far the AI looks ahead in the exception. |
| `track_fireworks` | `source` | `effect` | Firework effect | Fireworks | `` | Name of the effect to play. |
| `track_fireworks` | `source` | `loc` | Position | Fireworks | `m` | Where the effect starts. |
| `track_fireworks` | `source` | `dir` | Direction | Fireworks | `` | Direction the effect fires. |
| `track_fireworks` | `source` | `trigger` | Trigger | Fireworks | `` | Moment that starts the effect (e.g. checkered flag). |
| `track_fireworks` | `source` | `delay` | Delay | Fireworks | `s` | Wait before the effect starts. |
| `firework_effects` | `.*` | `(max_count\|max_life\|gravity\|drag\|texture\|radius\|alpha_ramp\|alpha_constant\|random_spread)` | Particle setting | Particles | `` | Particle setting read by the firework particle loader. |
| `firework_effects` | `smoke` | `(spew_rate\|max_life\|start_radius\|end_radius\|alpha\|brightness\|speed)` | Smoke setting | Smoke | `` | Smoke puff setting read by the smoke loader. |
| `collision_planes` | `extents` | `(min\|max)` | Bounding box corner | Shape | `m` | Corner of the box around the shape. |
| `collision_planes` | `plane` | `n` | Plane normal | Shape | `` | Direction the plane faces. |
| `collision_planes` | `plane` | `k` | Plane offset | Shape | `m` | Distance of the plane from the origin. |
| `career` | `car` | `chassis` | Chassis | Dealer | `` | Car model (the DATA/CAR file name) sold by this entry. |
| `career` | `car` | `price` | Price | Dealer | `$` | Dealer price before the price multiplier. |
| `career` | `car` | `desc` | Description | Dealer | `` | Text shown at the dealer. A backslash starts a new line. |
| `career` | `settings` | `car_price_multiplier` | Price multiplier | Dealer | `x` | Multiplies every dealer price. |
| `career` | `vehicle` | `chassis` | Chassis | Dealer | `` | Chassis this variant belongs to. Must match a [car] entry. |
| `career` | `vehicle` | `number` | Vehicle number | Dealer | `` | Number of the paint and dealer art (CT.RES &lt;n>.tex, UICAR.RES uicar_&lt;n>). |
| `career` | `vehicle` | `body_color` | Body colour | Dealer | `rgb 0 to 255` | Body colour (red, green, blue) of this variant. |
| `career` | `vehicle` | `group_#` | Variant group | Dealer | `` | Group number of the variant. Meaning not decoded. |
| `career` | `class` | `class_name` | Class name | Class | `` | Name of the class (Compact, Midsize, Muscle, Special). |
| `career` | `class` | `chassis` | Members | Class | `` | Link to the list of chassis in this class. |
| `career` | `chassis` | `[A-Z].*` | Member chassis | Class | `` | This chassis belongs to the class. The game walks the list, so the name itself is the data; the value is empty. |
| `career` | `chassis` | `(hurricane\|arrow)` | Member chassis | Class | `` | This chassis belongs to the class. |
| `career` | `carstats` | `chassis` | Chassis | Ratings | `` | Chassis these ratings belong to. |
| `career` | `carstats` | `speed` | Speed rating | Ratings | `bars` | Speed bar shown at the dealer. |
| `career` | `carstats` | `handling` | Handling rating | Ratings | `bars` | Handling bar shown at the dealer. |
| `career` | `carstats` | `durability` | Durability rating | Ratings | `bars` | Durability bar shown at the dealer. |
| `career` | `carstats` | `is_demo_car` | Demo car | Ratings | `yes/no` | Car is available in the demo build. |
| `career` | `(chassis\|engine\|crew_chief\|crew)` | `name` | Name | Crew | `` | Name of the crew member. |
| `career` | `(chassis\|engine\|crew_chief\|crew)` | `price` | Hiring price | Crew | `$` | Cost to hire. |
| `career` | `(chassis\|engine\|crew_chief\|crew)` | `skill` | Skill | Crew | `` | How good the crew member is. Negative values are worse than the default crew. |
| `career` | `(chassis\|engine\|crew_chief\|crew)` | `bonus` | Bonus | Crew | `$` | Bonus paid. Name only. |
| `career` | `(chassis\|engine\|crew_chief\|crew)` | `default` | Starting crew member | Crew | `` | Marks the crew member you start with. |
| `career` | `(chassis\|engine\|crew_chief\|crew)` | `(rel\|short_course\|speedway\|super_speed\|road_course)` | Skill on a track type | Crew | `` | Skill on one kind of track. The game never looks this name up. |
| `career` | `challenge` | `bet` | Bet | Challenge | `$` | Money won or lost. |
| `career` | `challenge` | `track` | Track | Challenge | `` | Track of the challenge. |
| `career` | `challenge` | `hometown` | Home town | Challenge | `` | Town where the challenger appears. |
| `career` | `challenge` | `laps` | Laps | Challenge | `` | Number of laps. |
| `career` | `challenge` | `event_type` | Event type | Challenge | `` | Kind of event (normal_race, point to point...). |
| `career` | `challenge` | `(speed_factor)` | Challenger speed | Challenge | `x` | Speed of the challenger relative to a normal AI driver. Must be set together with skill_range ("MaltShop: Challenge %d doesn't have both speed_factor and skill_range"). |
| `career` | `challenge` | `(skill_range)` | Challenger consistency | Challenge | `` | How much the challenger's pace varies. Set together with speed_factor. |
| `career` | `challenge` | `leader_id` | Challenger driver | Challenge | `` | Driver number of the challenger. |
| `career` | `challenge` | `max_cars` | Number of cars | Challenge | `` | Cars in the race. |
| `career` | `challenge` | `rep_required` | Reputation needed | Challenge | `` | Reputation the player needs before this challenge appears. |
| `career` | `challenge` | `(seconds)` | Time limit | Challenge | `s` | Time to beat. |
| `career` | `challenge` | `gate` | Gate | Challenge | `` | Gate the timed run goes through. |
| `career` | `challenge` | `vengeance_idle_t` | Wait before revenge | Challenge | `s` | Time the challenger waits before coming after you. Name only. |
| `career` | `challenge` | `(external_table\|line_basename)` | Event layout and line | Challenge | `` | Event layout file (c_&lt;name>) and AI line set used. |
| `career` | `ai` | `force_ytc_on` | Always use the line | Challenge | `yes/no` | Forces the challenger onto its AI line. Name only. |
| `career` | `.*` | `speed_factor` | AI speed | Catch-up | `x` | Speed the AI is pushed towards when the gap grows. |
| `career` | `.*` | `compare_car_pct` | Compared car | Catch-up | `0 to 1` | Which car in the field the gap is measured to, as a share of the field. Name only. |
| `career` | `.*` | `begin_t` | Starts after | Catch-up | `s` | Time into the race before catch-up starts. |
| `career` | `.*` | `effect_t` | Ramp time | Catch-up | `s` | Time the catch-up takes to reach full effect. |
| `career` | `[A-Z][A-Za-z]*` | `name` | Short name | Track | `` | Track name on menus. |
| `career` | `[A-Z][A-Za-z]*` | `longname` | Full name | Track | `` | Full track name. |
| `career` | `[A-Z][A-Za-z]*` | `legal_string` | Legal notice | Track | `` | Trademark notice shown with the track. |
| `career` | `[A-Z][A-Za-z]*_(Dirt\|Cup\|Truck\|Modified)` | `time#` | Target lap time | Times | `s` | Lap time for the place given by the key number. |
| `career` | `[A-Z][A-Za-z]*` | `(hood\|roof\|decklid\|ldoor\|rdoor\|lfender\|rfender\|trunk\|lquarter\|rquarter)` | Panel rectangle | Paint panels | `px` | Left, top, right and bottom of the panel on the car's paint texture. |
| `career` | `[A-Z][A-Za-z]*` | `.*_rot` | Panel rotation | Paint panels | `quarter turns` | Rotation of the decal on this panel. |
| `career` | `[A-Z][A-Za-z]*` | `.*_mirror` | Panel mirrored | Paint panels | `yes/no` | Decals are mirrored on this panel. |
| `career` | `[A-Z][A-Za-z]*` | `alt_decklid_cam` | Alternate deck lid camera | Paint panels | `yes/no` | Uses a different camera when painting the deck lid. |
| `career` | `.*` | `conv` | Conversion factor | Units | `x` | Multiplier from the game's internal unit to the unit shown. |
| `career` | `.*` | `name` | Name | Text | `` | Name shown on screen. |
| `career` | `.*` | `(desc\|text\|msg\|headline)` | Text | Text | `` | Text shown on screen. A backslash starts a new line. |
| `career` | `.*` | `(price\|purse\|reward\|bet\|points)` | Money or points | Rewards | `` | Amount of money or points. |
| `career` | `.*` | `(letter_address#\|letter_contact\|letter_text#)` | Letter text | Letters | `` | Line of the letter shown with this offer. The game reads the lines as a numbered list. |
| `career` | `event_desc` | `.*` | Event description | Text | `` | Description of this event type shown before the event. |
| `catalog` | `.*` | `name` | Part name | Part | `` | Name in the part shop. |
| `catalog` | `.*` | `desc` | Description | Part | `` | Shop text. A backslash starts a new line. |
| `catalog` | `.*` | `price` | Price | Part | `$` | Shop price. |
| `catalog` | `.*` | `price_pct` | Price as share of car | Part | `0 to 1` | Price as a share of the car's price. |
| `catalog` | `.*` | `league` | League | Fits | `` | League the part is sold in (Dirt, Modified, Cup, Truck). |
| `catalog` | `.*` | `car_class` | Car class | Fits | `` | Class the part fits (compact, midsize, muscle). Every chassis has a class in carclass.val. |
| `catalog` | `.*` | `power` | Power change | Engine | `fraction` | Change to peak power: 0.05 adds 5 %. |
| `catalog` | `.*` | `power_rpm` | Peak power engine speed change | Engine | `fraction` | Change to the rpm of peak power. |
| `catalog` | `.*` | `torque_rpm` | Peak torque engine speed change | Engine | `fraction` | Change to the rpm of peak torque. |
| `catalog` | `.*` | `redline` | Redline change | Engine | `fraction` | Change to the redline. |
| `catalog` | `.*` | `rpm` | Engine speed change | Engine | `fraction` | Change to engine speed. All retail parts use 0. |
| `catalog` | `.*` | `(f_grip\|r_grip)` | Grip change (front or rear) | Handling | `fraction` | Change to front (f_) or rear (r_) tyre grip. |
| `catalog` | `.*` | `(f_downforce\|r_downforce)` | Downforce change (front or rear) | Handling | `fraction` | Change to front or rear downforce. |
| `catalog` | `.*` | `(f_compliance\|r_compliance)` | Suspension compliance change | Handling | `fraction` | Change to suspension compliance. All retail parts use 0. |
| `catalog` | `.*` | `drag` | Drag change | Aerodynamics | `fraction` | Change to air drag; negative is less drag. |
| `catalog` | `.*` | `mass` | Weight change | Body | `fraction` | Change to the car's weight; negative is lighter. |
| `catalog` | `.*` | `brake` | Brake change | Handling | `fraction` | Change to braking force. |
| `catalog` | `.*` | `damage` | Toughness change | Damage | `fraction` | Change to damage resistance. |
| `catalog` | `car` | `(chassis\|body)` | Base car | Part | `` | Chassis or body this starting car uses. |
| `eves` | `.*` | `event_type` | Event type | Event | `` | Kind of event (normal_race, battle, jump_race, demo derby...). Each type has a description in event_desc.val. |
| `eves` | `.*` | `laps` | Laps | Event | `` | Number of laps (or rounds for arena events). |
| `eves` | `.*` | `max_cars` | Number of cars | Event | `` | Cars in the event, including the player. |
| `eves` | `.*` | `external_table` | Event layout | Event | `` | Event layout file (the c_&lt;name>.va0 of the track) that places props, gates and outlines. |
| `eves` | `.*` | `line_basename` | AI line set | Event | `` | Prefix of the AI racing-line files used (rr, opt2...). |
| `eves` | `.*` | `(speed_factor)` | AI speed | Opponents | `x` | Speed of the computer drivers relative to normal. Must be set with skill_range ("Eve %s must have both speed_factor and skill_range or neither"). |
| `eves` | `.*` | `(skill_range)` | AI consistency | Opponents | `` | How much the computer drivers' pace varies. Set with speed_factor. |
| `eves` | `.*` | `easy_skill_range` | AI consistency (Easy) | Opponents | `` | Consistency on Easy. |
| `eves` | `.*` | `(easy\|medium\|hard)_(sfd\|srd\|speed_factor\|skill_range)` | Per-difficulty AI adjustment | Opponents | `` | Per-difficulty adjustment. The game never looks this name up, so it has no effect. |
| `eves` | `.*` | `rtt_speed_factor` | Return-to-track AI speed | Opponents | `x` | AI speed while returning to the track. Name only. |
| `eves` | `.*` | `purse` | Prize money | Rewards | `$` | Money for winning. |
| `eves` | `.*` | `purse_multiplier` | Prize multiplier | Rewards | `x` | Multiplies every prize. |
| `eves` | `.*` | `points_scheme` | Points scheme | Rewards | `` | Points table. Never looked up by name. |
| `eves` | `.*` | `rtt_points` | Points | Rewards | `` | Points awarded. Name only. |
| `eves` | `.*` | `(league\|League)` | Racing league | Event | `` | League of the event (Dirt, Modified, Cup, Truck). |
| `eves` | `.*` | `track` | Track | Event | `` | Track the event runs on. |
| `eves` | `.*` | `(name\|friendly_name)` | Name | Event | `` | Name shown on menus. |
| `eves` | `.*` | `display_name` | Display name | Event | `` | Never looked up by name; friendly_name is shown instead. |
| `eves` | `.*` | `(date\|time)` | Date and time | Event | `` | Date or time of day of the Eve. |
| `eves` | `.*` | `hidden` | Hidden until | Event | `` | When the event appears (e.g. until_career_done). |
| `eves` | `.*` | `(min_rank\|max_rank)` | Rank range | Event | `` | Player ranks for which the Eve is offered. |
| `eves` | `.*` | `(car_class)` | Car class | Entry | `` | Class of car required. |
| `eves` | `chassis_allowed` | `.*` | Allowed car | Entry | `` | This chassis may enter the event. The name itself is the data. |
| `eves` | `.*` | `interlude_name` | Intro sequence | Event | `` | Intro/outro sequence from intrlude.val. |
| `eves` | `.*` | `(terrain_mask\|terrain_disable_mask\|opt_terrain)` | Track pieces shown | Event | `bits` | Which optional track pieces (ramps, gates, barriers) are present in this event. |
| `eves` | `.*` | `(start_point\|attacker_start\|gizmo_start\|wrangler_start\|arena_place_a\|arena_place_b)` | Start position | Event | `m` | Position (x, z) in metres. |
| `eves` | `.*` | `(damage_factor\|player_damage_tweak)` | Damage multiplier | Damage | `x` | Scales crash damage in this event (player_damage_tweak: only for the player). |
| `eves` | `.*` | `trkshad_force_brightness` | Track shadow light level | Graphics | `0 to 1` | Overrides every track shadow's light level for this event (see shadow.val). |
| `eves` | `.*` | `(flag_offset\|greenflag_lon\|rtt_greenflag_lon\|offtrack_flag_offset\|force_ytc_on\|rounds\|placer_dist\|shortcut_check_lon\|shortcut_side\|whip_around_start_t\|over_and_back\|gate_race\|home_eve\|in_demo\|mode\|champion_page\|display_order\|player_driver\|rtt_driver\|pos\|default_car\|default_pos\|soccer_steer\|intro_sample)` | Event setting | Event | `` | Setting read by the Eve loader. Exact effect not decoded. |
| `drivers` | `Driver` | `name` | Driver name | Driver | `` | Name shown in results. |
| `drivers` | `Driver` | `number` | Car number | Driver | `` | Number on the car. |
| `drivers` | `Driver` | `chassis` | Car | Driver | `` | Chassis the driver races. |
| `drivers` | `Driver` | `body_color` | Body colour | Driver | `` | Car colour. |
| `drivers` | `Driver` | `body_style` | Body style | Driver | `` | Body style (e.g. chevy). |
| `drivers` | `Driver` | `rank` | Skill rank | Driver | `` | Rank of the driver; lower ranks are better. |
| `drivers` | `Driver` | `(road_course_rank\|short_course_rank\|speedway_rank\|super_speedway_rank\|race_image\|ui_image)` | Rank or picture per track type | Driver | `` | Never looked up by name. |
| `drivers` | `Driver` | `(group_#\|sample)` | Driver setting | Driver | `` | Group or speech sample of the driver. |
| `drivers` | `Info` | `(can_pit\|car_len\|car_wid\|lite_grip\|max_pack_size\|yellow_flags\|is_trailer)` | League setting | League | `` | League-wide setting (pit stops, car size, grip, pack size, yellow flags). |
| `track_rules` | `AI` | `min_lookahead` | Shortest AI look-ahead | AI | `s` | Least time ahead the AI aims its steering. \| |
| `track_rules` | `AI` | `max_lookahead` | Longest AI look-ahead | AI | `s` | Most time ahead the AI aims its steering. \| |
| `track_rules` | `AI` | `min_lookahead_m` | Shortest AI look-ahead distance | AI | `m` | Least distance ahead the AI aims its steering. |
| `track_rules` | `AI` | `fuel_per_lap` | Fuel per lap | AI | `gal` | Fuel a car uses each lap. |
| `track_rules` | `AI` | `pit_side` | Pit side | AI | `-1 or 1` | Side of the track the pit lane is on. |
| `track_rules` | `AI` | `(rtt_finish_lon\|rtt_pack_lon\|rtt_reset_lon\|rtt_greenflag_lon)` | Rolling start distance | AI | `m` | Distance along the track for a rolling-start stage (pack up, green flag, reset, finish). |
| `track_rules` | `AI` | `(checks\|moveout_factor\|push_lat_sens\|yellow_moveout_f\|pitlane_penalty#\|track_type)` | AI setting | AI | `` | Setting read by the AI. Exact effect not decoded. |
| `track_rules` | `Physics` | `dirt_track` | Dirt track | Physics | `yes/no` | Cars use their dirt tyre values (FrontDirt/RearDirt in physics.val). |
| `track_rules` | `Physics` | `restrictor_plate` | Restrictor plate | Physics | `yes/no` | Cars use their restrictor-plate engine (EngineRestrictor in physics.val). |
| `track_rules` | `Physics` | `qualify_laps` | Qualifying laps | Race | `` | Laps in qualifying. |
| `track_rules` | `Physics` | `wear_factor` | Tyre wear | Physics | `x` | Scales tyre wear. |
| `track_rules` | `Physics` | `track_type` | Track type | Race | `` | Road Course, Short Course, Speedway... |
| `track_rules` | `Skill` | `easy_skill_range` | AI consistency (all difficulties) | AI difficulty | `` | The only difficulty value of this section the game looks up. |
| `track_rules` | `AI.*Sim.*` | `(speed_factor\|skill_range)` | AI speed and consistency | AI difficulty | `` | Speed factor and consistency of the AI at this difficulty. |
| `engine_sound` | `.*` | `sound` | Sound sample | Sound | `file` | Sample played (.sfx). |
| `engine_sound` | `.*` | `sample_rpm` | Recorded engine speed | Sound | `rpm` | Engine speed the sample was recorded at; it is pitched from there. |
| `engine_sound` | `.*` | `(focus_volume\|gain)` | Volume | Sound | `0 to 1` | Volume of the sample. |
| `engine_sound` | `.*` | `nonfocus_volume` | Volume for other cars | Sound | `0 to 1` | Never looked up by name. |
| `engine_sound` | `.*` | `rpm_factor` | Pitch factor | Sound | `x` | Scales how fast the pitch rises with engine speed. |
| `engine_sound` | `.*` | `t#` | Blend point | Sound | `rpm` | Engine speed of a cross-fade point. |
| `wheel_models` | `.*` | `(rim_diameter\|tire_diameter\|width)` | Wheel size | Wheel | `in` | Size of the wheel model. |
| `wheel_models` | `.*` | `model` | Model | Wheel | `file` | Wheel model file. |
| `wheel_models` | `.*` | `base` | Model base name | Wheel | `` | Base name of the wheel models. |
| `wheel_models` | `.*` | `lod#` | Switch distance | Wheel | `m, on/off` | Distance for a detail level. |
| `wheel_models` | `fast_remap` | `.*\\.tex` | Blur texture | Wheel | `file` | Texture swapped in for this one when the wheel spins fast. The list is walked, so the name is the data. |
| `track_particles` | `.*` | `(texture\|model\|tex)` | Texture or model | Look | `file` | Image or model the effect draws. |
| `track_particles` | `.*` | `(gravity\|drag\|wind\|random_wind\|max_life\|spew_rate\|num_per_spew\|alpha_constant\|alpha_ramp\|random_scalar)` | Particle setting | Particles | `` | How particles fall, drift, live and fade. |
| `track_particles` | `.*` | `(offset\|axis\|uv\|anchor)` | Placement | Placement | `` | Where the effect sits. |
| `track_particles` | `rotator` | `rads_per_sec` | Spin speed | Motion | `rad/s` | Speed of the spinning part. |
| `track_particles` | `.*` | `(on\|off\|t#\|start\|finish)` | Timing | Timing | `s` | When the effect turns on and off. |
| `event_props` | `.*` | `(.*_entrance\|.*_inside\|gate#_start\|.*_pos#)` | Place marker | Home town | `` | Position and facing of a home-town place: where you enter it, where you stop inside it, or where a car is parked. Decoded here to metres. |
| `event_props` | `.*` | `frame#` | Position and rotation | Placement | `` | Position and orientation packed into 64 characters. Decoded here to metres. |
| `event_props` | `.*` | `(basis_x\|basis_y\|basis_z)` | Rotation axis | Placement | `` | One axis of the 3x3 rotation of the object. |
| `event_props` | `.*` | `origin` | Position | Placement | `m` | Position (x, y, z) in metres. |
| `event_props` | `.*` | `circle` | Circle | Outline | `m` | Centre (x, z) and radius of a circular area, in metres. |
| `event_props` | `.*` | `(pt\|lp)` | Point | Waypoint | `m` | Map point (x, z) in metres. |
| `event_props` | `.*` | `(rad\|max_radius\|min_radius)` | Radius | Waypoint | `m` | Radius around the point. |
| `event_props` | `.*` | `speed` | Speed | Waypoint | `` | Speed at this waypoint. |
| `event_props` | `.*` | `(min_lookahead\|max_lookahead\|go_directly_dist\|repath_thresh\|vel_correct_dist\|vel_correct_min\|curvature_dist\|curvature_scale\|start_mod\|end_mod\|speed_f\|correct\|min\|max\|value\|base_lon\|dir)` | Path-following setting | AI path | `` | Setting of a scripted AI path (look-ahead, re-path and speed correction). |
| `track_rules` | `Info` | `house_car_frame#` | Parked car position | Track info | `` | Position and facing of a parked house car. Decoded here to metres. |
| `default_props` | `.*` | `dyno` | Prop type | Prop | `` | Name of the prop (a section of obstacle.val). |
| `default_props` | `.*` | `(unfloat_frame#\|frame#)` | Position and rotation | Prop | `` | Packed position and orientation, decoded here to metres. |
| `default_props` | `.*` | `sound` | Ambient sound | Prop | `file` | Sound the prop plays. |
| `default_props` | `.*` | `volume` | Ambient sound volume | Prop | `0 to 1` | Volume of the sound. |
| `car_efx` | `.*` | `(texture\|flare_texture)` | Texture | Look | `file` | Image drawn by the effect. |
| `car_efx` | `.*` | `(offset\|arm\|dir\|axis\|anchor)` | Placement | Placement | `` | Where on the car the effect is mounted and which way it points (x, y, z). |
| `car_efx` | `.*` | `(gravity\|drag\|wind\|spread\|count\|col_density)` | Particle setting | Particles | `` | How the smoke or sparks fall, drift and spread. |
| `car_efx` | `.*` | `(uv\|show_model)` | Look | Look | `` | Texture coordinates, or whether the mount model is drawn. |
| `effects` | `.*` | `(tex\|texture\|resource\|name)` | Texture or effect | Look | `file` | Image or effect file used. |
| `effects` | `.*` | `(red\|green\|blue\|alpha\|color\|blend)` | Colour | Look | `` | Colour and blending of the effect. |
| `effects` | `.*` | `(radius\|size\|offset\|slide\|u#\|v#\|start_t\|frequency\|min_lap)` | Effect setting | Effect | `` | Size, position, timing or frame of the effect. |
| `track_fireworks` | `.*` | `(system\|list\|particle\|smoke\|flipbook\|events\|type\|name\|effect)` | Effect part | Fireworks | `` | Name of a particle system, list or flipbook that makes up the firework. |
| `track_fireworks` | `.*` | `(alpha\|alpha_constant\|alpha_ramp\|brightness\|color\|delay\|drag\|end_radius\|gravity\|interval\|lifetime\|max_count\|max_life\|radius\|random_spread\|speed\|spew_rate\|start_radius\|texture\|trigger)` | Particle setting | Fireworks | `` | How the firework particles look, fall and fade. |
| `track_fireworks` | `.*` | `.*_race\|eve_win\|normal_race` | Event type | Fireworks | `` | Event type this firework list plays after. The list is walked, so the name is the data. |
