# Python model and bench API

Use a `Model` for the process response missing from an emulator.
Use `bench()` to check that model offline against a tag table.
For the full workflow, see [Plant models](Plant-models).

## Model

A hosted file defines one subclass of `logicly.Model` with a `tick(self, turn)` method.

| Attribute or method | Default          | Meaning                                                                       |
| ------------------- | ---------------- | ----------------------------------------------------------------------------- |
| `watch`             | Must be supplied | Nonempty tuple/list of tag addresses to read                                  |
| `tags`              | `()`             | Tuple/list of model-owned `Tag` declarations for a derived simulation project |
| `interval`          | `None`           | Requested interval in seconds; defaults to the 0.1 s floor                    |
| `tick_deadline`     | `5.0`            | Maximum wall seconds for one hosted turn, including setup                     |
| `name`              | `None`           | Recorded model name; hosted files default to their filename without `.py`     |
| `setup(self, turn)` | Does nothing     | Called once before the first tick                                             |
| `tick(self, turn)`  | Required         | Called on each delivered poll                                                 |

Intervals below 0.1 s are clamped. Positive interval and deadline values are required.
Models sharing a target all tick on each shared poll at the fastest requested interval.
Use ordinary instance attributes for state; they reset with each fresh case instance.

## Tag

```python
logicly.Tag("SIM_MotorFeedback", "BOOL")
logicly.Tag("SIM_Levels", "REAL", dimensions=(4,))
```

`Tag(name, data_type, dimensions=())` is a model-owned controller declaration.
Names must be valid Logix tag names and unique within the model, ignoring case.
Dimensions are up to three positive extents, outermost first; an empty tuple means scalar.
`project sim --model` adds these declarations to the generated project.
`Tag` is distinct from `Tags`, the project declaration editor.

## Turn

The host supplies a `Turn` to setup and tick. Do not construct it in a hosted model.

| Member              | Meaning                                                          |
| ------------------- | ---------------------------------------------------------------- |
| `t`                 | Seconds since the case's first poll                              |
| `dt`                | Seconds since this model's last executed tick; zero on its first |
| `skipped`           | Polls skipped while a previous turn was still busy               |
| `readings`          | Mapping of watched addresses to `Reading`                        |
| `changed`           | Frozen set of readings changed since this model's previous tick  |
| `value(tag)`        | Current value only for `ok` quality; otherwise `None`            |
| `write(tag, value)` | Queue a BOOL, number or STRING write                             |
| `log(text)`         | Add text to the case/model log                                   |

Queued writes are sent after the turn returns.
Writing a tag twice preserves its first position in the batch and uses its last value.
An unreadable input should be handled explicitly; do not silently interpret `None` as a false process signal.

On wall-clock execution, the next `dt` spans skipped polls.
Echo test runs wait for each model turn and its writes before stepping onward.
A hosted exception, refused write or missed deadline causes a `ModelFault` and an `error` case.

## bench and Bench

`bench(model, tags=None, controller=None)` returns a `Bench`.
Pass a model instance, initial tag mapping and an optional `controller` callback.
It needs no daemon, engine or controller and does not execute project ladder.

```python
bench = logicly.bench(
    MotorFeedback(),
    tags={"Motor.Sts.Running": True},
)
bench.advance(0.3)
assert bench.value("SIM_MotorFeedback") is True
```

| Bench member               | Meaning                                                                                    |
| -------------------------- | ------------------------------------------------------------------------------------------ |
| `name`                     | Explicit model name or class name                                                          |
| `t`                        | Current simulated seconds                                                                  |
| `logs`                     | List of `(time, text)` log tuples                                                          |
| `writes`                   | Count of model turns that wrote at least one value                                         |
| `set(tags)`                | Put a mapping of values into the tag table                                                 |
| `value(tag)`               | Current table value, or `None` if missing                                                  |
| `advance(seconds)`         | Advance nonnegative time, executing every reached tick boundary                            |
| `run_until(done, timeout)` | Advance tick by tick until a no-argument predicate is true; otherwise raise `TimeoutError` |

The first tick is at time zero. `advance(0)` executes it.
Time is rounded to milliseconds. Tag matching ignores case and no polls are skipped.
A missing watched tag gives an error-quality reading.
After a model fault, later advances raise the same fault.
The offline bench runs in process; it does not enforce the hosted process's wall-time kill deadline.

## Controller callback

The optional callback receives a `Controller` before each model tick.
It can emulate a small controller response for a focused model check.

| Controller member | Meaning                                                         |
| ----------------- | --------------------------------------------------------------- |
| `t`, `dt`         | Current bench time and elapsed time since the previous callback |
| `value(tag)`      | Read the table                                                  |
| `set(tags)`       | Update the table                                                |

The controller callback sees the previous model turn's writes.
Then the model reads, ticks and updates the table for the next turn.
This sequence checks your Python model, not the actual Logix program.

[Download the offline bench example](Examples) · [Error reference](Python-errors)
