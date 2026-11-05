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

## Prepare and declare

```sh
logicly scripting prepare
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
