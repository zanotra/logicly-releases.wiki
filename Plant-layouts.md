# Plant layouts

A layout describes a line: each part, where it sits and what it feeds, each device on a part, and the items a model puts on it.
A [plant model](Plant-models) names its layout and wires its signals to tags, and `logicly.plant` moves the items along it.
Download the [layout schema](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/examples/schemas/layout.schema.json) for editor completion.
A workspace that [defines its own parts](Define-your-own-parts#check-it) writes its own with `logicly harness schema`.

## Name it in the harness

```yaml
version: 1
harness:
  project: StackingChainSim
  models: [tests/models/stacking.py]
  layouts: [tests/layouts/stacking.layout.yaml]
```

Layout paths are from the workspace root, and a layout may not sit under a spec root.
`logicly harness check`, `logicly test validate` and every run read each layout and check it before anything is held.
To build one from a drawing or a station table, see [Build a plant from a layout](Build-a-plant-from-a-layout).

## Write one

Lengths are mm, speeds mm/s, times ms, and headings degrees counterclockwise from +x.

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

A part with `at` and `heading` sits there: `at` is the upstream end of its centreline on its conveying surface.
A part without them is placed through a feed that joins it to a placed part, so one part with an `at` places every part joined to it; CV102 above starts where CV101 ends.
A part with no `feeds` holds its items at its end.
A kind the table lacks, such as a turntable, is one the workspace defines in a file its harness names: see [Define your own parts](Define-your-own-parts).

| Part       | Dimensions                                                              | Use                                               |
| ---------- | ----------------------------------------------------------------------- | ------------------------------------------------- |
| `belt`     | `length_mm`, `width_mm`, `speed_mms`, optional `rise_mm`                | A belt; `rise_mm` makes an incline or a decline   |
| `roller`   | `length_mm`, `width_mm`, `speed_mms`                                    | A roller bed with one drive: an accumulation zone |
| `chain`    | `length_mm`, `width_mm`, `speed_mms`                                    | A chain                                           |
| `merge`    | `length_mm`, `width_mm`, `speed_mms`                                    | Rollers another part feeds from a side            |
| `divert`   | `length_mm`, `width_mm`, `speed_mms`                                    | Rollers whose pusher sends an item out of a side  |
| `transfer` | `length_mm`, `width_mm`, `speed_mms`                                    | Rollers whose lift carries an item out of a side  |
| `curve`    | `radius_mm`, `angle_deg`, `width_mm`, `speed_mms`                       | A turn round an arc, positive to the left         |
| `elevator` | `loop_mm`, `speed_mms`, `release_mm`, `reach_mm`, `rise_mm`, `width_mm` | A carrier that drops its item into what it feeds  |
| `panel`    | `length_mm`, `width_mm`                                                 | Holds the devices with no place along a path      |

A curve's `radius_mm` is its centreline's, and its length is its centreline's, which is what a device's `at_mm` and an item's place are measured along.
A turn in a line is a curve between two straight parts.
A curve's radius is more than half its width, so its inside edge runs round the arc's centre.
An elevator releases `reach_mm` ahead of where it is loaded and `rise_mm` above it, and the part it feeds starts there; `width_mm` is its carrier's, which releases between the guides of the part it feeds, so it is no wider than that part.
Its carrier is `reach_mm` long; `loop_mm` is how far the carrier travels round its loop, from loading back to loading, which `release_mm` and the `at_mm` of a prox on it are measured along.

`feeds` is a part's name, into its start; `{part, side, at_mm}`, into a merge's side; `{part, from, at_mm}`, out of a divert's or transfer's side; or `{exit: INTERFACE}`, off the line through an interface device on the part.

### How a part is placed

Each part has **ports**, where items come in and go out: its start and its end, and a point on a side, `at_mm` along it and half its width out, where a side feed comes in or goes out.
A feed joins this part's out port to the next part's in port, and places whichever of the two has no `at`:

- A part a placed part feeds starts at that part's port, on the heading items leave it on.
- A part that feeds a placed part ends at that part's start, or at the side point it comes in at, so a spur is placed back from the merge it feeds.

A feed's long form says how the join leads from one port to the next, each 0 without it:

| Field       | Meaning                                                                                    |
| ----------- | ------------------------------------------------------------------------------------------ |
| `gap_mm`    | How far further along the next part starts                                                 |
| `offset_mm` | How far to the left it sits, negative to the right: two widths aligned on an edge          |
| `step_mm`   | How far lower it starts: a drop. A part that climbs states its own `rise_mm`, never a step |

```yaml
CV301:
  {
    belt: { length_mm: 2000, width_mm: 600, speed_mms: 500 },
    feeds: { part: CV302, offset_mm: -100, step_mm: 20 },
  }
```

The reader places parts in one order: the parts with an `at` first, in the file's order, then each part as it is placed; through each, every part it joins that has no place yet, its own `feeds` in order and then the feeds into it in the order their parts are written.
The first join to reach a part places it.
Every other join, into a part with an `at` or closing a loop, is a **meet**, held in place and in direction:

- Its two ports are within 1 mm.
- End to start, the next part takes items in the heading they were handed on in, within 0.01 degrees: two headings written to two decimals.
- Into a side, items cross it inward, and out of a side outward, at any angle short of along it.

A join places a side's part square to the side, so a spur that meets a merge at another angle, 30 or 45 degrees, states its own `at` and `heading`.
Places are worked out in software arithmetic, so a layout places every part at the same numbers on every platform.

A layout of `version: 1` states every part's `at` and `heading`, has no curve and no long-form `gap_mm`, `offset_mm` or `step_mm`, and meets within 10 mm.
A chain has no `gap_mm` in either version: the world keeps a chain's items apart by contact alone, queued touching as on a real chain, and validate refuses one at its line.
An elevator has no `drop_ms` in either version: the world drops an item under gravity and it lands when it lands, and validate refuses one at its line.

Each device sits `on` a part, `at_mm` along it, except on a panel.

| Device            | Options                                                | Signals it writes  | Signals it reads                  |
| ----------------- | ------------------------------------------------------ | ------------------ | --------------------------------- |
| `photo_eye`       | `height_mm`                                            | `blocked`          | `dead`                            |
| `prox`            | `window_mm`                                            | `made`             | `dead`                            |
| `motor`           | `start_ms`, `speed_mms` for a lift's chains            | `running`, `ready` | `run`, `no_feedback`, `not_ready` |
| `valve`           |                                                        |                    | `on`                              |
| `stop`            | `travel_mm`, `out_ms`, `back_ms`, `valve`, `switches`  |                    | `stuck`                           |
| `pusher`          | as a stop, and `into: exit` to take items off the line | `pushed`           | `stuck`                           |
| `lift`            | as a stop, and `motor`                                 |                    | `stuck`                           |
| `station`         | `window_mm`                                            | `occupied`         | `dead`                            |
| `button`          | `normally_closed`                                      | `pressed`          | `press`                           |
| `relay`           | `stops`, the motors it cuts                            | `healthy`          | `trip`                            |
| `pressure_switch` | `supplies`, the actuators on its air                   | `ok`               | `off`                             |
| `interface`       |                                                        | `ready`            | `allow`                           |
| `horn`, `beacon`  |                                                        |                    | `on`                              |
| `stack_light`     | `colors`                                               |                    | each colour                       |

A photo-eye's beam is `height_mm` above its part, across it from edge to edge, and sees only an item taller than that on its own part, never one on the part beside it or pushed wholly off its side; a prox sees any item within its `window_mm`.
An item passing on its part is seen for its length and the window either side at the part's speed, so 300 mm at 400 mm/s past a 50 mm window is seen for 1 s; a model ticks at most every 100 ms, and can miss a shorter pass.
A part writes `count` and `entered` and reads `jam`; an elevator writes `loaded`.
A kind a workspace defines has the signals of what it does: a part that carries along its path writes `count` and `entered` and reads `jam`, one that carries round a loop writes `loaded`, and one that strokes reads `stuck`; a device that senses writes its eye's or near's word and reads `dead`, one that strokes reads `stuck`, and one that takes items off the line writes `pushed`.
`entered` and `pushed` count an item onto a part once a visit: an item rocked or dragged back over the seam it just crossed, and on again, counts on neither side until it has been on a third part. So two parts that feed each other count an item's first lap only; a loop of three or more counts every lap.
A pusher's `pushed` counts items, not strokes: each item that comes onto the part its divert feeds from its side, counted as it comes onto it, before the stroke makes its out switch and whether or not it ever does; with `into: exit`, each item it takes off the line.
A signal a part reads but the wiring leaves out reads off, except an interface's `allow`, which reads on.

In a harness of several controllers a part may name the one that runs it, which the [Plant view](Plant-view) says on its card:

```yaml
parts:
  CV101:
    belt: { length_mm: 3000, width_mm: 600, speed_mms: 500 }
    at: [0, 0, 800]
    heading: 0
    controller: infeed
```

Which controller a signal is read from or written to is the wiring's alone.

A part runs while the motor on it runs.
In version 2, a part with no motor of its own names the motor on another part that drives it, such as a short stretch at a spur's end that runs with the merge it feeds:

```yaml
parts:
  CV105B:
    belt: { length_mm: 600, width_mm: 600, speed_mms: 1000 }
    motor: M106
```

It runs and stands with that motor, at its own `speed_mms`, after the motor's `start_ms`.

- A belt, roller, chain, merge, divert, transfer or curve names one; an elevator or a panel does not.
- The motor is any motor on another part, a lift's chain drive among them.
- A part has one drive: one motor on it, or one it names, and not both.

### Guides, ends and friction

A version 2 layout also says what its parts and items are made of.
Each field left out takes its default, and a layout that writes every default out is the same plant as one that leaves them all out.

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

| Field     | Default                               | Meaning                                                                        |
| --------- | ------------------------------------- | ------------------------------------------------------------------------------ |
| `wall_mm` | 120                                   | Where the part feeds nothing: how high the wall across its end stands          |
| `drop_mm` | 500 mm below the layout's lowest part | Where it feeds an exit: how far below its end an item falling from it has left |

A version 1 layout refuses each of these fields by name, as `version`.
Each is refused, as `world`, where the numbers alone make it certain the plant cannot do what the layout says:

| The layout states                              | Refused when                                                                                                                                                                                            |
| ---------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| A prox on an elevator                          | The carrier passes its `window_mm` either side in less than the 100 ms a model ticks at its fastest                                                                                                     |
| A part that carries items                      | Climbing over a slope longer than any item kind, no item kind holds on it; level, it and every item kind have a friction of 0                                                                           |
| A pusher's `paddle_mm` or a lift's `chains_mm` | It reaches past an end of its part, further than the join's gap, into the part joined there by a join with no offset or step                                                                            |
| A lift's `chains_mm`                           | It, or the stock length it takes where it is left out, is no longer than the chains' two rounded ends, 9 mm each                                                                                        |
| `guides`                                       | On an elevator or a panel; with an opening on a side with no guide or ending past the part's end; with `sides: none` and a `height_mm` or `friction`                                                    |
| `funnel`                                       | On a curve or with `sides: none`; ending past the part's end; not narrower than the part; narrower than every item kind's smaller side where both sides' guides reach it unbroken from the part's start |
| `end`                                          | Empty; a `wall_mm` where the end feeds something; a `drop_mm` where it feeds no exit, or reaching below the world's floor, 500 mm under the lowest part                                                 |

Each finding says what to change, as `make window_mm at least 50` or `take wall_mm out`; a number it gives, written back, is one the same check accepts.
Where even the shortest paddle or chains a device may have reach into the next part, it says where along its part the device fits with its own length, or how short to make it and where to place it, or to leave a gap at the join.
An opening or a funnel whose `to_mm` is not past its `from_mm` is refused as `shape`.

## Repeat a block

A run of like stations or zones is written once, as a repeat, in a layout of `version: 2`.
`n` lists the copies: `n: [8, 7, 6, 5, 4, 3, 2, 1]` writes the block eight times, with `$n` standing for 8 in the first copy and 1 in the last, and `n: 4` is the list 1 to 4.
Write the list in the order the drawing numbers the copies, against the flow or with it.

Devices along a part: `on` names the part, and copy k, counting from 0 in the order of `n`, sits at `from_mm + k * pitch_mm`, each `at_mm` in the block measured from there and 0 without it.
A negative `pitch_mm` runs the copies back along the part.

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

Parts in line: the block's parts run in line, each feeding the next as written, and the copies chain in the order of `n`, each copy's last part feeding the next copy's first.
The repeat's `feeds` is what the last copy feeds, and the part before the repeat feeds the first copy by its name written out.
A part in the block has no `at`, `heading` or `feeds`, and the form has no `on`, `from_mm` or `pitch_mm`: each copy is placed through its join to the one before.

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

`$n` is part of a name, not an expression:

- Every name of a part or device in the block holds it, so each copy writes its own.
- It goes in the block's fields that name a part or device too: `on`, `valve`, `motor`, `switches`, `stops` and `supplies`.
- A repeat's own `on` and `feeds`, and a part's `controller`, name one thing for every copy, and refuse it.
- It can sit anywhere after the name's first letter: `PE$nA` writes PE3A, and `ST$n0` writes ST30.
- It is always those two characters: `ST$nn` writes ST3n.
- Elsewhere, in a `side`, a colour or a measure, or outside a repeat, it is refused, and so is any other `$`.
- An entry is a whole number from 1 to 999999, written as its digits: no padding is implied, so zones numbered 01 to 09 are written out.
- A list holds at least one entry and each entry once, up to 1000; a count is from 1 to 1000.

Lamps and pairs are written out, since each reads its own tag.

The reader writes every repeat out before it checks anything, so every check reads the layout as if it were written out.
Each repeat's copies follow the entries written in the same list: parts after the written parts, devices after the written devices, repeats in file order, and copies in the order of `n`.
That order is part of what a world is built from, so a plant written with a repeat and the same plant written out in another order are two worlds that behave alike but do not hash alike.
Placement goes by joins, and the order decides only which of two joins that reach one part places it: the first found places it, and the other is a meet, held within 1 mm.
So two orders place each part the same within what its meets allow, and a meet near its limit can pass in one order and miss in the other.
A fault in writing a repeat out (a name two copies share, a name no copy gives, copies off their part) is found before any other check, all of them together and each once at the block; each says that the layout's other checks run once its repeats can be written out.
`harness layout` lists each copy as it is written out, with the join that placed it:

```text
tests/layouts/zones.layout.yaml: 6 parts, 4 devices, 0 items, 0 lamps, 0 pairs
  CV300  belt from (0, 0, 800) to (2000, 0, 800), heading 0
  CV310  belt from (8000, 0, 800) to (10000, 0, 800), heading 0, placed from ZONE4's end
  ZONE1  roller from (2000, 0, 800) to (3500, 0, 800), heading 0, placed from CV300's end
  ZONE2  roller from (3500, 0, 800) to (5000, 0, 800), heading 0, placed from ZONE1's end
  ...
```

## Lamps and pairs

Lamps and pairs draw what the PLC holds on the plant, in the [Plant view](Plant-view).
A lamp shows a tag's values as a few states: a status word, a phase or an alarm.
A pair shows the plant's truth beside what the PLC believes of it, and is marked where the two part.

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

| Field    | Lamp or pair | Meaning                                                                                   |
| -------- | ------------ | ----------------------------------------------------------------------------------------- |
| `on`     | Both         | The part or device it draws on                                                            |
| `at_mm`  | Both         | Where along its part it draws; its middle without it. Not on a device or a panel          |
| `tag`    | Lamp         | The tag whose value it shows: a bit, an integer or a REAL                                 |
| `states` | Lamp         | Each value `is`, an integer or `true`/`false`, with its word `says` and its `tone`        |
| `else`   | Lamp         | The look of any other value: a word, or `{says, tone}`. Without it, the value as a number |
| `truth`  | Pair         | The tag the model writes the plant's truth to                                             |
| `belief` | Pair         | The tag that holds what the PLC believes of the same thing                                |
| `says`   | Pair         | What the two are, in a word or a few: `Item here`, `Items`                                |

A `tone` is `off`, `ok`, `busy`, `warn` or `fault`, and `off` where it is left out.
Each value has one state, and a pair's `truth` and `belief` are two tags.
In a harness of several controllers each tag starts with its controller, `sort/Lane.Status`.
Every tick of a run or a session reads every tag the lamps and pairs name, so the lamps and pairs of all the harness's layouts together may read at most 256 distinct tags.
Each tag is checked against the project: it names one bit, integer or REAL, such as `Stn01.Status`, `Fill[2]` or `Count.3`.
A tag whose type the project does not state, such as an alias of a module's data, is left to the run, as a spec's is.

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
The line writes each word as its tag's type holds those bits, so a SINT with only bit 7 on is -128.
In a harness of several controllers each address starts with its controller, `infeed/SIM_JamZone1`.
See [Python model reference](Python-model-reference#lines) for the line's API and its frame.

## Check it

```sh
logicly harness check
logicly harness layout --json
```

`harness check` reports each problem at its line, and says what to change; `test validate` reports the same beside the specs, and refuses them while any is there:

| Rule         | Finding                                                                                                                                                                                                                                                                                                                                                                                   |
| ------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `shape`      | A field missing, unknown, of the wrong type or out of its range, such as an `n` of 0, or a block name holds no `$n`                                                                                                                                                                                                                                                                       |
| `name`       | Two parts, devices, items, lamps or pairs share a name, case aside, or a repeat writes a name another copy or the file writes                                                                                                                                                                                                                                                             |
| `reference`  | A feed, `on`, a device or a part's `motor` names something the layout lacks, such as a name no copy of a repeat writes, a part's `controller` is no controller of the harness, or a definition file the harness names is missing or under a spec root                                                                                                                                     |
| `connection` | A join misses its meet in place or direction, naming the chain of joins that placed each side, or a kind and its feeds disagree, a carrier is wider than what it feeds, or a part feeds out of a side its turned surface does not carry to                                                                                                                                                |
| `placement`  | A part's place or its path's end is past the 10 km from the origin a plant is held within, a part has no chain of joins to a part with an `at`, a device or a repeat's copy sits where its part has no room for it, a lamp's or pair's `at_mm` is past its part or on a device or a panel, or a version 1 layout places a kind only version 2 has (a curve, or one the workspace defines) |
| `device`     | An actuator's valve, switches or motor are not its own, it names a back valve or a switch its stroke lacks, a part lacks the actuator its kind needs, a part's drive is not one motor, or a motor gives a number outside what a workspace's definition takes                                                                                                                              |
| `wiring`     | A wire names what the layout lacks or a tag its controller's project lacks, a word the line reads or writes is not one it can, a spec writes a word a model's wiring writes, or two models build their lines from one layout                                                                                                                                                              |
| `overlay`    | A lamp's or pair's tag is not one value of the project, two states have one value, a pair's truth and belief are one tag, or the lamps and pairs read past 256 tags                                                                                                                                                                                                                       |
| `version`    | A version 1 layout states a repeat, a part's `motor`, or a field of [guides, ends and friction](#guides-ends-and-friction)                                                                                                                                                                                                                                                                |
| `world`      | A number the plant cannot act on, as [guides, ends and friction](#guides-ends-and-friction) says                                                                                                                                                                                                                                                                                          |
| `definition` | A workspace's definition that cannot be built, at its line, as [Define your own parts](Define-your-own-parts#check-it) says                                                                                                                                                                                                                                                               |

An `overlay` finding about a tag says what is wrong and what to write:

| The tag names                    | It says                                                             |
| -------------------------------- | ------------------------------------------------------------------- |
| A tag the project lacks          | Name a controller tag of the project                                |
| A member its type lacks          | `Motor is MotorCmd, which has no member Speed`                      |
| A member of a bit or a number    | `Count is DINT, which has no members: name Count itself`            |
| A whole array                    | `Fill is a whole array of DINT: name one element of it, as Fill[0]` |
| A bit of a bit or of a REAL      | `LineRunning is a BOOL, which has no bits of its own`               |
| A subscript on a tag of no array | `Count is DINT, no array: leave out [1]`                            |
| A bit past its word              | `Count is DINT, whose bits are 0 to 31`                             |
| An element past its array        | `Fill holds 3 elements there, so 3 is past its end`                 |
| A STRING or a structure          | Name one of its members                                             |

A `wiring` finding about a word the line reads or writes names the tag and its type:

| The word is                           | It says                                                                          |
| ------------------------------------- | -------------------------------------------------------------------------------- |
| An integer, and the bit is past it    | `Small is a SINT, whose bits are 0 to 7: wire one of those`                      |
| A BOOL, and a bit of it is wired      | `Done is a BOOL, which has no bits of its own: wire Done itself`                 |
| A REAL or a structure, a bit of it    | `Speed is a REAL, which has no bits: wire a bit of an integer`                   |
| A REAL or a structure, a bit's signal | `Speed is a REAL, and the line reads a bit: wire a BOOL, or a bit of an integer` |
| Not an integer, a count               | `Done is a BOOL, and the line writes a count: wire an integer`                   |

A read wire's finding says the line reads, a written one's that it writes.
A program's tag, written `Program:MainProgram.Tag`, has the type its program declares and is held to it the same way.
A written word whose type the project does not state, such as a module's `Local:1:I.Data` or an alias of it, is left unchecked at validate, and a run or a session refuses it, since the line could not write it: wire the `SIM_` tag the simulation maps it to.
A read one is left unchecked.

A layout's findings are at its file and line, `tests/layouts/line.layout.yaml:23 parts.CV105.feeds`; a wiring's at the model's file and entry, `tests/models/line.py wiring["M101.run"]`.
A name the file lacks is offered the nearest it has, `did you mean CV106?`.
A finding in a repeat's copy is at the line in the repeat that wrote it, and names the copy; one that every copy or several copies share is one finding, and a part of the next copy or the one before is said from the copy, `the next copy's ZONE$n`:

```text
tests/layouts/line.layout.yaml:130 repeats[0].devices.PE10$n.at_mm: error placement: in every copy, PE10$n is at 1600 mm on CV10$n, which is 1500 mm long: at_mm is from 0 to 1500, from its upstream end, or the device is on another part
tests/layouts/zones.layout.yaml:17 repeats[1]: error placement: in the copy for n = 3, devices fall off CHAIN, which is 4000 mm long: PX3 at 4500 mm. Copy k, from 0 in the order of n, is at from_mm 500 + k * pitch_mm 2000, and each device at its at_mm from there, so change from_mm, pitch_mm or n. The layout's other checks run once its repeats can be written out
```

A session is refused on the same findings, in the same words, before it starts, and so is one whose models build their lines from one layout.

`logicly harness layout` lists each layout's items, each part from end to end with the join that placed it where the reader derived its place and the motor that drives it where that motor is on another part, each device's place in plan, and its lamps and pairs, and exits 1 on a layout with findings; `--json` gives the checked layout as a model's line is built from it, each derived part's `placed_by` naming its join.

```text
  CV105     belt from (8400, 4300, 2000) to (8400, 900, 800), heading 270, placed back from CV105B's start
  CV105B    belt from (8400, 900, 800) to (8400, 300, 800), heading 270, placed back from CV106's left side at 900 mm, driven by M106
```

An elevator is listed at where it is loaded and where it releases, a version 1 elevator too, whose release is where the part it feeds starts; and a curve with the heading it starts on and the one it ends on:

```text
  ELEV   elevator at (-600, 0, 0), releasing at (0, 0, 1000), heading 0
  TURN   curve from (2000, 0, 1000) to (3000, 1000, 1000), heading 0 to 90, placed from CHAIN's end
```

A meet that misses names both chains, so any part on either can be the one to correct. Here, in a line of CV101, CV102 and CV103 written out, CV103 states an `at` 50 mm past where CV102 hands on:

```text
tests/layouts/conveyors.layout.yaml:10 parts.CV102.feeds: error connection: CV102 does not meet CV103's start: it hands on at (4500, 0, 800) and CV103's start is at (4550, 0, 800), 50 mm apart, where a join meets within 1 mm. CV102 is placed from CV101's at through CV101 (3000 mm) and CV102 (1500 mm); CV103 by its own at. So leave out CV103's at and heading, which a join gives, or correct a length, a curve or a feed's gap_mm, offset_mm or step_mm in either chain
```

A part stated where a join meets it, but on another heading, is refused the same way, naming both headings. Here CV103 states its `at` where CV102 hands on, and `heading: 90`:

```text
tests/layouts/conveyors.layout.yaml:10 parts.CV102.feeds: error connection: CV102 does not meet CV103's start: it hands on heading 0 and CV103's start takes items in heading 90, 90 degrees apart, where a join meets within 0.01 degrees. CV102 is placed from CV101's at through CV101 (3000 mm) and CV102 (1500 mm); CV103 by its own at. So correct CV103's heading to 0, or leave out CV103's at and heading, which a join gives
```
