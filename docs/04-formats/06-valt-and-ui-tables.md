---
id: "06-valt-and-ui-tables"
title: "Proprietary Format: `VALT` Key/Value Tables & `LAYT`/`LANG`/`SETU`"
sidebar_position: 6
description: "Complete specification of Monster Games' nested `VALT` (`.val`) configuration/physics/track tables\u2014including exact `SLUS_209.10` lookup/inheritance semantics (`0x00135C80`), companion UI table formats (`LAYT`, `LANG`, `S"
tags: ["authored-code-verified", "formats"]
---

# Proprietary Format: `VALT` Key/Value Tables & `LAYT`/`LANG`/`SETU`

> **What this page is:** Complete specification of Monster Games' nested `VALT` (`.val`) configuration/physics/track tables—including exact `SLUS_209.10` lookup/inheritance semantics (`0x00135C80`), companion UI table formats (`LAYT`, `LANG`, `SETU`), and the full auto-extracted catalog of traced `VALT` physics and game keys.
> **Applies to:** `SLUS_209.10`, `eod-recomp` (`main`).
> **Primary source files:** `src/cooker/formats.cpp`, `tools/valt.py`, `tools/formats/valt_schema.py`, `tools/formats/valt_schema_rules.py`, `tools/formats/{layt,lang,setu}.py`.

## 1. `VALT` Structure & Exact Runtime Lookup Contract (`0x00135C80`)

A `VALT` member (`.val` inside `.TRK`, `.CAR`, or `.RES`) is a nested text/structured key-value table made of named `[Section]` blocks that can inherit from a parent section:

- **Case-insensitive lookup (`0x00135C80`):** Section and key names compare without regard to ASCII case.
- **First-match wins:** If a key appears multiple times inside one section, the first pair wins.
- **Parent inheritance:** If a key is absent from a section, `SLUS_209.10` walks up to the section's declared parent.
- **Modding use:** Vehicle handling, suspension (`[Front]`/`[Rear]` rate, bump, rebound, camber, toe, sway), tires, engine torque, gear ratios, damage tuning, track metadata, and NASCAR series rosters (`mod_cars.val`) are all driven by `VALT` tables.

## 2. Companion Table Formats (`tools/formats/`)

| Format | Parser Module | Purpose |
| :--- | :--- | :--- |
| **`LAYT`** | `tools/formats/layt.py` | Retail PS2 UI screen layout coordinates, widget hierarchy, and anchors |
| **`LANG`** | `tools/formats/lang.py` | Localized string tables resolved by event/menu display helpers |
| **`SETU`** (`.gar`) | `tools/formats/setu.py` | Garage setup presets (tyre pressures, gear ratios, final drive, fuel). **Note:** Retail `SLUS_209.10` never calls `ResourceGet` (`0x00132638`) for `SETU`; `eod-recomp`'s NASCAR audio/transmission hook (`src/hle_nascar_audio.h`) reads track-class gearing directly from `mod_cars.val`. |

```sh
# Rebuild VALT schema database against a retail disc or inspect a .val file
python3 tools/valt.py --help
python3 tools/formats/valt_schema.py --help
```

## Complete Traced `VALT` Key & Section Rules (353 rules)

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

## Next Steps

- **Continue Track 4 →** [Audio: PS2 SPU2 ADPCM, `SFX0`, `SPEECH.BNK`, `.pss` & ESFX](07-audio-spu2-and-esfx.md)
