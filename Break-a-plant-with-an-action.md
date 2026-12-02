# Break a plant with an action

A test of a fault needs the fault: a motor's overload that trips, a finger that jams, air that is lost.
Give the plant model an action for it, then run it from a spec, from the Plant view or on the offline bench.
This page breaks the MotorBench motor. It builds on [Plant models](Plant-models) and [Run tests](Run-tests).

## 1. Declare the action

Add a `trip` action to the motor's model. Its feedback drops while the PLC still runs the motor:

```python
import logicly


class MotorFeedback(logicly.model.Model):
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
```

An action with parameters types each one, and can bound it:

```python
    @logicly.model.action(station=logicly.model.Range(1, 8))
    def jam(self, act, station: int):
        """Jam a station's finger out."""
        logicly.model.write(act, {f"SIM_JamOut.{station}": True})
```

The [model reference](Python-model-reference#actions) has every rule.

## 2. Check it on the bench

```python
bench = logicly.bench.create(MotorFeedback(), initialValues={"Motor.Sts.Running": True})
logicly.bench.advance(bench, 0)
logicly.bench.act(bench, "trip")
logicly.bench.advance(bench, 0.1)
assert logicly.bench.requireValue(bench, "SIM_MotorFeedback") is False
```

## 3. Run it from a spec

A `do` step runs the action between two controller scans:

```yaml
version: 2
description: A tripped overload drops the motor's feedback while it runs
preconditions:
  - set: { Motor.Cmd.Stop: 0, Motor.Cmd.Start: 1 }
  - expect: { SIM_MotorFeedback: 1 }
    within: 2s
steps:
  - do: trip
  - expect: { Motor.Sts.Running: 1, SIM_MotorFeedback: 0 }
```

Give an action's arguments with `with`, as `do: jam` and `with: { station: 4 }`. An `each` value works too.

```sh
logicly test validate tests/specs/motor-trip.yaml --project MotorBench
logicly test run tests/specs/motor-trip.yaml --project MotorBench --target echo
```

Validate refuses, at its line, an action no model declares and an argument that is missing, unknown, of the wrong type or out of its range.
It loads the models to know their actions, so it needs scripting.
[Run an action](Test-spec-reference#run-an-action) has the rules of the step.

## 4. Run it by hand

Start a sim of the target, then open the [Plant view](Plant-view#actions): each action is a button under its head.
Press **trip**. An action with a parameter asks for it first.

There is no CLI command for an action: an agent writes a `do` step, or uses the bench.

[Plant models](Plant-models) · [Test spec reference](Test-spec-reference#run-an-action) · [Plant view](Plant-view#actions)
