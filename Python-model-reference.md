# Python model and bench API

Use a `Model` for the process response missing from an emulator.
Use `logicly.bench.create()` to check that model offline against a tag table.
For the full workflow, see [Plant models](Plant-models).
See [Python automation](Python-automation#migrate-from-the-081-sdk) to migrate scripts written for 0.8.1.

## Model

A hosted file defines one subclass of `logicly.model.Model` with a `tick(self, turn)` method.

| Attribute or method   | Default          | Meaning                                                                             |
| --------------------- | ---------------- | ----------------------------------------------------------------------------------- |
| `watchTags`           | Must be supplied | Nonempty tuple/list of tag addresses to read                                        |
| `ownedTags`           | `()`             | Tuple/list of model-owned `TagDeclaration` records for a derived simulation project |
| `intervalSeconds`     | `None`           | Requested interval in seconds; defaults to the 0.1 s floor                          |
| `tickDeadlineSeconds` | `5.0`            | Maximum wall seconds for one hosted turn, including setup                           |
| `name`                | `None`           | Recorded model name; hosted files default to their filename without `.py`           |
| `setup(self, turn)`   | Does nothing     | Called once before the first tick                                                   |
| `tick(self, turn)`    | Required         | Called on each delivered poll                                                       |

Intervals below 0.1 s are clamped. Positive, finite interval and deadline values are required; booleans are refused.
Models sharing a target all tick on each shared poll at the fastest requested interval.
Use ordinary instance attributes for state; they reset with each fresh case instance.

In a harness of several [controllers](Files-and-configuration#a-system-of-controllers), every tag a model watches, writes or owns starts with its controller's name and `/`, such as `skid/FromLine.Word`.
A model whose tag is spelled otherwise is refused when its run's case starts, naming the model and the tag.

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
| `timeSeconds`  | Seconds since the case's first poll                              |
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
A hosted exception, refused write or missed deadline causes a `ModelFault` and an `error` case.

## create and Bench

`logicly.bench.create(model, initialValues=None, controller=None)` returns a `logicly.bench.Bench`.
Pass a model instance, initial tag mapping and an optional `controller` callback.
It needs no daemon, engine or controller and does not execute project ladder.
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

| `logicly.bench` function                     | Meaning                                                                                    |
| -------------------------------------------- | ------------------------------------------------------------------------------------------ |
| `setValues(bench, values)`                   | Put a mapping of values into the tag table                                                 |
| `reading(bench, tag)`                        | `Reading` with quality and reason, including when missing                                  |
| `value(bench, tag)`                          | Current table value, or `None` if unavailable                                              |
| `requireValue(bench, tag)`                   | Current table value, or `logicly.errors.ReadingUnavailable`                                |
| `advance(bench, seconds)`                    | Advance nonnegative time, executing every reached tick boundary                            |
| `runUntil(bench, condition, timeoutSeconds)` | Advance tick by tick until a no-argument predicate is true; otherwise raise `TimeoutError` |

The first tick is at time zero. `logicly.bench.advance(bench, 0)` executes it.
Advance and timeout durations must be finite, nonnegative numbers, not booleans.
Time is rounded to milliseconds. Tag matching ignores case and no polls are skipped.
A missing watched tag gives an error-quality reading.
After a model fault, later advances raise the same fault.
The offline bench runs in process; it does not enforce the hosted process's wall-time kill deadline.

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
