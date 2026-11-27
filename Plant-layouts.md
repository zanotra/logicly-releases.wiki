# Plant layouts

A layout describes a line: each part, where it sits and what it feeds, each device on a part, and the items a model puts on it.
A [plant model](Plant-models) names its layout and wires its signals to tags, and `logicly.plant` moves the items along it.
Download the [layout schema](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/examples/schemas/layout.schema.json) for editor completion.

## Name it in the harness

```yaml
version: 1
harness:
  project: StackingChainSim
  models: [stacking/plant.py]
  layouts: [stacking/stacking.layout.yaml]
```

Layout paths are from the workspace root, and a layout may not sit under a spec root.
`logicly test validate` and every run read each layout and check it before anything is held.

## Write one

Lengths are mm, speeds mm/s, times ms, and headings degrees counterclockwise from +x.

```yaml
version: 1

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
    at: [3000, 0, 800]
    heading: 0

devices:
  M101: { motor: { start_ms: 200 }, on: CV101, at_mm: 0 }
  PE101: { photo_eye: { height_mm: 50 }, on: CV101, at_mm: 2900, side: left }
```

A part sits at `at`, the upstream end of its centreline on its conveying surface, at `heading`.
A part with no `feeds` holds its items at its end.

| Part       | Dimensions                                               | Use                                               |
| ---------- | -------------------------------------------------------- | ------------------------------------------------- |
| `belt`     | `length_mm`, `width_mm`, `speed_mms`, optional `rise_mm` | A belt; `rise_mm` makes an incline or a decline   |
| `roller`   | `length_mm`, `width_mm`, `speed_mms`                     | A roller bed with one drive: an accumulation zone |
| `chain`    | `length_mm`, `width_mm`, `speed_mms`, `gap_mm`           | A chain that keeps a gap between items            |
| `merge`    | `length_mm`, `width_mm`, `speed_mms`                     | Rollers another part feeds from a side            |
| `divert`   | `length_mm`, `width_mm`, `speed_mms`                     | Rollers whose pusher sends an item out of a side  |
| `transfer` | `length_mm`, `width_mm`, `speed_mms`                     | Rollers whose lift carries an item out of a side  |
| `elevator` | `loop_mm`, `speed_mms`, `release_mm`, `drop_ms`          | A carrier that drops its item into what it feeds  |
| `panel`    | `length_mm`, `width_mm`                                  | Holds the devices with no place along a path      |

`feeds` is a part's name, into its start; `{part, side, at_mm}`, into a merge's side; `{part, from, at_mm}`, out of a divert's or transfer's side; or `{exit: INTERFACE}`, off the line through an interface device on the part.

Each device sits `on` a part, `at_mm` along it, except on a panel.

| Device            | Options                                                | Signals it writes  | Signals it reads                  |
| ----------------- | ------------------------------------------------------ | ------------------ | --------------------------------- |
| `photo_eye`       | `height_mm`                                            | `blocked`          |                                   |
| `prox`            | `window_mm`                                            | `made`             | `dead`                            |
| `motor`           | `start_ms`, `speed_mms` for a lift's chains            | `running`, `ready` | `run`, `no_feedback`, `not_ready` |
| `valve`           |                                                        |                    | `on`                              |
| `stop`            | `travel_mm`, `out_ms`, `back_ms`, `valve`, `switches`  |                    | `stuck`                           |
| `pusher`          | as a stop, and `into: exit` to take items off the line | `pushed`           | `stuck`                           |
| `lift`            | as a stop, and `motor`                                 |                    | `stuck`                           |
| `station`         | `window_mm`                                            | `occupied`         |                                   |
| `button`          | `normally_closed`                                      | `pressed`          | `press`                           |
| `relay`           | `stops`, the motors it cuts                            | `healthy`          | `trip`                            |
| `pressure_switch` | `supplies`, the actuators on its air                   | `ok`               | `off`                             |
| `interface`       |                                                        | `ready`            | `allow`                           |
| `horn`, `beacon`  |                                                        |                    | `on`                              |
| `stack_light`     | `colors`                                               |                    | each colour                       |

A photo-eye's beam is `height_mm` above its part and sees only an item taller than that; a prox sees any item within its `window_mm`.
A part writes `count` and `entered` and reads `jam`; an elevator writes `loaded`.
A signal a part reads but the wiring leaves out reads off, except an interface's `allow`, which reads on.

## Wire a model

A model's `wiring` maps `NAME.signal` to a tag address, a bit of a word such as `Card.Data.3`, or a whole tag:

```python
wiring = {
    "M101.run": "Local:3:O.Data.0",
    "PE101.blocked": "SIM_Local_1_I.Data.0",
    "CV101.jam": "SIM_JamZone1",
    "CV101.count": "SIM_TrueOnInfeed",
}
```

A count is wired to a whole tag.
A word a wire writes a bit of is the model's whole: it writes every bit it does not wire as 0, and a spec, or the harness's start state reset, that writes the word or a bit of it is refused.
In a harness of several controllers each address starts with its controller, `infeed/SIM_JamZone1`.
See [Python model reference](Python-model-reference#lines) for the line's API and its frame.

## Check it

```sh
logicly test validate tests/specs
logicly harness layout --json
```

`test validate` reports each problem at its line, and refuses the specs while any is there:

| Rule         | Finding                                                                                             |
| ------------ | --------------------------------------------------------------------------------------------------- |
| `shape`      | A field missing, unknown or of the wrong type                                                       |
| `name`       | Two parts, devices or items share a name, case aside                                                |
| `reference`  | A feed, `on` or a device names something the layout lacks                                           |
| `connection` | A part does not meet what it feeds, or a kind and its feeds disagree                                |
| `placement`  | A device sits where its part has no room for it, such as past its length                            |
| `device`     | An actuator's valve, switches or motor are not its own, or a part lacks the actuator its kind needs |
| `wiring`     | A wire names what the layout lacks, or a spec writes a word a model's wiring writes                 |

`logicly harness layout` lists each layout's parts, devices and items; `--json` gives the checked layout as a model's line is built from it.
