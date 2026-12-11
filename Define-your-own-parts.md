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

A model wires a workspace's part or device by the words its kind gives it for what it does, as it wires a stock one ([Python model reference](Python-model-reference)):

- A part that carries along its path writes `count` and `entered` and reads `jam`; one that carries round a loop writes `loaded`; one that strokes reads `stuck`.
- A device that senses writes its eye's or near's word (`seen` above) and reads `dead`; one that strokes reads `stuck`; one with a catch writes `pushed`.
- What its bodies take and give, its run, valve and switches, is wired through the motor, the valve and the switch devices the layout names: `M_TT1.run`, `SV1.on`, `ZS1A.made`. A definition's own signal names (`run`, `turn`, `turned`, `home` above) are never wired.

```python
wiring = {"M_TT1.run": "TT1_Run", "SV1.on": "TT1_Turn", "ZS1A.made": "TT1_Turned", "TT1.stuck": "SIM_TT1Stuck", "PE1.seen": "SIM_PE1"}
```

A version 1 layout cannot place a workspace's definition, and says to write `version: 2`.

## The form

Lengths are mm, speeds mm/s, times ms and turns degrees.
Along, across and up are the part's own frame: along its path from its start, across to its left, and up from its conveying surface.
A device's are the same from its place on its part, with across toward its side.

| Field     | What it says                                                                                                                                                                                                                                                                  |
| --------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `says`    | The kind in a sentence, which `harness layout --json` and the schema show                                                                                                                                                                                                     |
| `params`  | What a layout sets where it places one, each with `says`, a `default`, a range (`min`, `max`, `above`, `below`, `not`, `more_than` with `because`)                                                                                                                            |
| `values`  | Numbers worked out from the parameters, each one step of arithmetic                                                                                                                                                                                                           |
| `path`    | A part's `line` (`length`, `rise`) or `arc` (`radius`, `angle`); a device has none and rides its part's                                                                                                                                                                       |
| `along`   | How far along a device's `at_mm` reaches, where it is not the path's length                                                                                                                                                                                                   |
| `signals` | Each signal by name, `in` where the world takes it (a run, a valve) and `out` where it gives it (a switch, a beam)                                                                                                                                                            |
| `bodies`  | Its bodies, each a `block`, a `strip` or a `wall`, with a `friction`, and where it carries or moves a `surface` and a `motion`                                                                                                                                                |
| `eyes`    | What sees items: a `ray` from one point to another, or a `zone`, each giving its `beam`                                                                                                                                                                                       |
| `nears`   | A switch on while a cycling body is within its `window` of a place round its loop                                                                                                                                                                                             |
| `catches` | Where an item that leaves by an exit lands                                                                                                                                                                                                                                    |
| `ports`   | Where items come in (`start`, `side_in`) and go out (`end`, `side_out`), each with the `least` and `most` feeds it takes; an end that does more than hand an item on says what in both forms a finding and `harness layout` use, `says: { does: releases, doing: releasing }` |
| `takes`   | The devices a layout may place on it                                                                                                                                                                                                                                          |
| `needs`   | How many of a device it must have, as a transfer has one lift                                                                                                                                                                                                                 |
| `places`  | The device definition a device kind is built as on it                                                                                                                                                                                                                         |

A body's shape is one of three, each in the part's frame:

| Shape   | Form                                                                                                                                                                                         |
| ------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `block` | `{ at: [along, across, up], size: [along, across, up], nose }`: a box centred `at`, square to the path there; `nose` rounds its edges                                                        |
| `strip` | `{ along: [from, to], across: [from, to], up: [from, to], nose }`: a slab that follows the path, an arc's too; `nose` rounds its ends, so an item crossing onto it rides over the seam       |
| `wall`  | `{ from: [along, across], to: [along, across], up: [from, to], thickness }`: a face straight from one point to the other, `thickness` thick on the side away from the centreline, as a taper |

The other forms:

| Form                  | Fields                                                                                                                                                                                                                                                                                                                                                        |
| --------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `surface`             | `drive` (`along` or `across`), `speed`, `run`, `start_ms`, `look`                                                                                                                                                                                                                                                                                             |
| `stroke`              | `by` (a move), `turn` (degrees, positive to the left), `out_ms`, `back_ms`, `valve`, `back_valve` (out on `valve` and back on this one, each while it alone is on), `switches: { out, back }`, `collider_off` (`out` or `back`: the end at which it touches nothing), `force` (the most it pushes with, in newtons: with one it stalls against what holds it) |
| `cycle`               | `length` (its loop), `speed`, `run`, `start_ms`, `pivot` (what a key's turn is about; the body's centre where none), `keys`, each `{ at, by, turn }`: a pose at a place round the loop, `turn` pitching it front down, the first at 0 and the last running on into it                                                                                         |
| `eyes`                | `{ beam, shape }`, the shape a `ray: { from, to }` between two points or a `zone: { at, size }` centred `at`                                                                                                                                                                                                                                                  |
| `nears`               | `{ body, at, window, signal }`: on while the part's cycling `body` is within `window` of `at` round its loop                                                                                                                                                                                                                                                  |
| `catches`             | `{ exit, along: [from, to], across: [from, to] }`: the plan below that stretch, where an item falling through it leaves by the exit the device's `into` names                                                                                                                                                                                                 |
| `start`, `side_in`    | `least`, `most`; a side port also `sides` (`left`, `right`; both where none) and `at`, its one place along the part                                                                                                                                                                                                                                           |
| `end`                 | `least`, `most`, `at` (where it is, where it is not the path's end), `exit` and `into_side` (whether it may feed an exit or another part's side, yes where unsaid), `fits` (what it hands on fits within: the part it feeds is at least that wide), `says`                                                                                                    |
| `side_out`            | As `side_in`, and `served_by: { device, side, near }`: the device that sends items out of it, standing on the port's side (`same`) or across from it (`opposite`) at its place where `near` is true                                                                                                                                                           |
| `needs`               | `{ device: count }`: how many of a device it must have                                                                                                                                                                                                                                                                                                        |
| `places`              | `{ kind: definition }`: the device definition a kind a layout places is built as on it                                                                                                                                                                                                                                                                        |
| A parameter's `range` | Its range in words, where the bounds say it less well: `a turn of more than 0 and less than 360 degrees, positive to the left`                                                                                                                                                                                                                                |

Arithmetic is a number, a name, or a name and `+`, `-`, `*` or `/` and a number, with spaces between: `length_mm / 2`.
A name is a parameter, a value, `path_mm` (a part's path length), `at_mm` (a device's place), or on a device its part's number, `part.width_mm`.
A default names only parameters with no default of their own, and a path only parameters; every part that takes a device has each `part.` number the device names.
Nothing in a definition runs, and it holds no behaviour: what a model's Python does stays there.
A parameter's `says` is what the schema shows of it, and what a finding quotes when a layout leaves it out: `speed_mms is missing: the speed its deck carries at, in mm/s`.
A parameter named `start_ms` or `speed_mms`, and only those two, may say `by: motor`: it takes the value the motor that runs it states, else its default, and that value is held to its range at the motor's line. A motor that runs only your kinds may state only what one of them takes `by: motor`; any other value it states is refused at its line, since nothing would use it.

A `surface` carries `along` its path or `across` it at its `speed` while its `run` is on, after its `start_ms`; its `look` (`belt`, `rollers` or `chains`) is how the Plant view draws it, a plain bed where it has none.
A `motion` is a `stroke`, between rest and `by` from there turned by `turn`, out while its `valve` is on, with an `out` and a `back` switch; or a `cycle` round a loop.
A positive `turn` is to the left, seen from above.
A body eases the short way round, so a stroke's `turn` is less than 180 either way, and so is each turn from one of a cycle's keys to the next.
A device's `by` and `turn` are mirrored to its side: one on the right moves and turns the other way from one on the left.
A moving body is a block. One that turns carries its surface round with it, so a turned deck carries out of its side; a moving body carrying another that moves is not built.

## What a workspace cannot define

- A stock kind's name, which is the stock's alone: name yours something else.
- A name other than lower-case letters, digits and `_`, starting with a letter, as the stock's are.
- A key a layout's part or device holds beside its kind: `at`, `heading`, `feeds`, `guides`, `end`, `motor`, `valve`, `switches`, `controller`, `on`, `at_mm` and `side`.
- A control device: `motor`, `valve`, `button`, `relay`, `pressure_switch`, `interface`, `horn`, `beacon` and `stack_light`. They have no body, and what they do is the plant library's, so they are one fixed set; a definition with no body, eye, near or catch is refused for the same reason.
- `since` and `retired`, which only version 1's stock kinds need: the first layout version that states a parameter, and why a layout may no longer state one.
- A fixture: the stock's `guide`, `taper`, `end_wall` and `gate` are what a layout's `guides`, `end` and exits build, so no part takes or places one, and a definition file holds only `parts:` and `devices:`.
- A body name with a space in it, since the world names a body `<part> <body>`.
- An eye, a near or a catch on a part: sensing and taking items off the line are a device's, so define a device with it and have the part take it.
- What a layout cannot name: a second motor's run, a second valve or a second stroke's switches, a device's second eye or near, or a signal nothing of it takes or gives. A layout names one motor, one valve and its switches for each part or device, and a sensor's one word.

## Check it

`logicly harness check` and `logicly test validate` read the files `definitions` names before the layouts, and report each finding at its file and line, most with the rule `definition`:

```text
tests/parts/turntable.yaml:25 parts.turntable.bodies.0.shape.block.size.2: error definition: turntable, where TT1 places it: its body base is 0 mm up, and a size is more than 0: make it more
```

| Check                                    | Refused                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| ---------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Arithmetic names what is there           | A name that is not there where it is worked out; a value worked out from itself; a division by 0; a sum too large for a number                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| What the world builds                    | A path and no `width_mm`; bodies and no path; a device with a path; a cycle with no keys or keys out of order; a near on a body that does not cycle; a signal given by two things; a value named as a parameter or as `path_mm` or `at_mm`                                                                                                                                                                                                                                                                                                                            |
| What it builds where placed              | A friction below 0; a nose half a body's smallest size; a strip off its arc, or turning more than a whole turn round it; a stroke that comes to no move, has a force of 0 or less, or a time in part of a microsecond or longer than the world counts; a loop gone round in a step; a ray from a point to itself; a body at rest, at its stroke's out end or at a key of its cycle, an eye's beam, or a zone's or a catch's centre or half its size, past the 10 km from the origin a plant is held within, each where the world sets it on its part's slope or curve |
| Sizes are more than 0                    | A block's size, a strip's or a wall's span, a nose, a stroke's time or a loop of 0 or less                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| One motion and one drive per moving body | A moving body that is not a block; a stroke that neither moves nor turns; a force on one that carries, turns or loses its collider; a stroke whose `back_valve` is its `valve`; a stroke's `turn` of 180 or more either way, or a turn of as much from one of a cycle's keys to the next                                                                                                                                                                                                                                                                              |
| Each signal reaches a model              | An eye, near or catch on a part; a second run, valve or stroke's switches; a stroke on its part's run; a device's second eye or near, or a near on a part without that cycling body; a signal nothing uses                                                                                                                                                                                                                                                                                                                                                            |
| Each signal declared with its direction  | A run, valve, switch, beam or near naming a signal `signals` lacks, or declares the other way; a signal named `loaded`, `count`, `entered`, `jam`, `stuck`, `dead` or `pushed`, the words a layout gives for what a part or device does                                                                                                                                                                                                                                                                                                                               |
| Parameters given and in range            | A number a layout states, a motor gives or a default gives outside its parameter's range; a motor's `start_ms` in part of a microsecond; a parameter with no default the layout leaves out; a part's path, width, `along` or port worked out from a parameter its motor gives, as its shape is worked out before its motor is known                                                                                                                                                                                                                                   |
| A part has what its devices name         | A part taking a device that names a `part.` number it lacks                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| Ports and their feed counts              | A port taking at most fewer feeds than at least; a side port on no side; a device it does not take                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| No overlap                               | Two bodies in one another at rest, or a moving body sweeping into another as it moves: one that turns sweeps the circle through its corners, and a wall is thick on its side away from the centreline                                                                                                                                                                                                                                                                                                                                                                 |
| A surface in its body's top face         | A wall carrying across its own face; a strip round an arc carrying across, which the world drives one way, not across each piece                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| No two parts carrying in one place       | A surface of a workspace's part that, placed at rest, carries where another part's surface carries, so an item there would ride both (a block, or a strip on a straight path); one that passes over or under the other where they cross, climbing or not, carries clear of it, and two parts joined end to start may cross at the seam by as much as the join may be off, 1 mm apart and 0.01 degrees turned                                                                                                                                                          |
| A surface an item reaches                | A surface another of its part's bodies covers whole, lower than the layout's least item, at both ends of each one's stroke (one that cycles is taken to uncover it)                                                                                                                                                                                                                                                                                                                                                                                                   |
| A turn toward its side feed              | A layout feeding out of a part's side its turned surface does not carry to, where no other surface and no device on it (a lift's chains, or a pusher that serves its side out, each on the side the world stands it) sends items to that side: the side its turn and its speed's sign send it, where the layout places it, at the feed's line                                                                                                                                                                                                                         |
| An eye's beam across the part            | A ray at two alongs, short of either edge or past one, or at or below the surface; a zone not over the part, or past its edges                                                                                                                                                                                                                                                                                                                                                                                                                                        |

A check that needs numbers runs where a layout places the definition, and says which part placed it; one placed twice with the same numbers is refused once, and a fault of where a part stands, such as carrying where another part carries, is said for each part it stands at.

A few findings are another rule's, or at another file:

| Finding                                                                                                    | Rule         | At                             |
| ---------------------------------------------------------------------------------------------------------- | ------------ | ------------------------------ |
| A definition file that does not read as YAML, or a field of the wrong type                                 | `shape`      | The definition file's line     |
| A file `definitions` names that is missing, not a file or unreadable, or one under a spec root             | `reference`  | `logicly.yaml`                 |
| A file named twice or holding neither `parts:` nor `devices:`, or past a bound                             | `definition` | `logicly.yaml`                 |
| A number a motor gives outside what the definition takes, or a motor's `start_ms` in part of a microsecond | `device`     | The layout's line of the motor |
| A feed out of a side the part's turned surface does not carry to                                           | `connection` | The layout's line of the feed  |
| A workspace's part whose place or path's end is past the 10 km from the origin a plant is held within      | `placement`  | The layout's line of the part  |

A file is at most 256 KiB and reads at most 262144 values, each alias counted as all it names; the harness names at most 64 files, and they give at most 256 definitions.
Anything past a bound is refused, naming the file or the bound.
A file `definitions` names that is missing, not a file, named twice, or holding neither `parts:` nor `devices:` is refused at the line of `logicly.yaml` that names it.

`harness layout` lists a workspace's part as it does a stock one, `TT1  turntable from (2000, 0, 800) to (2800, 0, 800), heading 0, placed from IN's end`, and `--json` carries the definitions the layout places beside its parts.
The [published layout schema](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/examples/schemas/layout.schema.json) holds the stock kinds alone, so a workspace with parts of its own writes its own, with them beside the stock kinds, and points its layouts at it:

```sh
logicly harness schema
```

It writes `layout.schema.json` beside `logicly.yaml` (`--out` writes it elsewhere), and refuses while a definition file has a finding, naming it at its line.
Run it again after you change a definition, and commit it with them.
A layout's first line names the schema from the layout's own folder: `# yaml-language-server: $schema=layout.schema.json` for a layout at the workspace root, `$schema=../layout.schema.json` for one in a folder.
A harness that names no definition file keeps the published schema, and the command says so.

## What a run records

Editing a definition changes every world built from it.
A case's record names each workspace definition its worlds were built from with its content hash in `world.definitions`, `{ "turntable": "74138519…" }`, and a run and the start states it records name each one its layouts place.
A saved world names the definitions it was built from, and restores only where they are the same.
The hash leaves out how the file is written (line endings, comments, the order of keys, a default written out, the order of `takes` and of a port's `sides`) and moves with any value.
`logicly test diff` says when two runs' worlds differ, and a run whose start state was recorded under another says so beside its start, each hash cut to its first twelve digits: `world 0.21.0 identity 7 with turntable 74138519355b`.
