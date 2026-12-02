# Python model and bench API

Use a `Model` for the process response missing from an emulator.
Use `logicly.bench.create()` to check that model offline against a tag table.
For the full workflow, see [Plant models](Plant-models).
See [Python automation](Python-automation#migrate-from-the-081-sdk) to migrate scripts written for 0.8.1.

## Model

A hosted file defines one subclass of `logicly.model.Model` with a `tick(self, turn)` method.

| Attribute or method   | Default          | Meaning                                                                                                                                                           |
| --------------------- | ---------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `watchTags`           | Must be supplied | Nonempty tuple/list of tag addresses to read; may be empty for a model of a line                                                                                  |
| `ownedTags`           | `()`             | Tuple/list of model-owned `TagDeclaration` records for a derived simulation project                                                                               |
| `intervalSeconds`     | `None`           | Requested interval in seconds; defaults to the 0.1 s floor                                                                                                        |
| `assumes`             | `{}`             | Mapping of tag address to the value its fresh state needs the controller to hold                                                                                  |
| `tickDeadlineSeconds` | `5.0`            | Maximum wall seconds for one hosted turn, including setup                                                                                                         |
| `name`                | `None`           | Recorded model name; hosted files default to their filename without `.py`                                                                                         |
| `setup(self, turn)`   | Does nothing     | Called once before the first tick                                                                                                                                 |
| Actions               | None             | Methods marked `@logicly.model.action`; see [Actions](#actions)                                                                                                   |
| `tick(self, turn)`    | Required         | Called on each delivered poll                                                                                                                                     |
| `layout`              | `None`           | One of the harness's [layouts](Plant-layouts), a `.yaml` path from the workspace root                                                                             |
| `wiring`              | `None`           | Mapping of `PART.signal` or `DEVICE.signal` to a tag address; needs a `layout`                                                                                    |
| `line`                | Built for you    | The `logicly.plant.Line` the host builds from `layout` and `wiring` before setup                                                                                  |
| `io`                  | `None`           | Mapping of each program tag to the `SIM_` member the model writes or reads for it; see [Scaffold a model](Plant-models#scaffold-a-model-from-the-mapping-routine) |

Intervals below 0.1 s are clamped. Positive, finite interval and deadline values are required; booleans are refused.
Models sharing a target all tick on each shared poll at the fastest requested interval.
Use ordinary instance attributes for state; they reset with each fresh case instance.

`io` states which `SIM_` member stands for which program tag: `{"Stn04.Prox": "SIM_Local_1_I.Data.3"}`. Take the wiring's and watched tags' addresses from it, `IO["Stn04.Prox"]`, so each bit is named once.
`logicly harness check`, `logicly test validate` and every run hold it to the program's mapping routine, and a model with `io` takes every member the routine copies that it wires or watches from it.
A model without `io` is not checked, and validate's coverage says so.

`assumes` says what the controller must hold for the model's fresh state to fit it, such as `{"Elev.Phase": 0}` for a plant whose elevator starts at home.
Each value is a bool, an int, a finite float or a str, compared for equality against the tag's own type.
A run reads every assumed tag once, after it starts and before the first case writes; one that does not hold makes every case `setup-failed` with one reason naming it.
See [Start every run from a start state](Run-tests#start-every-run-from-a-start-state).

In a harness of several [controllers](Files-and-configuration#a-system-of-controllers), every tag a model watches, writes or owns starts with its controller's name and `/`, such as `skid/FromLine.Word`.
A model whose tag is spelled otherwise is refused when its run's case starts, naming the model and the tag.

## Lines

A model of a line names its layout and wires its signals, and ticks its line:

```python
import logicly


class Belt(logicly.model.Model):
    layout = "line/line.layout.yaml"
    wiring = {"M101.run": "Belt.Run", "PE101A.blocked": "Belt.Eye.0", "CV101.count": "SIM_TrueOnInfeed"}

    def setup(self, turn):
        self.line.add("CARTON", "CV101")

    def tick(self, turn):
        self.line.tick(turn)
```

The daemon reads and checks the layout and hands it to the host before the first poll, and the host builds `self.line` from it.
A wiring the layout cannot carry refuses the model as it loads; `logicly harness check` and `logicly test validate` report each problem at its entry, `line/plant.py wiring["M101.run"]`.
A wired or watched tag its controller's project lacks is a finding there too.
The tags a model watches are its `watchTags` and every tag its wiring reads.

Each tick, the line reads the wires to be read, steps its world on them to the turn's time, writes the wires to be written where they changed, and publishes its frame.
A wire written to one bit makes the whole word the model's: the line writes every bit it does not wire as 0.
On a controller the line writes each word as its tag's type holds those bits: a SINT with only bit 7 on is -128, a UDINT with only bit 31 on is 2147483648.
A word a wire reads or writes is an integer of any width, SINT to LINT or their unsigned forms, whose wired bits are below its width, or a BOOL a bit's signal is read or written whole; any other is a `wiring` finding at validate and before a run or a sim starts.
A spec that writes such a word, or a bit of it, is refused at validate and before a run holds anything.
A person's or a sim's write to it while the model runs is not refused: the model writes the word again when the signal next changes.

| `logicly.plant.Line` member  | Meaning                                                                                                    |
| ---------------------------- | ---------------------------------------------------------------------------------------------------------- |
| `parts`, `devices`           | The layout's parts and devices, by name                                                                    |
| `items`                      | Every `logicly.plant.Item` on the line                                                                     |
| `add(kind, part, atMm=None)` | Put an item on a part, its leading edge at `atMm` (its length by default); `None` if no room               |
| `load(elevator, kind)`       | Load an item on an elevator's carrier; `None` if it is loaded                                              |
| `remove(item)`               | Take an item off by hand                                                                                   |
| `on(part)`                   | The items on a part, downstream first                                                                      |
| `lying_on(part)`             | Each item a part holds up with its leading edge along it, one crossing onto or off it too, in no set order |
| `moving(part)`               | Whether a part carries its items this tick                                                                 |
| `carrier(elevator)`          | Where an elevator's carrier is along its loop, in mm                                                       |
| `position(actuator)`         | How far out a stop, pusher or lift is, from 0 to 1                                                         |
| `signal(name, signal)`       | What a signal the line writes says now, wired or not                                                       |
| `tick(turn)`                 | `advance(turn)` then `report(turn)`                                                                        |
| `advance(turn)`              | Read the wires and move the line on                                                                        |
| `report(turn)`               | Write the wires that changed and publish the frame                                                         |
| `frame()`                    | The frame the line would publish now                                                                       |

A name the layout lacks raises `KeyError` naming what it has; an `add` past its part raises `ValueError`.
An `Item` has `id`, `kind`, `lengthMm`, `part`, `atMm` (its leading edge from the part's start) and `acrossMm` (towards the part's left).

The line moves nothing itself: its layout's world does, rigid bodies the daemon steps in a process of its own for the case or sim.
Friction carries an item while its part's motor runs, and contact keeps it from the item ahead, so items queue touching and press as on a real line.
Under one world version the same readings and times give the same writes, frames and item poses on every platform.

A change goes to the world when it is sent:

- `add` and `load` send at once and answer what the world did: the item, or `None` where there was no room.
- `remove` queues, and the first read after it (`items`, `on`, `lying_on`, `signal`, `moving`, `carrier`, `position`) sends the queue first, so an eye reads an item added under it in the same turn.
- `advance` sends what is queued and steps the world; nothing else steps it.
- `remove` refuses at once, with a `ValueError` naming the item, one the world as it last answered no longer has, or whose removal is queued already.
- A change the world will not make raises at the call that sent it, naming the change.

Advance a line every turn of its model: `tick` does.
One advance steps the world at most 1000 ms (`logicly._core.TURN_LIMIT_MS`), so a model of a line whose `intervalSeconds` is longer is refused as it loads.
An advance further than that from the line's last ends the case in the world's words, as `the line's advance to 2000 ms is 2000 ms after its last, at 0 ms: more than the 1000 ms one advance may step, as from a turn that came late or a line not advanced every turn`.
A line advanced every other turn of a 600 ms model asks for 1200 ms, and is refused so.
An item that leaves the world by no exit is logged in the model's log, as `plant: item 7 (CARTON) fell from CV203 at 12.346 s`.
A world that fails ends the case as `error` in the world's words, whatever the model does.

### The frame

A frame is what a model's line publishes after each tick: the state of its parts, devices and items, which the Plant view draws.
It never decides a verdict: a spec judges tags.
`logicly.plant.FRAME_VERSION` is `1`, and the frame says its version.

| Key       | Meaning                                                                                                            |
| --------- | ------------------------------------------------------------------------------------------------------------------ |
| `version` | The frame's shape, `1`                                                                                             |
| `parts`   | By name: `moving`, an elevator's `carrier_mm`, and `jammed` where a jam is on                                      |
| `devices` | By name: a stop, pusher or lift's `out` from 0 to 1; a sensor's `made` or `blocked`; a motor's `run` and `running` |
| `items`   | Each item's `id`, `item` kind, `part`, `at_mm` and `across_mm`                                                     |

- An item between two parts is on the part under its centre, kept until its centre is 10 mm past it.
- An item on a raised lift stays on its transfer, and `across_mm` moves.
- An item on an elevator's carrier has its carrier's `carrier_mm` as its `at_mm`, so it is drawn on the carrier.
- An item nothing holds up, falling or wedged, is drawn where it last rested on a part.
- A frame from an older library with an item's `dropped` is read without it.

A frame is at most `logicly.model.FRAME_BOUND` bytes, 64 KiB, as JSON; one past it is the model's fault.
`logicly test run --plant` and `logicly sim --plant` say each frame they are handed as a line, at most one per model per tick, then the tick's tags for the lamps, pairs and wires.

## Actions

A method marked `@logicly.model.action` is an action: something done to the plant, run as a turn
of its own between two ticks.

```python
import logicly
from logicly.model import Choice, Range


class Chain(logicly.model.Model):
    watchTags = ("SIM_FeedRemaining",)

    def tick(self, turn):
        pass

    @logicly.model.action(station=Range(1, 8))
    def jam(self, act, station: int):
        """Jam a station's finger out: it never goes in."""
        logicly.model.write(act, {f"SIM_JamOut.{station}": True})

    @logicly.model.action()
    def feed(self, act, items: int):
        """Load this many more items."""
        remaining = logicly.model.requireValue(act, "SIM_FeedRemaining")
        logicly.model.write(act, {"SIM_FeedRemaining": remaining + items})

    @logicly.model.action(rate=Choice("off", "steady"))
    def take(self, act, rate: str):
        logicly.model.write(act, {"SIM_TakeRate": rate})


bench = logicly.bench.create(Chain(), initialValues={"SIM_FeedRemaining": 0, "SIM_JamOut": 0})
logicly.bench.advance(bench, 0)
logicly.bench.act(bench, "jam", station=4)
logicly.bench.act(bench, "feed", items=3)
assert logicly.bench.requireValue(bench, "SIM_JamOut") == 1 << 4
assert logicly.bench.requireValue(bench, "SIM_FeedRemaining") == 3
```

| `logicly.model` name | Meaning                                                                         |
| -------------------- | ------------------------------------------------------------------------------- |
| `action(**bounds)`   | Marks a method as an action; `bounds` gives a parameter a `Range` or a `Choice` |
| `Range(low, high)`   | The lowest and the highest an `int` or `float` parameter takes, both included   |
| `Choice(*values)`    | The only values a parameter takes                                               |

- The method takes `act`, a `Turn`, then each parameter annotated `int`, `float`, `bool` or `str`, with no default. Every parameter is given whenever the action runs.
- Its name is how a spec's `do`, the Plant view's button and the bench call it: not `setup`, not `tick`, and not starting with `_`. Its docstring is the button's tip.
- Two models of one harness never declare an action of one name.
- A class whose action does not read so is refused as it is made, naming the model and the action.
- `act` reads what a tick reads, at the last tick's time, with `deltaSeconds` zero: the last poll, with each write the model landed that the poll was read before laid over it. So it sees its own tick's writes and an earlier action's, and a bit written of a watched word is in the word. A tick reads the same way, so a tick on a poll read while an action's write landed does not undo it. A write is never laid over a reading that is not `ok`: a controller the poll could not read stays stale. Reading a tag the model does not watch or wire, or one that is not `ok`, raises as it does in a tick: a fault, never a zero.
- What it writes lands before the next tick, through the controller as a tick's writes do; in a system, each controller gets its own tags. A frame it publishes is the line's next frame.
- An action before the model's first tick is refused, since it has no poll to read. An exception in one is a `ModelFault`, as in a tick.
- A write of one bit, such as `SIM_JamOut.4`, changes only that bit of the word. A spec's `set` of the word and an action's bit land in the order they run, so the later write wins for that bit.

A model of a line can change the line itself in an action, such as `self.line.remove(item)` to take
an item off by hand, then call `self.line.report(act)` so the frame and the wired signals say so at
once.

## TagDeclaration

```python
import logicly

logicly.model.TagDeclaration("SIM_MotorFeedback", "BOOL")
logicly.model.TagDeclaration("SIM_Levels", "REAL", dimensions=(4,))
```

`logicly.model.TagDeclaration(name, dataType, dimensions=())` is a model-owned controller declaration.
Names must be valid Logix tag names and unique within the model, ignoring case.
In a system of controllers, a name starts with its controller's, `line/SIM_Faults`, and only the simulation built for that controller's project declares it.
Dimensions are up to three positive extents, outermost first; an empty tuple means scalar.
`project sim --model` adds these declarations to the generated project.
Use `logicly.project.declareTag(project, ...)` for direct project edits instead.

## Turn

The host supplies a `logicly.model.Turn` to setup and tick. Do not construct it in a hosted model.

| Member         | Meaning                                                          |
| -------------- | ---------------------------------------------------------------- |
| `timeSeconds`  | Seconds since the case's first poll, of the case's time          |
| `deltaSeconds` | Seconds since this model's last executed tick; zero on its first |
| `skippedPolls` | Polls skipped while a previous turn was still busy               |
| `readings`     | Mapping of watched addresses to `Reading`                        |
| `changedTags`  | Frozen set of readings changed since this model's previous tick  |

| `logicly.model` function  | Meaning                                                            |
| ------------------------- | ------------------------------------------------------------------ |
| `reading(turn, tag)`      | `Reading` with tag, value, quality and reason; `absent` if missing |
| `value(turn, tag)`        | Current `Value` only for `ok` quality; otherwise `None`            |
| `requireValue(turn, tag)` | Current value, or `logicly.errors.ReadingUnavailable`              |
| `write(turn, values)`     | Queue a mapping of tag addresses to BOOL, number or STRING values  |
| `log(turn, text)`         | Add text to the case/model log                                     |

`Value` is `bool | int | float | str`. `Reading` and `Value` are shared with the target and bench namespaces.

Queued writes are sent after the turn returns.
Callback failure discards queued writes. Helpers refuse completed turns with code `finished`;
the turn's readable fields remain snapshots.
Writing a tag twice preserves its first position in the batch and uses its last value.
An unreadable input should be handled explicitly; do not silently interpret `None` as a false process signal.

On wall-clock execution, the next `deltaSeconds` spans skipped polls.
Echo test runs wait for each model turn and its writes before stepping onward.
A `power: cycle` or a download in the spec takes none of the case's time, so it adds none to
`timeSeconds` or `deltaSeconds`.
A hosted exception, refused write or missed deadline causes a `ModelFault` and an `error` case.

## create and Bench

`logicly.bench.create(model, initialValues=None, controller=None, workspace=None, controllers=None)` returns a `logicly.bench.Bench`.
Pass a model instance, initial tag mapping and an optional `controller` callback.
It needs no daemon, engine or controller and does not execute project ladder.
A model of a line reads its layout in `workspace`, the current directory by default, with the daemon's own reader and checks, and records each tick's frame in `frames`.
For a harness of several controllers, `controllers` names them, and the wiring's tags are qualified.
Run this example beside the [downloadable `motor_feedback.py` model](Examples).

```python
import logicly
from motor_feedback import MotorFeedback

bench = logicly.bench.create(
    MotorFeedback(),
    initialValues={"Motor.Sts.Running": True},
)
logicly.bench.advance(bench, seconds=0.3)
assert logicly.bench.requireValue(bench, "SIM_MotorFeedback") is True
```

| Bench member     | Meaning                                            |
| ---------------- | -------------------------------------------------- |
| `name`           | Explicit model name or class name                  |
| `timeSeconds`    | Current simulated seconds                          |
| `logs`           | List of `(time, text)` log tuples                  |
| `writeTurnCount` | Count of model turns that wrote at least one value |
| `frames`         | List of `(time, frame)` tuples a line published    |

| `logicly.bench` function                     | Meaning                                                                                    |
| -------------------------------------------- | ------------------------------------------------------------------------------------------ |
| `setValues(bench, values)`                   | Put a mapping of values into the tag table                                                 |
| `reading(bench, tag)`                        | `Reading` with quality and reason, including when missing                                  |
| `value(bench, tag)`                          | Current table value, or `None` if unavailable                                              |
| `requireValue(bench, tag)`                   | Current table value, or `logicly.errors.ReadingUnavailable`                                |
| `advance(bench, seconds)`                    | Advance nonnegative time, executing every reached tick boundary                            |
| `runUntil(bench, condition, timeoutSeconds)` | Advance tick by tick until a no-argument predicate is true; otherwise raise `TimeoutError` |
| `act(bench, action, **args)`                 | Run the model's action between two ticks, its writes in the table before the next one      |

The first tick is at time zero. `logicly.bench.advance(bench, 0)` executes it.
Advance and timeout durations must be finite, nonnegative numbers, not booleans.
Time is rounded to milliseconds. Tag matching ignores case and no polls are skipped.
A missing watched tag gives an error-quality reading.
A bit address of an integer word the table holds, such as `SIM_JamOut.4`, sets or clears that bit of the word, and reads back from the word. The word keeps its type: the one the model declares in `ownedTags`, else a DINT, so bit 31 of a DINT is its sign. A bit past the word's width is refused with a `ValueError` naming the tag and the bit, as the controller refuses it; a turn that writes one is a `ModelFault`.
`act` refuses, with a `ValueError` naming it, an action the model does not declare, a parameter missing, unknown, of the wrong type or out of its range or choices, and a bench not yet advanced to its first tick. [Actions](#actions) has an example.

After a model fault, later advances raise the same fault.
The offline bench runs in process; it does not enforce the hosted process's wall-time kill deadline.
The bench has no project, so a line writes each word as the bench types it: the type the model declares in `ownedTags` where it owns the word or the array it is an element of, else a DINT (a BOOL where a bit's signal is wired to it whole), and a bit past 31 of a word it does not own is the model's fault.
A read wire is held to the same types as the bench is created: one the line cannot read, such as `Small.8` of a SINT the model declares or `Run.32` of a word it does not, is refused with a `Refused` of code `wiring`, naming each entry as `logicly harness check` does.

## Controller callback

The optional callback receives a `logicly.bench.ControllerTurn` before each model tick.
It can emulate a small controller response for a focused model check.

| ControllerTurn field          | Meaning                                                         |
| ----------------------------- | --------------------------------------------------------------- |
| `timeSeconds`, `deltaSeconds` | Current bench time and elapsed time since the previous callback |

Use `logicly.bench.reading`, `value`, `requireValue` and `setValues` with that turn as the first
argument to access the local table. The handle expires when the callback returns.

The controller callback sees the previous model turn's writes.
Then the model reads, ticks and updates the table for the next turn.
This sequence checks your Python model, not the actual Logix program.

[Download the offline bench example](Examples) · [Error reference](Python-errors)
