# Plant layouts

A layout describes a line in YAML: its parts, placement and feeds, devices, items, and visual lamps/pairs. A [plant model](Plant-models) binds to a layout and wires signals to PLC tags so `logicly.plant` simulates item motion automatically.

Download the [layout schema](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/examples/schemas/layout.schema.json) for editor completion (or generate a workspace schema with `logicly harness schema` if you [define your own parts](Define-your-own-parts#check-it)).

Jump to: [Harness setup](#name-it-in-the-harness) · [Write one](#write-one) · [Placement](#how-a-part-is-placed) · [Process factories](#process-factories) · [Guides & friction](#guides-ends-and-friction) · [Repeats](#repeat-a-block) · [Lamps & pairs](#lamps-and-pairs) · [Wire a model](#wire-a-model) · [Check it](#check-it)

## Name it in the harness

```yaml
version: 1
harness:
  project: StackingChainSim
  models: [tests/models/stacking.py]
  layouts: [tests/layouts/stacking.layout.yaml]
```

Layout paths are relative to the workspace root and must not sit inside a spec root. `logicly harness check`, `logicly test validate`, and every run validate all listed layouts before holding a target. For a step-by-step authoring walkthrough, see [Build a plant from a layout](Build-a-plant-from-a-layout).

## Write one

Units: lengths in **mm**, speeds in **mm/s**, times in **ms**, headings in **degrees counterclockwise from +x**.

```yaml
version: 2

items:
  CARTON: { length_mm: 400, width_mm: 300, height_mm: 250 }

parts:
  CV101:
    belt: { length_mm: 3000, width_mm: 600, speed_mms: 500 }
    at: [0, 0, 800]
    heading: 0
    feeds: CV102
  CV102:
    roller: { length_mm: 1500, width_mm: 600, speed_mms: 500 }

devices:
  M101: { motor: { start_ms: 200 }, on: CV101, at_mm: 0 }
  PE101: { photo_eye: { height_mm: 50 }, on: CV101, at_mm: 2900, side: left }
```

Give one anchor part `at` (upstream end of its centreline on the conveying surface) and `heading`; connected parts without `at` place automatically from their feeds (`CV102` above starts where `CV101` ends). A part with no `feeds` holds items at its end. For custom machine kinds, see [Define your own parts](Define-your-own-parts).

### Stock parts

| Part       | Dimensions                                                              | Use                                                                                          |
| ---------- | ----------------------------------------------------------------------- | -------------------------------------------------------------------------------------------- |
| `belt`     | `length_mm`, `width_mm`, `speed_mms`, optional `rise_mm`                | Belt conveyor (`rise_mm` makes an incline/decline)                                           |
| `roller`   | `length_mm`, `width_mm`, `speed_mms`                                    | Driven roller bed / accumulation zone                                                        |
| `chain`    | `length_mm`, `width_mm`, `speed_mms`                                    | Chain conveyor                                                                               |
| `merge`    | `length_mm`, `width_mm`, `speed_mms`                                    | Rollers fed from a side                                                                      |
| `divert`   | `length_mm`, `width_mm`, `speed_mms`                                    | Rollers with a pusher discharging out a side                                                 |
| `transfer` | `length_mm`, `width_mm`, `speed_mms`                                    | Rollers with a lift discharging out a side                                                   |
| `curve`    | `radius_mm`, `angle_deg`, `width_mm`, `speed_mms`                       | Arc turn (`angle_deg > 0` turns left; `radius_mm > width_mm/2`, measured on centreline)      |
| `elevator` | `loop_mm`, `speed_mms`, `release_mm`, `reach_mm`, `rise_mm`, `width_mm` | Carrier loop releasing `reach_mm` ahead and `rise_mm` above loading (`width_mm <=` fed part) |
| `panel`    | `length_mm`, `width_mm`                                                 | Cabinet holding non-path devices                                                             |

`feeds` accepts:

- A part name (into its start), e.g. `CV102`
- Into a merge's side: `{ part, side, at_mm }`
- Out of a divert or transfer side: `{ part, from, at_mm }`
- Off the line through an interface device: `{ exit: INTERFACE }`

### How a part is placed

A feed joins one part's out port to the next part's in port, placing whichever lacks `at` (forward from a placed feeder, or backward from a placed downstream part such as a merge). Optional join offsets in version 2 default to `0`:

| Field       | Meaning                                                                                   |
| ----------- | ----------------------------------------------------------------------------------------- |
| `gap_mm`    | Longitudinal gap before the next part starts                                              |
| `offset_mm` | Lateral shift (positive left, negative right)                                             |
| `step_mm`   | Vertical drop down to the next part (climbing parts use `rise_mm`, never a negative step) |

```yaml
CV301:
  {
    belt: { length_mm: 2000, width_mm: 600, speed_mms: 500 },
    feeds: { part: CV302, offset_mm: -100, step_mm: 20 },
  }
```

- **Side feeds:** On a feed into or out of a side, `offset_mm` runs along that side: a positive one puts the part that joins the side that far upstream of `at_mm` on a left side and that far downstream of it on a right side. The side's guide opens about where that part lies.
- **Meets:** Any join connecting two already-placed parts (or closing a loop) must meet within **1 mm** and **0.01 degrees** end-to-start (side joins must cross inward/outward). Side joins default square to the side. For an angled spur (30 or 45 degrees), state its `end: { angle_deg }`: the join places it at that angle to the side, its end cut to lie along it.
- **Version 1 compatibility:** `version: 1` requires explicit `at`/`heading` on every part, has a 10 mm meet tolerance, and does not support `curve`, `repeats`, shared `motor`, `guides`/`end`/`friction`, or custom parts. Neither version accepts `gap_mm` on a `chain` or `drop_ms` on an `elevator`.

### Stock devices and signals

Each device sits `on` a part at `at_mm` along its path (except on a `panel`).

| Device            | Options                                               | Signals it writes  | Signals it reads                  |
| ----------------- | ----------------------------------------------------- | ------------------ | --------------------------------- |
| `photo_eye`       | `height_mm`                                           | `blocked`          | `dead`                            |
| `prox`            | `window_mm`                                           | `made`             | `dead`                            |
| `motor`           | `start_ms`, `speed_mms` (for lift chains)             | `running`, `ready` | `run`, `no_feedback`, `not_ready` |
| `valve`           |                                                       |                    | `on`                              |
| `stop`            | `travel_mm`, `out_ms`, `back_ms`, `valve`, `switches` |                    | `stuck`                           |
| `pusher`          | as `stop`, plus `into: exit` to discharge off-line    | `pushed`           | `stuck`                           |
| `lift`            | as `stop`, plus `motor`                               |                    | `stuck`                           |
| `station`         | `window_mm`                                           | `occupied`         | `dead`                            |
| `button`          | `normally_closed`                                     | `pressed`          | `press`                           |
| `relay`           | `stops` (motors it cuts)                              | `healthy`          | `trip`                            |
| `pressure_switch` | `supplies` (actuators on its air)                     | `ok`               | `off`                             |
| `interface`       |                                                       | `ready`            | `allow`                           |
| `horn`, `beacon`  |                                                       |                    | `on`                              |
| `stack_light`     | `colors`                                              |                    | each colour                       |

Signal & sensing behavior:

- **Beam & pulse timing:** A `photo_eye` casts across its own part at `height_mm` (ignoring taller/adjacent parts); a `prox` detects items within `window_mm`. A 300 mm carton at 400 mm/s past a 50 mm window stays visible for 1 s; models tick at most every 100 ms and can miss shorter pulses.
- **Part signals:** Carrying parts write `count` and `entered` and read `jam`; elevators write `loaded`. Custom parts/devices expose the signals matching their capabilities ([Define your own parts](Define-your-own-parts#wire-it)).
- **Visit counting:** `entered` and `pushed` count an item once per visit (rocking back over a seam does not double-count; a loop needs at least three parts to recount each lap). A pusher's `pushed` counts items entering the side discharge (or exiting with `into: exit`), not cylinder strokes.
- **Unwired defaults:** Every unwired input signal defaults to off, except an `interface`'s `allow`, which defaults to on.

### Multi-controller parts and shared motors

- **Controller label:** In a multi-controller harness, add `controller: <name>` to a part so the [Plant view](Plant-view) labels its card (signal routing still comes solely from `wiring`).
- **Shared motor (version 2):** A carrying part (`belt`, `roller`, `chain`, `merge`, `divert`, `transfer`, `curve`) with no motor of its own can name `motor: M106` to run with a motor on another part at its own `speed_mms` after that motor's `start_ms`. A part may have at most one drive (its own motor or a named one, not both).

## Process factories

Version 2 layouts can combine continuous fluid networks with discrete conveyors in the same file. Define optional named `fluids` (`color`, `density_kg_l`, `heat_capacity_kj_kg_k`; default `water`), place standalone process parts with explicit `at` coordinates (hybrid `filler` and `dumper` bridges place on their host conveyor via `on` and `at_mm` instead of `at`), connect ports with `feeds`, and mount process instruments under `devices`:

```yaml
version: 2

fluids:
  syrup: { color: '#D97706', density_kg_l: 1.25, heat_capacity_kj_kg_k: 3.4 }

parts:
  SRC_WATER:
    source: { pressure_kpa: 220, temp_c: 20, rated_flow_lpm: 300 }
    at: [0, 3200, 1800]
    feeds: V_WATER
  V_WATER:
    control_valve: { rated_flow_lpm: 240, stroke_ms: 400 }
    at: [1400, 3200, 1800]
    feeds: { part: MIX_TANK, to_port: top }
  MIX_TANK:
    tank: { capacity_l: 100, height_mm: 1600, diameter_mm: 1100, initial_level_pct: 25 }
    at: [3000, 2600, 0]
    feeds: { part: P_TRANS, from_port: bottom }
  P_TRANS:
    pump: { rated_flow_lpm: 180, max_head_kpa: 250, start_ms: 300 }
    at: [4500, 2600, 200]

devices:
  LT_MIX: { level_tx: { unit: pct }, on: MIX_TANK }
  LSH_MIX: { level_switch: { at_pct: 85 }, on: MIX_TANK }
  PT_DISCH: { pressure_tx: {}, on: P_TRANS }
```

### Process equipment and instruments

| Part             | Key options                                                                                                                     | Signals it writes                                             | Signals it reads                 |
| ---------------- | ------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------- | -------------------------------- |
| `tank`           | `capacity_l`, `height_mm`, `diameter_mm`, `initial_level_pct`, `initial_temp_c`, `initial_fluid`, `ambient_temp_c`, `heater_kw` | `level_pct`, `volume_l`, `temp_c`, `overflow`, `empty`        | `heater_pct`                     |
| `source`         | `fluid`, `pressure_kpa`, `temp_c`, `rated_flow_lpm`                                                                             | `flow_lpm`, `pressure_kpa`                                    | `enable` (defaults on)           |
| `drain`          | `pressure_kpa`                                                                                                                  | `flow_lpm`, `total_l`                                         |                                  |
| `pump`           | `rated_flow_lpm`, `max_head_kpa`, `start_ms`                                                                                    | `running`, `flow_lpm`, `discharge_kpa`, `dry_run`, `deadhead` | `run`, `speed_pct`, `fault`      |
| `control_valve`  | `rated_flow_lpm`, `stroke_ms`, `fail_position_pct`                                                                              | `position_pct`, `opened`, `closed`, `flow_lpm`                | `command_pct`, `open`, `stuck`   |
| `heat_exchanger` | `duty_kw`, `cooling`, `volume_l`, `length_mm`, `diameter_mm`                                                                    | `outlet_temp_c`, `flow_lpm`                                   | `command_pct`, `enable`, `fault` |
| `header`         | `length_mm`, `diameter_mm`                                                                                                      | `pressure_kpa`, `temp_c`                                      |                                  |
| `pipe`           | `diameter_mm`, `length_mm`, `waypoints`                                                                                         | `flow_lpm`, `pressure_kpa`, `temp_c`, `filled`                |                                  |
| `filler`         | `on`, `at_mm`, `target_l`, `rated_flow_lpm`, `window_mm`                                                                        | `present`, `filling`, `full`, `fill_pct`, `flow_lpm`          | `open`, `command_pct`            |
| `dumper`         | `on`, `at_mm`, `rated_flow_lpm`, `window_mm`, `fluid`                                                                           | `present`, `dumping`, `empty`, `flow_lpm`                     | `enable`                         |

| Instrument     | Options                     | Signals it writes  | Signals it reads |
| -------------- | --------------------------- | ------------------ | ---------------- |
| `level_tx`     | `unit: pct` or `unit: l`    | `value` (analog)   | `fault`          |
| `flow_tx`      |                             | `value`, `total_l` | `fault`          |
| `pressure_tx`  |                             | `value` (kPa)      | `fault`          |
| `temp_tx`      |                             | `value` (C)        | `fault`          |
| `level_switch` | `at_pct`, `normally_closed` | `tripped` (bool)   | `fault`          |

- **Pipe feeds:** Process feeds accept optional `from_port`, `to_port` (e.g. `top`, `bottom`, `side`, `in`, `out`), `diameter_mm`, `length_mm`, and explicit 3D `waypoints`. Pipes route orthogonally in 3D automatically when `waypoints` are omitted.
- **Hybrid bridges:** A `filler` fills discrete containers resting on conveyor `on` at `at_mm` from upstream process flow; a `dumper` empties filled containers back into a downstream process vessel. Neither takes `at` or `heading`.
- **Analog wiring:** Wire analog signals (`value`, `command_pct`, `speed_pct`, `heater_pct`, etc.) directly to `REAL`, `LREAL`, or integer PLC tags (rounded and range-checked for integers). Whole-tag analog wires cannot address single bits.

### Guides, ends and friction

Version 2 layouts can tune physical properties; omitted fields use these defaults:

```yaml
items:
  CARTON: { length_mm: 400, width_mm: 300, height_mm: 250, mass_kg: 4, friction: 0.4 }

parts:
  CV301:
    belt: { length_mm: 3000, width_mm: 800, speed_mms: 500, friction: 0.7 }
    guides:
      sides: both
      height_mm: 200
      opens: [{ side: left, from_mm: 100, to_mm: 400 }]
      funnel: { from_mm: 500, to_mm: 1200, width_mm: 500 }
    end: { wall_mm: 250 }
```

| Field          | On                                        | Default                    | Meaning                                                                                 |
| -------------- | ----------------------------------------- | -------------------------- | --------------------------------------------------------------------------------------- |
| `mass_kg`      | An item                                   | 5                          | Its mass, in kg                                                                         |
| `friction`     | An item                                   | 0.5                        | Its friction. Two things slide on each other at the mean of their two frictions         |
| `friction`     | A part's kind, as `belt: { …, friction }` | 0.6                        | Its bed's friction, or an elevator carrier's                                            |
| `tip_deg`      | An elevator's kind                        | 40                         | How far its carrier pitches front down to release, more than 0 and less than 90 degrees |
| `guides`       | A part that carries items                 | A guide along each side    | Its guides, below                                                                       |
| `end`          | A part that carries items                 |                            | What is at its end, below                                                               |
| `thickness_mm` | A stop                                    | 20                         | Its plate's thickness along its part, downstream of its place                           |
| `paddle_mm`    | A pusher                                  | 500                        | Its paddle's length along its part, centred on its place                                |
| `force_n`      | A pusher                                  | 500                        | The most it pushes with, in N. Against an item held harder, its paddle stalls           |
| `chains_mm`    | A lift                                    | Its part's length less 100 | Its chains' length along its part, centred on its place                                 |

`guides` holds:

| Field       | Default | Meaning                                                                                                                                                          |
| ----------- | ------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `sides`     | `both`  | Which sides have a guide: `both`, `left`, `right` or `none`                                                                                                      |
| `height_mm` | 120     | How far above the surface they stand                                                                                                                             |
| `friction`  | 0.1     | Their friction                                                                                                                                                   |
| `opens`     |         | Where a side stands open, each `{side, from_mm, to_mm}` in mm along the part. A side is open of itself where a feed or a pusher crosses it                       |
| `funnel`    |         | `{from_mm, to_mm, width_mm}`: the guides close in from the part's width at `from_mm` to `width_mm` apart at `to_mm`, and hold that to the end. A straight part's |

`end` holds:

| Field       | Default                               | Meaning                                                                                                           |
| ----------- | ------------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| `wall_mm`   | 120                                   | Where the part feeds nothing: how high the wall across its end stands                                             |
| `drop_mm`   | 500 mm below the layout's lowest part | Where it feeds an exit: how far below its end an item falling from it has left                                    |
| `angle_deg` | 90, a square end                      | Where a straight, level part feeds into a side: the angle its end makes with its path, more than 0 and at most 90 |

An end at an `angle_deg` is cut to lie along the side it feeds, its longer edge on the side the feed names, so items cross onto the fed part with no corner over it and no gap before it. The part's `length_mm` runs down its middle to the cut, and the feed's `at_mm` is where the middle of the cut meets the side. The fed part is straight and level too.

```yaml
SPUR:
  belt: { length_mm: 2000, width_mm: 600, speed_mms: 500 }
  end: { angle_deg: 45 }
  feeds: { part: MAIN, side: left, at_mm: 1500 }
```

`logicly harness check` refuses physically impossible settings as `world` findings (such as zero friction on both bed and items, an elevator prox too narrow to catch a 100 ms tick, a pusher paddle extending into the next part, or a funnel narrower than all items) and tells you the exact minimum or change required.

## Repeat a block

In `version: 2`, `repeats` generates repeated stations or zones using `$n` (`n: 4` expands 1..4; `n: [8, 7, ..., 1]` expands in the exact order listed).

**Devices along a part** (`from_mm + k * pitch_mm`, negative `pitch_mm` runs upstream):

```yaml
repeats:
  - n: [8, 7, 6, 5, 4, 3, 2, 1]
    on: CHAIN
    from_mm: 300
    pitch_mm: 1200
    devices:
      FINGER$n:
        stop:
          travel_mm: 100
          out_ms: 300
          back_ms: 300
          valve: VALVE$n
          switches: { out: REED$n }
      VALVE$n: { valve: {} }
      REED$n: { prox: {} }
      PROX$n: { prox: { window_mm: 25 }, at_mm: -50 }
```

**Parts in line** (chained in `n` order; omit `at`, `heading`, `feeds` on parts inside the block):

```yaml
parts:
  CV300:
    belt: { length_mm: 2000, width_mm: 600, speed_mms: 500 }
    at: [0, 0, 800]
    heading: 0
    feeds: ZONE1
  CV310: { belt: { length_mm: 2000, width_mm: 600, speed_mms: 500 } }
repeats:
  - n: 4
    feeds: CV310
    parts:
      ZONE$n: { roller: { length_mm: 1500, width_mm: 600, speed_mms: 500 } }
    devices:
      PE$n: { photo_eye: { height_mm: 50 }, on: ZONE$n, at_mm: 1400, side: left }
```

`$n` rules:

- Every part and device name in the block must contain `$n` (after the first letter; `ST$nn` becomes `ST3n`).
- `$n` is also expanded in reference fields: `on`, `valve`, `motor`, `switches`, `stops` and `supplies`. It is refused in a repeat's own `on`/`feeds`, a part's `controller`, or numeric/enum fields.
- Entries are unique integers `1..999999` (unpadded), up to 1,000 copies. Lamps and pairs are written out explicitly.
- **Expansion order & world hashes:** Repeats expand after hand-written entries in file order, then `n` order. Because entity order is part of a world's hash, rewriting a repeated plant in a different order changes its world hash even if physics behave identically.

## Lamps and pairs

Lamps show a tag's value as named states in the [Plant view](Plant-view); pairs show plant truth beside PLC belief and highlight **Parted** when they disagree.

```yaml
lamps:
  STN1_STATUS:
    on: STATION1
    tag: Stn01.Status
    states:
      - { is: 0, says: Released }
      - { is: 1, says: Holding, tone: ok }
      - { is: 3, says: Not holding, tone: fault }
    else: { says: Unknown, tone: warn }

pairs:
  COUNT: { on: CHAIN, at_mm: 9200, truth: SIM_TrueOnChain, belief: ItemCount.ACC, says: Items }
```

| Field                     | Lamp / pair | Meaning                                                                              |
| ------------------------- | ----------- | ------------------------------------------------------------------------------------ |
| `on`                      | Both        | Host part or device (`at_mm` optional on parts, defaults to midpoint)                |
| `tag`                     | Lamp        | Single bit, integer, or REAL tag                                                     |
| `states`                  | Lamp        | Value mappings (`is`, `says`, optional `tone`: `off`, `ok`, `busy`, `warn`, `fault`) |
| `else`                    | Lamp        | Fallback label or `{ says, tone }` (defaults to raw number)                          |
| `truth`, `belief`, `says` | Pair        | Two distinct tags (model truth vs. PLC belief) and short display label               |

All layouts in a harness combined may read at most **256 distinct tags** for lamps and pairs (prefix with `<controller>/` in multi-controller systems).

## Wire a model

Map `NAME.signal` to a tag or bit in your model's `wiring` dictionary:

```python
wiring = {
    "M101.run": "Local:3:O.Data.0",
    "PE101.blocked": "SIM_Local_1_I.Data.0",
    "CV101.jam": "SIM_JamZone1",
    "CV101.count": "SIM_TrueOnInfeed",
}
```

- **Whole-word ownership:** Any word a wire writes a bit of belongs wholly to the model (unwired bits write `0`; specs and start resets are refused if they write that word). Words write using the tag's native integer type (so bit 7 alone on a `SINT` is `-128`).
- Prefix addresses with `<controller>/` in multi-controller harnesses. See [Python model reference](Python-model-reference#lines).

## Check it

```sh
logicly harness check
logicly harness layout --json
```

`logicly harness check` (and `logicly test validate`) checks layouts, custom definitions, overlays, and model wiring before any target is held, reporting each issue at its exact file, line, and suggested fix:

| Rule                                   | What it checks                                                                            |
| -------------------------------------- | ----------------------------------------------------------------------------------------- |
| `shape`, `version`, `name`             | Field types/ranges, v1 restrictions, duplicate names across parts/devices/repeats         |
| `reference`, `placement`, `connection` | Missing targets, 10 km world bound, device bounds, join meet tolerances (1 mm / 0.01 deg) |
| `device`, `world`, `definition`        | Motor/valve/switch assignments, physical constraints, workspace custom part definitions   |
| `wiring`, `overlay`                    | Missing or mistyped PLC tags, model-owned word conflicts, 256-tag overlay limit           |

The final `world` check names the first placement that cannot be built. Generated guides and ends appear under their part. Correct the layout and check again.

- A belt's rounded ends have a fixed 10 mm radius. Its length along the slope and its width must both exceed 20 mm.
- An inside guide needs room between the belt and the centre of a curve. Increase the radius or narrow the belt.
- A photo eye's beam must fit within 10 km even when both ends are in bounds. Its length comes from the width of the part it crosses.

Written words whose type the project does not declare (such as raw module addresses like `Local:1:I.Data`) are refused at runtime: wire the simulation's `SIM_` tag instead.

Example diagnostics (`harness check` shows exact join chains when a meet misses):

```text
tests/layouts/conveyors.layout.yaml:10 parts.CV102.feeds: error connection: CV102 does not meet CV103's start: it hands on at (4500, 0, 800) and CV103's start is at (4550, 0, 800), 50 mm apart, where a join meets within 1 mm. CV102 is placed from CV101's at through CV101 (3000 mm) and CV102 (1500 mm); CV103 by its own at. So leave out CV103's at and heading, which a join gives, or correct a length, a curve or a feed's gap_mm, offset_mm or step_mm in either chain
```

`logicly harness layout` prints resolved start/end coordinates, headings, derived joins (`placed_by` in `--json`), and shared motors (exiting `1` on findings):

```text
  CV105     belt from (8400, 4300, 2000) to (8400, 900, 800), heading 270, placed back from CV105B's start
  CV105B    belt from (8400, 900, 800) to (8400, 300, 800), heading 270, placed back from CV106's left side at 900 mm, driven by M106
  ELEV      elevator at (-600, 0, 0), releasing at (0, 0, 1000), heading 0
  TURN      curve from (2000, 0, 1000) to (3000, 1000, 1000), heading 0 to 90, placed from CHAIN's end
```
