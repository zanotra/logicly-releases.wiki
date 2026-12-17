# Define your own parts

A machine the stock kinds do not have, such as a turntable, is a part definition in a file the workspace's harness names.
A layout places it by its name, as it places a `belt`, and the plant builds it, checks it and draws it the way it does a stock kind: every stock kind is itself a definition of the same form.

## Write one

Write a `.yaml` file anywhere in the workspace outside the spec root, such as `tests/parts/turntable.yaml`, and name it in the harness's `definitions` in `logicly.yaml`, beside its `layouts`:

```yaml
version: 1
harness:
  layouts: [tests/layouts/turntable.layout.yaml]
  definitions: [tests/parts/turntable.yaml]
```

Each file holds `parts:`, `devices:` or both, maps of definitions by name.
The files are read in the order `definitions` lists them, and nothing else is read as a definition: a folder of other YAML beside them is left alone.
In a system of several controllers, `definitions` sits in the harness beside `layouts`, which every controller's models share.

This turntable is a square deck on a base: its deck carries along its path, and a valve turns it a quarter to the left about its centre, so it then carries out of its left side.

```yaml
# tests/parts/turntable.yaml
parts:
  turntable:
    says: A square deck that carries along its path, and turned a quarter left carries out of its left side.
    params:
      length_mm: { says: 'Its deck, along its path and across it, in mm.', above: 0 }
      speed_mms: { says: 'The speed its deck carries at, in mm/s.', above: 0 }
      turn_ms:
        { says: 'How long it takes to turn a quarter, either way, in ms.', default: 1500, above: 0 }
      friction: { says: "Its deck's friction.", default: 0.6, min: 0 }
      start_ms: { default: 0, by: motor }
    values:
      width_mm: length_mm
      half: length_mm / 2
    path: { line: { length: length_mm, rise: 0 } }
    signals: { run: in, turn: in, turned: out, home: out }
    ports:
      start: {}
      end: { most: 1 }
      side_out: { most: 1, sides: [left], at: half }
    takes: [photo_eye, prox]
    bodies:
      - name: base
        shape: { block: { at: [half, 0, -70], size: [length_mm, length_mm, 40] } }
        friction: 0.6
      - name: deck
        shape: { block: { at: [half, 0, -15], size: [length_mm, length_mm, 30], nose: 5 } }
        friction: friction
        surface: { drive: along, speed: speed_mms, run: run, start_ms: start_ms, look: rollers }
        motion:
          stroke:
            turn: 90
            out_ms: turn_ms
            back_ms: turn_ms
            valve: turn
            switches: { out: turned, back: home }
```

Place it in a version 2 layout as any part, with the valve and the switches its stroke names, as an actuator states them:

```yaml
version: 2
parts:
  TT1:
    turntable: { length_mm: 800, speed_mms: 300 }
    valve: SV1
    switches: { out: ZS1A, back: ZS1B }
    feeds: [MID, { part: SPUR1, from: left, at_mm: 400 }]
devices:
  M_TT1: { motor: {}, on: TT1, at_mm: 100, side: right }
  SV1: { valve: {}, on: TT1, at_mm: 400, side: right }
  ZS1A: { prox: {}, on: TT1, at_mm: 400, side: right }
  ZS1B: { prox: {}, on: TT1, at_mm: 400, side: right }
```

A layout names a back valve only for a stroke with a `back_valve`, and a switch only at an end its stroke has one: each other is refused, naming what the stroke lacks.
Each switch is a device on the part that senses, a stock `prox` or `photo_eye` or one the workspace defines with an eye or a near, so the part must take its kind; and the valve, the switches and a device's motor stand on the part it is on, each belonging to one part or device, so two never name the same one.

A device is defined the same way under `devices:`, and a part takes it by name.
This eye sees across the deck it stands on, at the height a layout gives it:

```yaml
# tests/parts/eye.yaml
devices:
  eye:
    params:
      height_mm: { says: 'Its beam above the surface, in mm.', min: 0 }
    values:
      edge: part.width_mm / 2
      other: edge * -1
    signals: { seen: out }
    eyes:
      - beam: seen
        shape: { ray: { from: [0, edge, height_mm], to: [0, other, height_mm] } }
```

With `takes: [photo_eye, prox, eye]` in the turntable and `tests/parts/eye.yaml` in `definitions`, a layout places one as any device: `PE1: { eye: { height_mm: 50 }, on: TT1, at_mm: 400, side: right }`.

## Wire it

Wire custom parts and devices using the same capability signals as stock kinds ([Python model reference](Python-model-reference)):

- **Parts:** path-carrying parts write `count`/`entered` and read `jam`; loop-carrying parts write `loaded`; stroking parts read `stuck`.
- **Devices:** sensors write their `eye`/`near` signal (such as `seen`) and read `dead`; stroking devices read `stuck`; catch devices write `pushed`.
- **Motors, valves, and switches:** wire them through the layout's motor, valve, and switch devices (`M_TT1.run`, `SV1.on`, `ZS1A.made`), never through internal definition signal names (`run`, `turn`, `turned`, `home`).

```python
wiring = {"M_TT1.run": "TT1_Run", "SV1.on": "TT1_Turn", "ZS1A.made": "TT1_Turned", "TT1.stuck": "SIM_TT1Stuck", "PE1.seen": "SIM_PE1"}
```

Workspace definitions require `version: 2` layouts.

## The form

Units: **mm**, **mm/s**, **ms**, and **degrees** (positive turns left from above). Coordinates `[along, across, up]` use the part's local frame (along path from start, across left, up from surface; device frames mirror `across`/`by`/`turn` when placed on the right side).

### Top-level keys

| Field                      | Purpose                                                                                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `says`                     | One-sentence description shown in `harness layout --json` and generated schemas                                                                        |
| `params`                   | Layout parameters with `says`, optional `default`, and bounds (`min`, `max`, `above`, `below`, `not`, `more_than` + `because`, optional human `range`) |
| `values`                   | Derived constants computed from parameters using single-step arithmetic                                                                                |
| `path`, `along`            | Part path (`line: { length, rise }` or `arc: { radius, angle }`) and optional device `at_mm` span                                                      |
| `signals`                  | Internal signal map (`in` for drives/valves, `out` for switches/beams)                                                                                 |
| `bodies`                   | Geometry (`block`, `strip`, or `wall`) with `friction` and optional `surface` / `motion`                                                               |
| `eyes`, `nears`, `catches` | Device-only sensors (`ray`/`zone`), loop proximity switches, and exit catch zones                                                                      |
| `ports`                    | `start`, `side_in`, `end`, `side_out` with `least`/`most` feed counts (plus `sides`, `at`, `exit`, `into_side`, `fits`, `served_by`, `says`)           |
| `takes`, `needs`, `places` | Allowed devices, required device counts, and device-kind remappings on a part                                                                          |

### Body shapes and motion

| Form                         | Key fields                                                                                                                                                |
| ---------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `block`                      | `{ at: [along, across, up], size: [along, across, up], nose }` (box centered at `at`; moving bodies must be `block`)                                      |
| `strip`                      | `{ along: [from, to], across: [from, to], up: [from, to], nose }` (slab following a straight or curved path)                                              |
| `wall`                       | `{ from: [along, across], to: [along, across], up: [from, to], thickness }` (straight face thickened away from centreline)                                |
| `surface`                    | `drive` (`along`/`across`), `speed`, `run`, `start_ms`, `look` (`belt`/`rollers`/`chains`)                                                                |
| `stroke`                     | `by` and/or `turn` (<180 deg), `out_ms`, `back_ms`, `valve`, optional `back_valve`, `switches: { out, back }`, `collider_off` (`out`/`back`), `force` (N) |
| `cycle`                      | `length`, `speed`, `run`, `start_ms`, optional `pivot`, `keys: [{ at, by, turn }]` (first at `0`, <180 deg per key step)                                  |
| `eyes` / `nears` / `catches` | `eyes`: `{ beam, shape }` (`ray` or `zone`); `nears`: `{ body, at, window, signal }`; `catches`: `{ exit, along, across }`                                |

**Arithmetic and motor parameters:**

- Expressions take one binary op with spaces (`length_mm / 2`) using parameters, `values`, `path_mm`, `at_mm`, or `part.<param>` on a device.
- Only `start_ms` and `speed_mms` may specify `by: motor` (inheriting from the driving motor, validated against the parameter's range).
- A turning body carries its `surface` with it; nested moving bodies are not supported.

## What a workspace cannot define

- Stock kind names or layout keys (`at`, `heading`, `feeds`, `guides`, `end`, `motor`, `valve`, `switches`, `controller`, `on`, `at_mm`, `side`); names must be lowercase `[a-z][a-z0-9_]*`, and body names cannot contain spaces.
- Control devices (`motor`, `valve`, `button`, `relay`, `pressure_switch`, `interface`, `horn`, `beacon`, `stack_light`) or definitions with no body, eye, near, or catch.
- Sensors (`eyes`, `nears`, `catches`) directly on a part (define a device and list it in `takes`).
- More than one motor run, valve, stroke switch pair, or sensor per part/device, or signals reserved for built-in capabilities (`loaded`, `count`, `entered`, `jam`, `stuck`, `dead`, `pushed`).

## Check it

`logicly harness check` and `logicly test validate` check definitions before layouts and report each issue at its exact file and line (typically rule `definition`; YAML syntax uses `shape`, missing files use `reference`, placement/feed issues use `placement`/`connection`/`device`):

```text
tests/parts/turntable.yaml:25 parts.turntable.bodies.0.shape.block.size.2: error definition: turntable, where TT1 places it: its body base is 0 mm up, and a size is more than 0: make it more
```

Validation enforces:

- Valid arithmetic, positive sizes/times/forces, parameter bounds, and 10 km world bounds.
- A `nose` smaller than half the straight strip's shortest dimension. Measure length along the slope.
- Eye beams at most 10 km long, even when both ends are within the world bounds.
- Declared signal directions with no unused or colliding signals.
- Non-overlapping bodies at rest and across swept strokes, unobstructed surfaces, valid eye beams across the part, and side feeds matching where turned surfaces carry.
- File bounds: up to 64 definition files (256 KiB each), 256 definitions total.

Review each finding, including those on the same line. A deck with an oversized nose can also overlap its base. The reader can check clearances and how far a stroke reaches even if its timing is invalid. If a nose is invalid, the reader can still flag a body centre beyond the 10 km limit. Correct the nose and recheck the full outline. A zero height can still leave findings about friction, timing or drive direction.

The reader checks how far each cycle pose reaches even if a key is out of order. Correct the `at` values and recheck the turns, including the return to the first key.

A strip of zero width can still have a nose too large for its height. A sensor zone with no length can still extend past a side edge. After correcting the dimensions, run `logicly harness check` again to check clearances. If a forced stroke reports no movement, check that its displacement expression puts the far end at a different position.

Generate a workspace-specific JSON schema (merging stock kinds and your custom parts) for editor completion and commit it alongside your definitions:

```sh
logicly harness schema
```

Point layouts at it on line 1 (for example, `# yaml-language-server: $schema=../layout.schema.json`).

## What a run records

Each case, run, and start state hashes every custom definition it uses (`world.definitions`, formatting-insensitive) and refuses to restore saved worlds across definition edits. `logicly test diff` flags mismatched hashes (first 12 hex digits) alongside the world identity.
