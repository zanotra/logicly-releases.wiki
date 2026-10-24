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


class MotorFeedback(logicly.Model):
    watch = ("Motor.Sts.Running",)
    tags = (logicly.Tag("SIM_MotorFeedback", "BOOL"),)
    interval = 0.1

    def setup(self, turn):
        self.running_for = 0.0

    def tick(self, turn):
        running = turn.value("Motor.Sts.Running")
        if running is None:
            raise RuntimeError("Motor.Sts.Running has no current value")
        self.running_for = self.running_for + turn.dt if running else 0.0
        turn.write("SIM_MotorFeedback", self.running_for >= 0.2)
```

Each file defines one `logicly.Model` subclass.
`setup` runs once before the first tick. `tick` runs on each delivered poll.
`turn.dt` is elapsed controller time in seconds; it is zero on the first tick.
`turn.write` queues a write until the turn ends.

## Prepare and register

```sh
logicly python prepare
logicly project sim MotorBench --name MotorBenchSim --model tests/models/motor_feedback.py
logicly target add echo 192.0.2.10 --via studio --model tests/models/motor_feedback.py
```

Load `MotorBenchSim` onto a compatible Echo controller and put it in Run mode.
Model paths are relative to the workspace root. Repeat `--model` for several files.
Models are refused on hardware-class targets.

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

## Use models in tests

Run a test against the modelled target as usual. Do not name models inside the spec.
Each case gets fresh model instances.
On Echo, tests step controller time and wait for model writes before advancing again.
On wall-clock targets, a busy model can skip polls. The next tick's `dt` includes that elapsed time and `skipped` reports the count.

The fastest polling interval is 100 ms. Models on one target share the fastest requested interval and all tick on each delivered poll.
Exceptions, refused model writes and turns exceeding `tick_deadline` end a case as `error`.
A hosted model fault also stops the remaining cases, even with fail-fast off; those cases are recorded as `not-run`.
Read model logs, rates and skipped polls in the result.

## Check a model offline

```python
import logicly
from motor_feedback import MotorFeedback

bench = logicly.bench(MotorFeedback(), tags={"Motor.Sts.Running": True})
bench.advance(0.3)
assert bench.value("SIM_MotorFeedback") is True
```

An offline bench runs Python model behavior against a tag table. It does not execute Logix ladder.

[Download the examples](Examples) · [Model and bench API](Python-model-reference) · [Simulation command](CLI-sim)
