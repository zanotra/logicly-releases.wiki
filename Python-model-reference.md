# Python model and bench API

Use a `Model` for the process response missing from an emulator.
Use `logicly.bench.create()` to check that model offline against a tag table.
For the full workflow, see [Plant models](Plant-models).

Jump to: [Model](#model) · [Lines](#lines) · [Actions](#actions) · [Restarts](#restarts) · [TagDeclaration](#tagdeclaration) · [Turn](#turn) · [Bench](#create-and-bench)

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
    layout = "tests/layouts/line.layout.yaml"
    wiring = {"M101.run": "Belt.Run", "PE101A.blocked": "Belt.Eye.0", "CV101.count": "SIM_TrueOnInfeed"}

    def setup(self, turn):
        self.line.add("CARTON", "CV101")

    def tick(self, turn):
        self.line.tick(turn)
```

The daemon reads and checks the layout and hands it to the host before the first poll, and the host builds `self.line` from it.
A wiring the layout cannot carry refuses the model as it loads; `logicly harness check` and `logicly test validate` report each problem at its entry, `tests/models/line.py wiring["M101.run"]`.
A wired or watched tag its controller's project lacks is a finding there too.
The tags a model watches are its `watchTags` and every tag its wiring reads.

Each tick, the line reads the wires to be read, steps its world on them to the turn's time, writes the wires to be written where they changed, and publishes its frame.
A wire written to one bit makes the whole word the model's: the line writes every bit it does not wire as 0.
On a controller the line writes each word as its tag's type holds those bits: a SINT with only bit 7 on is -128, a UDINT with only bit 31 on is 2147483648.
A word a wire reads or writes is an integer of any width, SINT to LINT or their unsigned forms, whose wired bits are below its width, or a BOOL a bit's signal is read or written whole; any other is a `wiring` finding at validate and before a run or a session starts.
A spec that writes such a word, or a bit of it, is refused at validate and before a run holds anything.
If the word aliases a rack slot, this also covers the rack image, the slot and its bits.
A person's write to it under a session while the model runs is not refused: the model writes the word again when the signal next changes.

| `logicly.plant.Line` member  | Meaning                                                                                                    |
| ---------------------------- | ---------------------------------------------------------------------------------------------------------- |
| `parts`, `devices`           | The layout's parts and devices, by name                                                                    |
| `items`                      | Every `logicly.plant.Item` on the line                                                                     |
| `add(kind, part, atMm=None)` | Put an item on a part, its leading edge at `atMm` (its length by default); `None` if no room               |
| `load(elevator, kind)`       | Load an item on an elevator's carrier, or a workspace part's that carries round a loop; `None` if loaded   |
| `remove(item)`               | Take an item off by hand                                                                                   |
| `on(part)`                   | The items on a part, downstream first                                                                      |
| `lying_on(part)`             | Each item a part holds up with its leading edge along it, one crossing onto or off it too, in no set order |
| `moving(part)`               | Whether a part carries its items this tick                                                                 |
| `carrier(elevator)`          | Where an elevator's carrier is along its loop, in mm                                                       |
| `position(actuator)`         | How far out a stop, pusher, lift or anything a workspace defines that strokes is, from 0 to 1              |
| `signal(name, signal)`       | What a signal the line writes says now, wired or not                                                       |
| `tick(turn)`                 | `advance(turn)` then `report(turn)`                                                                        |
| `advance(turn)`              | Read the wires and move the line on                                                                        |
| `report(turn)`               | Write the wires that changed and publish the frame                                                         |
| `frame()`                    | The frame the line would publish now                                                                       |

Each entry in `parts` or `devices` is a dictionary of the resolved layout entry:

- **Common fields:** `name`, `kind`, placement (`at`/`heading` on parts; `on`/`at_mm`/`side` on devices), references (`motor`, `valve`, `switches`, `into`), `signals`, `params` (only fields explicitly written in YAML), and `numbers` (all resolved numeric parameters including defaults and motor-supplied values, e.g. `self.line.parts["CV101"]["numbers"]["speed_mms"]`).
- **Direct geometry fields:** parts expose `length_mm`, `width_mm`, and `rise_mm` directly; motors expose any stated `speed_mms` and `start_ms` directly (leaving `numbers` empty).
- Missing names raise `KeyError`; `add` past a part's length raises `ValueError`. An `Item` exposes `id`, `kind`, `lengthMm`, `part`, `atMm` (leading edge), and `acrossMm` (positive left).

**World stepping and queuing:**
The daemon steps the layout's rigid-body world in a dedicated process (deterministic per world version across platforms):

- `add` and `load` send immediately and return the new `Item` or `None` if blocked.
- `remove` queues (refusing unknown or already-queued items with `ValueError`) and flushes automatically before any read (`items`, `on`, `lying_on`, `signal`, `moving`, `carrier`, `position`).
- `advance` flushes queued changes and steps the world (at most `1000 ms` / `logicly._core.TURN_LIMIT_MS` per advance; models with `intervalSeconds > 1.0` are refused at load, and skipping advances beyond `1000 ms` or any world failure ends the case as `error`). Fallen items log to the model log.

### The frame

After each tick, a line publishes a version `2` frame (`logicly.plant.FRAME_VERSION`) containing only model-side state (items, moving bodies, and sensors come directly from the physics world). Frames never affect test verdicts and must stay within `logicly.model.FRAME_BOUND` (64 KiB JSON).

| Key       | Meaning                                                                                                        |
| --------- | -------------------------------------------------------------------------------------------------------------- |
| `version` | Always `2` (the Plant view rejects mismatched versions while still drawing world items)                        |
| `parts`   | Jammed parts by name (`{"jammed": true}`)                                                                      |
| `devices` | Control devices (`run`, `pressed`, `healthy`, `ok`, `ready`, stack-light colours, or `on`; omits world bodies) |

Read item positions in tests via `self.line.items`, not the frame. See [Plant models](Plant-models#play-the-plant-in-a-session) for `--plant` output.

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
        if remaining + items > 10:
            raise logicly.model.ActionRefused("the feeder holds at most 10 items")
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

| `logicly.model` name     | Meaning                                                                         |
| ------------------------ | ------------------------------------------------------------------------------- |
| `action(**bounds)`       | Marks a method as an action; `bounds` gives a parameter a `Range` or a `Choice` |
| `ActionRefused(message)` | Decline an action and tell the caller why                                       |
| `Range(low, high)`       | The lowest and the highest an `int` or `float` parameter takes, both included   |
| `Choice(*values)`        | The only values a parameter takes                                               |

- **Signature:** `def name(self, act, ...)` taking `act` (`Turn`) followed by required parameters annotated `int`, `float`, `bool`, or `str` (no defaults). Names cannot be `setup`, `tick`, start with `_`, or collide across models in a harness; docstrings appear as button tooltips in Plant view.
- **Reads (`act`):** Reads the latest poll overlaid with the model's own landed writes (from earlier ticks or actions) at the last tick's timestamp (`deltaSeconds == 0`). Unhealthy/stale readings are never overlaid; reading an unwatched or non-`ok` tag raises a fault.
- **Writes & timing:** Writes land before the next tick (single-bit writes like `SIM_JamOut.4` modify only that bit). Actions before the first tick are refused. To update a line immediately inside an action (such as `self.line.remove(item)`), call `self.line.report(act)`.

Raise `logicly.model.ActionRefused(message)` inside an action when the plant cannot do what was asked.
The caller sees the reason. The Plant session keeps running. A spec records an `error` for this case
and runs the next one unless `--fail-fast` is set. Other exceptions fault the model, as does
`ActionRefused` raised in `setup`, `tick` or `restarted`.

Check before changing the model or its line. Refusing discards the action's queued tag writes
and frame. Changes to Python objects, changes already made to the line and log entries remain.

## Restarts

When a controller restarts, it may lose values the model wrote (downloads always reset tags; power cycles can too). Before stepping again, Logicly runs a **restart turn** for each model that has completed at least one tick:

1. **Automatic rewrite of owned tags:** Every word written by the model's `wiring` and every tag in `ownedTags` (except tags an attended spec lists in `drives`) is re-queued automatically in its last-landed order. A `Line` model needs no extra code.
2. **Optional `restarted(self, turn)` callback:** Receives a `logicly.model.Restart` turn reading the fresh post-restart controller state (`changedTags` lists tags differing from the last tick; `lastWritten` maps previously written tags on restarted controllers). Call `logicly.model.writeAgain(turn, tags=None)` to restore non-owned level tags (like indicator lamps) without re-triggering transient pulses.
3. **Flush and re-read:** All queued writes land (and log) before the restarting step completes, then the controller is re-read so any action before the next tick sees restored values. The next `tick` sets `turn.restarted = True` (and `turn.restartedControllers` in a system).

```python
import logicly
from logicly.model import TagDeclaration


class Tank(logicly.model.Model):
    watchTags = ("Inlet.Open",)
    ownedTags = (TagDeclaration("SIM_Level", "DINT"),)

    def tick(self, turn):
        if logicly.model.requireValue(turn, "Inlet.Open"):
            logicly.model.write(turn, {"SIM_Level": 40, "Panel.LevelLamp": True})

    def restarted(self, turn):
        logicly.model.writeAgain(turn, ["Panel.LevelLamp"])


bench = logicly.bench.create(Tank(), initialValues={"Inlet.Open": True})
logicly.bench.advance(bench, 0)
logicly.bench.restart(bench, lose={"SIM_Level": 0, "Panel.LevelLamp": False})
assert logicly.bench.requireValue(bench, "SIM_Level") == 40
assert logicly.bench.requireValue(bench, "Panel.LevelLamp") is True
```

| Trigger                                              | When the restart turn runs                                    | Notes                                                                                                        |
| ---------------------------------------------------- | ------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Spec `power: cycle` or `download`                    | Immediately after controller answers, before any tick         | Adds `0` to `timeSeconds`; world stands still                                                                |
| Spec `mode: run` / `program`                         | Once controller answers in the new mode                       | Models continue ticking during key-turn pauses                                                               |
| Wall-clock [session](CLI-session#clocks-and-startup) | On Run/Program mode change or recovery from contact/read loss | Mode polled every 10 ticks; network gaps trigger a restart turn just like power cycles, rewriting owned tags |

- **Scope & faults:** Only restarted controllers' tags are rewritten; program tags and earlier spec `set`s are not (use a model `@action` to persist state across restarts). Exceptions, refused/unconfirmed writes, deadline overruns, or failed post-restart reads end the case as `error` (or fault a session).
- **Loss of contact:** If a controller stops answering during a tag read, the poll can take about 15 s to time out. Models wait for the first controller's poll. If another controller stalls, models can keep ticking with its last readings until the failed poll returns. The session can still show `running` without a `still` event. A short outage can pass without a warning.
- **Wall-clock limits:** Rapid Program-and-back transitions between 10-poll mode checks are missed; external Echo dashboard restarts are unseen in lockstep. See [CLI session](CLI-session#clocks-and-startup) for poll-retry intervals.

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

| Member                 | Meaning                                                          |
| ---------------------- | ---------------------------------------------------------------- |
| `timeSeconds`          | Seconds since the case's first poll, of the case's time          |
| `deltaSeconds`         | Seconds since this model's last executed tick; zero on its first |
| `skippedPolls`         | Polls skipped while a previous turn was still busy               |
| `readings`             | Mapping of watched addresses to `Reading`                        |
| `changedTags`          | Frozen set of readings changed since this model's previous tick  |
| `restarted`            | True where a controller restarted since this model's last tick   |
| `restartedControllers` | In a system, the controllers that restarted since its last tick  |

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
`timeSeconds` or `deltaSeconds`. What the model owns is written again before the controller is
stepped on: see [Restarts](#restarts).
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

| `logicly.bench` function                      | Meaning                                                                                      |
| --------------------------------------------- | -------------------------------------------------------------------------------------------- |
| `setValues(bench, values)`                    | Put a mapping of values into the tag table                                                   |
| `reading(bench, tag)`                         | `Reading` with quality and reason, including when missing                                    |
| `value(bench, tag)`                           | Current table value, or `None` if unavailable                                                |
| `requireValue(bench, tag)`                    | Current table value, or `logicly.errors.ReadingUnavailable`                                  |
| `advance(bench, seconds)`                     | Advance nonnegative time, executing every reached tick boundary                              |
| `runUntil(bench, condition, timeoutSeconds)`  | Advance tick by tick until a no-argument predicate is true; otherwise raise `TimeoutError`   |
| `act(bench, action, **args)`                  | Run the model's action between two ticks, its writes in the table before the next one        |
| `plant_command(bench, command)`               | Apply a plant command between ticks and update the frame and wired values in the tag table   |
| `restart(bench, lose=None, controllers=None)` | Restart the controller between two ticks: the table holds `lose`, then the restart turn runs |

**Bench rules:**

- Time starts at `0` (`advance(bench, 0)` runs the first tick), rounds to milliseconds, never skips polls, and ignores tag case. Missing watched tags return error-quality readings; after any `ModelFault`, later advances re-raise it.
- Bit addresses (`SIM_JamOut.4`) read/write against their word's declared `ownedTags` type (default `DINT`, or `BOOL` for whole-tag bit wires); out-of-range bits raise `ValueError` / `ModelFault` (and invalid read wires raise `Refused(code="wiring")` at creation).
- `restart(bench, lose=..., controllers=...)` adds no time and seeds `lose` into the table before running the restart turn. `act` raises `logicly.model.ActionRefused` (a `ValueError`) for an unknown action, invalid or missing arguments, a call before the first tick or a refusal from the action itself. You can catch it and continue using the bench.
- Runs in process without enforcing the hosted wall-time kill deadline.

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
