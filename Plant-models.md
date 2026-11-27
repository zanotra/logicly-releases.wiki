# Plant models

A plant model supplies the physical response an emulator lacks.
It reads controller outputs and writes simulated inputs. A test spec decides whether the program behaved correctly.

For example, the MotorBench ladder owns `Motor.Sts.Running`.
Our model observes that bit and sets a separate `SIM_MotorFeedback` after a short delay.
It does not write the program's running bit, so it cannot manufacture a passing seal-in test.

## Write a model

Save this as `models/motor_feedback.py`:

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
`turn.deltaSeconds` is elapsed controller time in seconds; it is zero on the first tick.
`logicly.model.write` queues a batch of writes until the turn ends.

## Model a line

A line of conveyors, stops and sensors needs no kinematics of its own.
Describe it in a [layout](Plant-layouts), name the layout in the model's `layout`, and map each signal to a tag in its `wiring`.
The model's `self.line` then moves the items, writes what its sensors see and publishes a frame of the line each tick.
`fixtures/stacking/plant.py` in the repository is one: its own code only loads items and counts doubles.
See [Python model reference](Python-model-reference#lines) for the line's API.

## Scaffold a model from the mapping routine

Where the program copies its I/O to its own tags in one routine, such as `IOMap`, start the model from it.
Build the simulation project first, then:

```sh
logicly model init --out models/plant.py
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
From then on `logicly test validate` and every run hold the table to the routine, before anything is held, and name the tag and the bit of each disagreement.
A disagreement means the plant or the program's mapping is wrong: decide which, and correct that one.

## Declare

```sh
logicly project sim MotorBench --name MotorBenchSim --model models/motor_feedback.py
logicly target add echo 192.0.2.10 --via studio
```

Declare the model in the `harness` section of `logicly.yaml` at the workspace root, beside the project its specs resolve against:

```yaml
version: 1
harness:
  project: MotorBenchSim
  models:
    - models/motor_feedback.py
```

Load `MotorBenchSim` onto a compatible Echo controller and put it in Run mode.
Model paths are relative to the workspace root; list each file. Every run and sim hosts the harness's models, whichever target it is on.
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

## Run interactively

Start the model from the target's simulation panel, or:

```sh
logicly sim --target echo
```

Use live tag writes to operate the simulated machine.
A simulation permits operator writes, but excludes tests and other simulations on the controller.
It has no verdict and does not restore changed values on completion.

Ctrl+C stops a simulation started by this command.
A viewer-started simulation continues after you close the page; stop it in the simulation panel.
`logicly sim follow <id>` only follows output, so Ctrl+C there leaves the simulation running.

### Run a system interactively

For a [system of controllers](Files-and-configuration#a-system-of-controllers), bind each controller to its target:

```sh
logicly sim --target line=echo-line --target skid=echo-skid
```

- A controller you leave out runs on the registered target of its own name.
- One simulation holds every target, and the controllers run free on the wall clock.
- The models tick on each poll of the first controller and read every controller's tags.
- Each write goes to the target of the controller it names.
- All targets must be reached through one engine.
- The simulation shows on each target's simulation panel, which stops it. Start it with `logicly sim`: the panel's Start plays one target, which a system refuses.

## Use models in tests

Run a test against the emulator as usual. Do not name models inside the spec: the harness names them.
Each case gets fresh model instances.
Tests step Echo's controller time and wait for model writes before advancing again. A run whose target no engine can step that way is refused before anything is held.
In a simulation, which runs on the wall clock, a busy model can skip polls. The next tick's `deltaSeconds` includes that elapsed time and `skippedPolls` reports the count.

The fastest polling interval is 100 ms. A harness's models share the fastest requested interval and all tick on each delivered poll.
Exceptions, refused model writes and turns exceeding `tickDeadlineSeconds` end a case as `error`.
A hosted model fault also stops the remaining cases, even with fail-fast off; those cases are recorded as `not-run`.
Read model logs, rates and skipped polls in the result.

## Check a model offline

Run this script beside `motor_feedback.py` in `models`, or use the downloadable bench
script, which finds that file from the workspace root.

```python
import logicly
from motor_feedback import MotorFeedback

bench = logicly.bench.create(MotorFeedback(), initialValues={"Motor.Sts.Running": True})
logicly.bench.advance(bench, seconds=0.3)
assert logicly.bench.requireValue(bench, "SIM_MotorFeedback") is True
```

An offline bench runs Python model behavior against a tag table. It does not execute Logix ladder.

[Download the examples](Examples) · [Model and bench API](Python-model-reference) · [Simulation command](CLI-sim)
