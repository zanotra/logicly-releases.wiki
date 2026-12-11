# Build a plant from a layout

A line is handed over as a drawing, a station table or both. Building its plant turns them into a [layout](Plant-layouts) the plant library moves items on, and a [model](Plant-models) that wires the layout's signals to the controllers' I/O.
An AI agent with the logicly skill follows the same steps; see [Work with an AI agent](AI-agent).

The worked example is the repository's line fixture, `fixtures/line/`: an infeed controller and a sort controller, a station table `stations.csv` and a dimensioned drawing.

## Before you start

- Each controller's project is registered, and its [simulation project](Simulation-projects) built.
- The harness in `logicly.yaml` names the controllers, or the one project.
- Scripting is prepared: `logicly scripting status` says ready.

## 1. Read the source

Take the table row by row and the drawing label by label. Each becomes part of the layout, or a question for whoever handed it over.

A part's row gives its kind, the controller that runs it, its upstream end on its centreline at its conveying surface, its heading, its plan length and width, its rise, its speed and what it feeds:

```text
id,kind,...,controller,x_mm,y_mm,z_mm,heading_deg,length_mm,width_mm,rise_mm,speed_mms,feeds
CV105B,belt,...,InfeedCtl,8400,900,800,270,600,600,0,1000,CV106@900 left
```

```yaml
CV105B:
  belt: { length_mm: 600, width_mm: 600, speed_mms: 1000 }
  motor: M106
  controller: infeed
  feeds: { part: CV106, side: left, at_mm: 900 }
```

- Only the line's first part, CV101, and the two panels take the table's `at` and `heading`. Every other part is placed through its feeds: CV105B is placed back from where it enters the merge CV106, which is placed from CV104, and CV105 back from CV105B. The other coordinates are what step 6 holds the result to.
- A decline, such as the spur CV105 (`decline belt`, `-1200`), is a `belt` with a negative `rise_mm`; its length is in plan.
- `controller` is the controller that runs the part, as the harness names it: the table's `InfeedCtl` is `infeed` in `logicly.yaml`.
- A part with no motor of its own, which the table says runs on another part's drive, names that motor: CV105B's description says it is on M106's drive, so `motor: M106`.
- `CV106@900 left` is a side feed: 900 mm along the merge CV106, on its left.
- `CV202; CV203 from right@900` is a divert: straight on to CV202, and out of its right side into CV203, `[CV202, { part: CV203, from: right, at_mm: 900 }]`.
- `next machine` is an exit through the interface device on the part, `{ exit: DS202 }`; `pick station` is no feed, so items stop at the belt's end.

A device may take several rows, one per I/O point. The motor M101 is three: `run`, `running` and `drive ready`, one device:

```yaml
M101: { motor: {}, on: CV101, at_mm: 2800, side: right }
```

An actuator's row gives its travel, its time each way and its devices:

```yaml
PU201:
  pusher:
    travel_mm: 600
    out_ms: 900
    back_ms: 700
    valve: SV201
    switches: { out: ZS201A, back: ZS201B }
  on: CV201
  at_mm: 900
  side: left
```

Rows that differ only in a number and a place are one [repeat](Plant-layouts#repeat-a-block). The zones CV102, CV103 and CV104 are each a 1500 mm roller with an eye and a motor at the same places, in line from CV101 to the merge:

```yaml
repeats:
  - n: [2, 3, 4]
    feeds: CV106
    parts:
      CV10$n:
        roller: { length_mm: 1500, width_mm: 600, speed_mms: 500 }
        controller: infeed
    devices:
      PE10$n: { photo_eye: { height_mm: 50 }, on: CV10$n, at_mm: 1400, side: left }
      M10$n: { motor: {}, on: CV10$n, at_mm: 750, side: right }
```

CV101 still feeds `CV102`, the first copy's name written out.
A row that differs in anything else, a length, a side or an option, is written out on its own.

The drawing's section B-B gives the tall-carton eye's beam, `PE201A: { photo_eye: { height_mm: 300 }, ... }`.

A source may also say what a part or an item is made of: a conveyor's guides, its end, a pusher's paddle or force, an item's mass.
The line's sources state none of these, so its layout leaves each to its default.
Where a source does state one, it goes in its own field from [Guides, ends and friction](Plant-layouts#guides-ends-and-friction).
For example, a table's "right only, 200 mm" guides on a divert become `guides: { sides: right, height_mm: 200 }`; a 400 mm paddle becomes the pusher's `paddle_mm: 400`; a pusher that pushes with 800 N becomes its `force_n: 800`; and a 4 kg item becomes `mass_kg: 4` on its kind.

## 2. Ask for what it leaves out

A value the source does not give is asked for, never measured off the picture or made up.
The line's drawing alone gives every position and dimension, but says that speeds, I/O points and each actuator's travel and times are in the table: from the drawing alone, those are the questions.

A panel is joined to nothing, so its place is always the source's or the person's: ask for it, or say where you put it.
What the source fixes another way may be assumed, and said: the first part's height where the drawing shows one level, or an option the schema defaults, such as a motor's `start_ms`.
Guides, ends, frictions, masses, a stop's plate, a pusher's paddle and force and a lift's chains all have defaults: one the source does not state is left out, not asked for, and the summary says it took the default.

## 3. Write the layout and name it

Write `tests/layouts/line.layout.yaml`, `version: 2`, and name it in the harness:

```yaml
version: 1
harness:
  controllers:
    infeed: { project: InfeedCtlSim, links: { SortPeer: sort } }
    sort: { project: SortCtlSim, links: { InfeedPeer: infeed } }
  layouts: [tests/layouts/line.layout.yaml]
  models: [tests/models/line.py]
```

## 4. Scaffold the model and wire it

```sh
logicly model init --out tests/models/line.py
```

The model gets an `IO` table for each controller, each entry commented with its module point, and a commented list of every signal of the layout.
Wire each signal through `IO` by the I/O point the table gives it:

```text
M101,motor,Infeed belt drive,...,run,InfeedIO:4:O.0
```

```python
"M101.run": IO["infeed/Infeed.Run"],  # InfeedIO:4:O.0
```

A signal the device writes (`blocked`, `running`, `ready`) goes to an input; one it reads (`run`, a valve's `on`) to an output.
Leave out a signal with no I/O point.

Wire every input of a card the model writes, the panel's buttons and relays too: the line writes a card's word whole, every bit it does not wire as 0.
The line's Stop button PB100B is normally closed and shares a card with the motors' feedback, so left out it reads pressed and the line never starts:

```python
"PB100B.pressed": IO["infeed/Panel.StopPB"],  # InfeedIO:2:I.7
"ES100.healthy": IO["infeed/Panel.EStopOK"],  # InfeedIO:3:I.7
```

A control, such as `"ES100.trip": "infeed/SIM_EStopTrip"`, is worked by an action the model declares, which a spec runs with `do:` (`do: trip_estop`).
A control's tag and a truth tag a spec judges are tags the model declares in `ownedTags`; build each simulation again with `logicly project sim <project> --model tests/models/line.py` so the controller has them.
The fixture's finished model is `fixtures/line/plant.py`.

## 5. Check, fix, again

```sh
logicly harness check
```

It checks the layout, then the model: that it loads, that its wiring names what the layout has, that every tag it wires is in its controller's project, and its `io` against the mapping routine.
Each finding names its place and says what to change:

```text
tests/layouts/line.layout.yaml:19 parts.CV101.feeds: error reference: CV101 feeds CV1O2, and the layout has no part CV1O2; did you mean CV102?
tests/models/line.py wiring["M101.run"]: error io: M101.run reads infeed/SIM_InfeedIO_2_I.0, an input MainProgram/IOMap:8 copies into infeed/Infeed.RunFb: M101.run is what drives the plant, so wire it to an output of io or a control tag, and this input to a signal the plant writes
```

Fix each and run it again, until:

```text
System:   infeed (InfeedCtlSim), sort (SortCtlSim)
Layouts:  tests/layouts/line.layout.yaml
Models:   tests/models/line.py
Start:    none
Findings: none
```

A layout with findings stops its models from loading, so the models' findings follow once it has none.
See [harness](CLI-harness#harness-check) for its options.

## 6. Hold it to the source and look at it

A clean check means the layout holds together, not that it is the line: go through the table once more against the layout and the wiring.

`logicly harness layout` lists each part from end to end, marking a place it derived with the join that placed it, and each device's place in plan, the point on its part's edge its side puts it:

```text
  CV203     roller from (10200, -300, 800) to (10200, -2700, 800), heading 270, placed from CV201's right side at 900 mm
  M203      motor on CV203 at 1200 mm, right: (9900, -1500, 800)
```

Each derived place is the table's: CV203 starts at the table's `10200,-300,800`, heading 270.
Each device's point is where the drawing draws it: lane B runs towards -y, so its right is -x, and M203's box is on its -x edge.
A device on the wrong side checks clean, so this listing and the Plant view are where it shows.

Then open the [Plant view](Plant-view): open a Logix project of the workspace and select **Plant** in the activity rail, or **Open in tab** for the project's `~plant` tab beside a routine.
It opens in **Plan**, and **Fit plant** frames the whole plant again.
Hold it beside the drawing: each part where the drawing puts it, running the way its arrow points, each device on its side.
A layout with findings shows **Did not read** and each finding instead.

Now write the first spec; see [Run tests](Run-tests).
