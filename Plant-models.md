# Plant models

A plant model supplies the physical response an emulator lacks.
It reads controller outputs and writes simulated inputs. A test spec decides whether the program behaved correctly.

For example, the MotorBench ladder owns `Motor.Sts.Running`.
Our model observes that bit and sets a separate `SIM_MotorFeedback` after a short delay.
It does not write the program's running bit, so it cannot manufacture a passing seal-in test.

## Write a model

Save this as `tests/models/motor_feedback.py`:

```python
import logicly


class MotorFeedback(logicly.model.Model):
    watchTags = ("Motor.Sts.Running",)
    ownedTags = (logicly.model.TagDeclaration("SIM_MotorFeedback", "BOOL"),)
    intervalSeconds = 0.1

    def setup(self, turn):
        self.runningFor = 0.0

    def tick(self, turn):
        running = logicly.model.requireValue(turn, "Motor.Sts.Running")
        self.runningFor = self.runningFor + turn.deltaSeconds if running else 0.0
        logicly.model.write(turn, {"SIM_MotorFeedback": self.runningFor >= 0.2})
```

Each file defines one `logicly.model.Model` subclass.
`setup` runs once before the first tick. `tick` runs on each delivered poll.
`turn.deltaSeconds` is elapsed case time in seconds; it is zero on the first tick, and a `power: cycle` or a download in a spec adds none.
`logicly.model.write` queues a batch of writes until the turn ends.

## Model a line

A line of conveyors, stops and sensors needs no kinematics of its own.
Describe it in a [layout](Plant-layouts), name the layout in the model's `layout`, and map each signal to a tag in its `wiring`.
The model's `self.line` then moves the items, writes what its sensors see and publishes a frame of the line each tick.
`fixtures/stacking/plant.py` in the repository is one: its own code only loads items, counts doubles and declares its actions.
[Build a plant from a layout](Build-a-plant-from-a-layout) walks a line from its drawing to a model with no findings.
See [Python model reference](Python-model-reference#lines) for the line's API.

## Actions

An action is something done to the plant on purpose: a finger jammed, the air lost, an item taken
off by hand. A model declares each as a method marked `@logicly.model.action`, with typed
parameters. This one trips the motor's overload, and its feedback drops while the PLC still runs it:

```python
import logicly


class TrippingFeedback(logicly.model.Model):
    watchTags = ("Motor.Sts.Running",)
    ownedTags = (logicly.model.TagDeclaration("SIM_MotorFeedback", "BOOL"),)

    def setup(self, turn):
        self.tripped = False

    def tick(self, turn):
        running = logicly.model.requireValue(turn, "Motor.Sts.Running")
        logicly.model.write(turn, {"SIM_MotorFeedback": running and not self.tripped})

    @logicly.model.action()
    def trip(self, act):
        """Trip the motor's overload: its feedback drops."""
        self.tripped = True
        logicly.model.write(act, {"SIM_MotorFeedback": False})


bench = logicly.bench.create(TrippingFeedback(), initialValues={"Motor.Sts.Running": True})
logicly.bench.advance(bench, 0)
logicly.bench.act(bench, "trip")
logicly.bench.advance(bench, 0.1)
assert logicly.bench.requireValue(bench, "SIM_MotorFeedback") is False
```

- A spec runs one with a [`do` step](Test-spec-reference#run-an-action).
- The [Plant view](Plant-view#actions) gives each a button while a session plays.
- The offline bench runs one with [`logicly.bench.act`](Python-model-reference#create-and-bench).

There is no CLI command that runs an action. An agent writes a `do` step or uses the bench.
[Break a plant with an action](Break-a-plant-with-an-action) walks through one, and the
[model reference](Python-model-reference#actions) has the rules.

## Scaffold a model from the mapping routine

Where the program copies its I/O to its own tags in one routine, such as `IOMap`, start the model from it.
Build the simulation project first, then:

```sh
logicly model init --out tests/models/plant.py
```

It writes a model whose `io` table has each program tag the routine copies, and the `SIM_` member the model writes (an input) or reads (an output) for it:

```python
IO = {
    # in
    "Stn04.Prox": "SIM_Local_1_I.Data.3",  # Local:1:I.Data.3, MainProgram/IOMap:3
    # out
    "Line.Siren": "SIM_Local_3_O.Data.12",  # Local:3:O.Data.12, MainProgram/IOMap:38
}
```

- Run it once, when you start a model; it refuses to overwrite a file.
- Rungs that are not plain copies (an inverted contact, a branch, a latch, structured text) are listed in its output and as comments, never put in the table. Map each by hand where the model needs it.
- A system of controllers gets one table per controller, its entries qualified, `sort/DivertCtl.TallEye`.
- Where the harness names one layout, the model plays it, and each signal of its parts and devices is listed for you to wire through `IO`.

Then hold the table against the I/O list, wire the model's signals through it, `"PROX4.made": IO["Stn04.Prox"]`, and name the model in the harness.
From then on `logicly harness check`, `logicly test validate` and every run hold the table to the routine, before anything is held, and name the tag and the bit of each disagreement.
They hold each tag the model wires or watches to its controller's project too: a wired tag the project lacks is named at its wiring entry, and so is a wired word of a type the line cannot read or write, such as a bit past a SINT's 7.
A watched tag the project lacks, and a module's address such as `Local:1:I.Data.0` that a wire reads or the model watches, are said to be not checked; a run or a session refuses a module's word a wire writes, since the project states no type to write it as.
A disagreement means the plant or the program's mapping is wrong: decide which, and correct that one.

## Declare

```sh
logicly project sim MotorBench --name MotorBenchSim --model tests/models/motor_feedback.py
logicly target add echo 192.0.2.10 --via studio
```

Declare the model in the `harness` section of `logicly.yaml` at the workspace root, beside the project its specs resolve against:

```yaml
version: 1
harness:
  project: MotorBenchSim
  models:
    - tests/models/motor_feedback.py
```

Load `MotorBenchSim` onto a compatible Echo controller and put it in Run mode.
Model paths are relative to the workspace root; list each file. Every run and session hosts the harness's models, whichever target it is on.
Models are refused on hardware-class targets. See [Files and configuration](Files-and-configuration#workspace-file) for the rest of the file.

## Upgrade a workspace to a harness

The harness was once kept in `harness.yaml`, models were registered on a target with `target add --model`, and spec roots kept in `.logicly/harnesses.json`.
Logicly now refuses all three, naming this command:

```sh
logicly harness init --project MotorBenchSim
```

It moves `harness.yaml` into the `harness` section of `logicly.yaml` and removes it. Otherwise it writes the section from the targets' models and the spec root, then takes the models off the targets and removes `.logicly/harnesses.json`.
A target's `via` written as one name, as release 0.10.0 wrote it, is rewritten as a list of that name.
`--project` may be left out where the workspace registers one project.
It refuses, moving nothing, when two targets name different models or the old file names several spec roots: make them agree, then run it again.
Commit `logicly.yaml` with the rest of the workspace.

## Play the plant in a session

Start a session from the [Plant view](Plant-view#sessions), or at the prompt:

```sh
logicly session --target echo
```

Once it says it is ready, type a step a line: an action of the models (`jam station=4`), `use clear-jam` for a fragment of the harness's `fragments` folder, `set`, `expect`, `wait`, `watch` and `mark`.
Each step is recorded in order against case time from the segment's start, so `logicly history show <id>` reads the session back.

On an [Echo controller](Echo-controllers) the session plays in lockstep, the controller and the models stepping together, as a test does:

- It starts from the harness's start state, or from what the controller holds with `--as-found`.
- `speed 4x` paces it to four times the wall, from 0.25x to 8x. A plant too large for the speed plays as fast as it can, and the session says the speed it reached.
- `pause` and `resume` stop and start the controller's clock and the plant together.
- `reset` starts a new segment from the start state, with the plant built fresh, as a new session's would be.

On any other emulator it plays on the wall clock, at 1x, from what the controller holds, and refuses `speed`, `pause`, `resume` and `reset` by name, and `record` (see [Record a session into a spec](#record-a-session-into-a-spec)).
There the models tick on the controller's polls and stand still while it does not answer or run its logic, and each restart of the controller gives each model a restart turn that writes again what it owns; see [session](CLI-session#what-to-know) and [the wall clock's limits](Python-model-reference#restarts).
A start state cannot be restored there, so where the harness declares one, start it with `--as-found`; the Plant view does.

A session permits your live tag writes, but refuses tests and other sessions on its targets, naming the holder. In lockstep the session takes each write as a `set` step of its own at its next tick, said as from outside, so a recording holds it where it landed.
It has no verdict, and does not restore changed values when it stops.

Ctrl+C, `quit` or the end of a script stops a session started at the prompt.
A session started from the Plant view, or with `logicly session start` for an agent, plays on until `logicly session stop <id>` or the Plant view's Stop.
`logicly session follow <id>` only follows output, so Ctrl+C there leaves the session playing.

Each segment is traced from its first tick, as a test's case is: read one back with `logicly session trace <id>` (its latest, the one playing where one is) or `logicly session trace <id> 2 --tag Motor.Sts.Running`.
`--trace <tag>` traces a tag nothing else reads; see [Read a case's trace](Results-and-history#read-a-cases-trace).

Add `--plant` to see the plant as the [Plant view](Plant-view) draws it.
After each tick it prints a line for each model's line, its items, the parts that moved, those its model says are jammed and how many items fell, then the tick's tags for the lamps, pairs and wires:

```text
[   1.2s belt] 3 items, CV101, CV102 moving, 1 fell
[   1.2s] tags Stn01.Status 1, SIM_TrueAt.1 1, Stn01.Prox 0, Eyes unread (not written yet)
```

A model's own lines carry its name in the stamp, `[   1.2s belt]`; the tags line carries the time alone.
With `--json`, each frame is `{"event": "plant", "model", "layout", "t", "frame"}` and each tick's tags are `{"event": "tags", "t", "readings", "uncarried"}`.
A line's world says its names once, `{"event": "world", "layout", "names"}`, then each tick `{"event": "poses", "layout", "t", "items", "bodies", "moving", "signals", "fell", "falls"}`: each item's `id`, `kind`, `part` and `atMm` where it rests on one, and its centre `at` in mm and `rotation` as x, y, z, w.
Each reading is `{"tag", "value"}`, or `{"tag", "unread"}` with why; `uncarried` says why the wired words were left out of that tick, where they were.

### Record a session into a spec

Play the case once and keep it as a test. In lockstep, from the start state, give `record`, play, and give `record stop`:

```text
watch Stack.Count Stack.Full
record
put place=infeed
wait 4s
mark stacked
record stop
```

```text
[   4.1s] record stop  ok
  Draft written to tests/specs/recorded/20261208-101500-a1b2-1.yaml, which the suite's next test run runs
```

- The draft holds the segment from its start, not from `record`: the steps before it are how the line got there. A comment marks where `record` was given.
- Each step that settled ok is written in order, with a `wait` for the case time between them, and each case time as a comment. A `wait` you give after the last step is written too; the idle time after it is not.
- Each `mark` is an `expect` of the watched tags, at the values read on the tick it was taken, `within: 0ms`. Watch the tags before you mark: a mark with nothing watched expects nothing. A LINT or ULINT that read past 2^53 is said, not expected, since the record keeps a whole number exactly only to there; a real is expected as read. A mark given while a fragment or an action runs, or while an `expect` waits, is a comment: a spec has no place for it there, and the prompt says so under the mark. A mark given while a `wait` runs splits it.
- A step that failed, errored or was cut is a comment saying so, its time kept in the next `wait`. A refused step is not recorded.
- A step still running when the recording ends is a comment saying so.
- A `tag write` or a write from the tag table during the recording is a `set` said as from outside, at the tick it landed, splitting a `wait`. It sets each tag to what the controller took, named by its controller in a system's session; a tag given twice in one write is a second `set` after the first. A LINT or ULINT value past 2^53 is said, not set. A word a model's wiring writes is the model's to write, so a write to it is left out, saying why, as a spec could not hold it. Inside a fragment, an action or an `expect` it follows the rule for a mark, and the draft's header says it will not reproduce the session as it stands.
- Each write counts toward the segment's record like any step, so many writes fill it sooner: once full, the recording ends (`by: bound`).
- Where a fragment, an action or a `set` failed, errored or was still running, it may have written before it stopped, so the draft's header says it will not reproduce the session as it stands.
- Give `record path` for a path of your own: a new `.yaml` file from the workspace's root, under a spec root, outside the fragments folder. The default is `recorded/<session>-<segment>.yaml` under the first spec root, and a later recording of the segment given no path goes beside it as `-2` and on. A draft never overwrites a file. Where a draft was not written, its path stays its own for the rest of the segment, since `session draft` writes it there.
- A Reset, a stop, the daemon's stop and a fault each end the recording and write its draft, saying in its header what ended it.
- A script holds the clock between its lines, so its draft's waits are the script's at any speed. Once a hold runs out, the prompt prints `the script's next line did not come within 5 s, so the clock went on` (a step of kind `hold out` in `--json`), and the session stops holding for that script. A line that lands while another client's step runs holds nothing. Another client following the session, such as the Plant view, sees the clock stand still between the script's lines with no word of a hold. A line typed at a terminal or sent with `session send` lands where the clock had got to, and its draft's waits say so: record from a script where the times matter.
- `record` is refused as found and on the wall clock, since a test starts from the start state and plays tick for tick only in lockstep.
- In the [Plant view](Plant-view#sessions), **Record** and **Stop recording** do the same to the default path.

Run the draft on Echo as it is: it passes. Then edit it into the test you mean, loosening a mark's `within` or dropping a value it need not hold. Where a draft could not be written, the line says why and the `logicly session draft <session> <segment> --to <path>` command that writes it once the segment ends: the session keeps that recording whole in the segment's record for it. `session draft` drafts any ended segment from the start state in lockstep, the whole segment where it recorded none. After a `record stop`, recording to another path and stopping again drafts the segment so far at once.

### Play a system in a session

For a [system of controllers](Files-and-configuration#a-system-of-controllers), bind each controller to its target, or start it from the Plant view, which offers a target for each controller, the one of its own name first:

```sh
logicly session --target line=echo-line --target skid=echo-skid
```

- A controller you leave out runs on the registered target of its own name.
- One session holds every target, reached through one engine, and plays every controller on one clock: in lockstep where Echo steps them all, with the links crossing a step at a time as in a test, and on the wall clock otherwise.
- From the start state, each segment first runs the start state's reset fragment. A reset that does not pass ends the session with exit `2`, naming it, before any step is taken. Where the system has links and nothing waited for them to settle, the record says the links were not waited for.
- The models read every controller's tags. Each write goes to the target of the controller it names.
- `reset` resets each controller in turn.

## Use models in tests

Run a test against the emulator as usual. Do not name models inside the spec: the harness names them.
Each case gets fresh model instances.
Tests step Echo's controller time and wait for model writes before advancing again. A run whose target no engine can step that way is refused before anything is held.
A `power: cycle` or a download in a spec takes none of the case's time: see [a plant across a restart](Test-spec-reference#a-plant-across-a-restart).
A controller whose time goes back while the case steps it ends the case as an `error`:

```text
the clock of Echo controller Line went back to 66000 ms before the case began, before the models' last tick at 200 ms: models cannot tick back in time
```

On the wall clock a busy model can skip polls. The next tick's `deltaSeconds` includes that elapsed time and `skippedPolls` reports the count.
A turn moves a model's clock at most 1000 ms, the most a line's world may step at once. A turn that comes later moves it 1000 ms and says so in the model's log, and that model runs behind the wall clock by the rest from then on:

```text
its turn came 2400 ms after its last, more than the 1000 ms one turn may step: its clock moved 1000 ms, and is 1400 ms behind the wall in all
```

Each model keeps its own clock, so two models can fall behind by different amounts. A model with no line is held to the same 1000 ms.

The fastest polling interval is 100 ms. A harness's models share the fastest requested interval and all tick on each delivered poll.
Exceptions, refused model writes and turns exceeding `tickDeadlineSeconds` end a case as `error`.
A hosted model fault also stops the remaining cases, even with fail-fast off; those cases are recorded as `not-run`.
Read model logs, rates and skipped polls in the result.

## Check a model offline

Run this script beside `motor_feedback.py` in `tests/models`, or use the downloadable bench
script, saved as `tests/bench_feedback.py`, which finds that file in `models/` beside it.

```python
import logicly
from motor_feedback import MotorFeedback

bench = logicly.bench.create(MotorFeedback(), initialValues={"Motor.Sts.Running": True})
logicly.bench.advance(bench, seconds=0.3)
assert logicly.bench.requireValue(bench, "SIM_MotorFeedback") is True
```

An offline bench runs Python model behavior against a tag table. It does not execute Logix ladder.

[Download the examples](Examples) · [Model and bench API](Python-model-reference) · [Session command](CLI-session)
