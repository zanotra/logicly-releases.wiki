# Python target API

Use `logicly.connect()` to access registered workspace targets through the daemon.
All times in this API are **seconds**, unlike CLI watch intervals in milliseconds.
Tag values are `bool | int | float | str`, also named `logicly.target.Value`.

## connect, Session and Workspace

```python
session = logicly.connect()
with session as workspace:
    print(session.url, workspace.name)
    target = workspace.target("echo")
    print(target.probe())
```

`connect(workspace=None)` returns a `Session`.
With no name, it selects the workspace containing the current directory.
It discovers the daemon through `LOGICLY_DAEMON` or the local daemon record and starts the CLI on PATH if needed.
A different daemon release is refused.

Entering the session yields a `Workspace`; leaving it releases remaining holds and closes remaining watches.
It never arms or disarms hardware and never restores tag values.

| Member                   | Meaning                                                                       |
| ------------------------ | ----------------------------------------------------------------------------- |
| `Session.url`            | Connected daemon URL, available after entering                                |
| `Workspace.name`         | Registered workspace name                                                     |
| `Workspace.target(name)` | `Target` handle; refuses an unregistered name without contacting a controller |

## Target

| Member                                                                            | Meaning                                                                           |
| --------------------------------------------------------------------------------- | --------------------------------------------------------------------------------- |
| `name`, `address`, `slot`, `via`                                                  | Target registration; `via` is `None` for local                                    |
| `probe()`                                                                         | Current `Probe`, never a cached classification                                    |
| `read(tags)`                                                                      | Map from requested addresses to `Reading` objects                                 |
| `write(values)`                                                                   | Sequential gated writes from an ordered mapping; returns `WriteReport` on success |
| `watch(tags, interval=0.1)`                                                       | A `Watch` iterator/context manager                                                |
| `hold(kind="run")`                                                                | A `Hold` context manager, taken when entered                                      |
| `expect(tag, *, within=None, holds=None, tolerance=None, poll=None, **condition)` | Wait for one condition; returns its settling `Reading`, or raises `Unmet`         |

Reads return per-tag `ok` or `error` quality rather than aborting the entire read for one bad tag.
Check quality before using a value.
Live program-tag addresses use `Program:MainProgram.StartPressed` in `read`, `write`, `watch` and `expect`.
That differs from the project-inspection reference `MainProgram:StartPressed`; YAML specs remain controller-scope only.

```python
with logicly.connect() as workspace:
    target = workspace.target("echo")
    reading = target.read(["Motor.Sts.Running"])["Motor.Sts.Running"]
    if reading.quality != "ok":
        raise RuntimeError(str(reading))
    print(reading.value)
```

### Write and expect

```python
with logicly.connect() as workspace:
    target = workspace.target("echo")
    with target.hold("run"):
        target.write({"Motor.Cmd.Start": False, "Motor.Cmd.Stop": True})
        target.expect("Motor.Sts.Running", eq=False, within=2.0)
```

This stops the example motor and leaves those command values in place.
The hold excludes other writers but grants no hardware permission.

Supply exactly one comparator: `eq`, `ne`, `gt`, `gte`, `lt` or `lte`.
Choose `within` or `holds`, never both. With neither, the default is `within=5.0`.
`poll` controls sampling; `tolerance` widens numeric equality for REAL/LREAL.
The Python `expect` interface takes a literal comparison value; YAML also supports live tag operands and multiple conditions.

A gate refusal prevents the entire write. A per-tag refusal can occur after other tags succeeded and raises `Refused` naming the failed tags.
`OutcomeUnknown` means a sent write was not confirmed. Read the affected tags before deciding to retry.

## Watches and frames

```python
with logicly.connect() as workspace:
    target = workspace.target("echo")
    with target.watch(["Motor.Sts.Running"], interval=0.2) as watch:
        for frame in watch:
            for tag in frame.changed:
                print(frame.readings[tag])
```

`Watch` yields a `Frame` for each delivered daemon batch.
Use its context manager or call `close()` when done.
Shared subscriptions poll at the fastest requested interval, no faster than 100 ms.
Frames are sampled readings, not atomic controller scans.

| Frame member | Meaning                                                               |
| ------------ | --------------------------------------------------------------------- |
| `readings`   | Map of every watched address to its latest `Reading`                  |
| `changed`    | Frozen set of addresses whose reading differs from the previous frame |
| `connection` | `online`, `stale`, `offline`, or `None` before reported               |
| `mode`       | Last reported controller mode, or `None`                              |
| `value(tag)` | Value only while its quality is `ok`; otherwise `None`                |

`Reading(tag, value, quality, reason=None)` carries one value:

| Quality  | Meaning                                                       |
| -------- | ------------------------------------------------------------- |
| `ok`     | Current successful read                                       |
| `stale`  | Last value retained after the connection stopped supplying it |
| `error`  | Failed read; `reason` explains it                             |
| `absent` | No reading received yet                                       |

`Reading.value` can retain a stale value. Use quality or `Frame.value()` when only a current value is acceptable.

## Holds

`target.hold("run")` excludes other writers.
`target.hold("sim")` permits interactive writes but excludes other runs and simulations.
The hold applies to writes through that target handle inside the block.

| Hold member | Meaning                                          |
| ----------- | ------------------------------------------------ |
| `kind`      | `run` or `sim`                                   |
| `id`        | Active hold identifier, or `None` before entry   |
| `since`     | Acquisition timestamp, or `None` before entry    |
| `lost`      | Reason the engine link ended the hold, or `None` |
| `release()` | Release explicitly; block exit also releases     |

Nested holds on the same target handle are refused.
A lost hold is not reacquired automatically. Later writes and expectations under it raise `HoldLost`.
Ctrl+C unwinds contexts. Reads and waits stop promptly; a write is answered before interruption is delivered.

## Identity, pairing and write reports

| Type          | Fields                                                                                  |
| ------------- | --------------------------------------------------------------------------------------- |
| `Identity`    | `vendor_id`, `device_type`, `product_code`, `serial_number`, `revision`, `product_name` |
| `Pairing`     | `status`, `paired_at`, `register`, `fix`                                                |
| `Probe`       | `target_class`, `identity`, `mode`, `status_word`, `pairing`                            |
| `Written`     | `tag`, `prev`, `value`                                                                  |
| `WriteReport` | `target_class`, `identity`, `gate`, `pairing`, `writes`, `audit`                        |

`target_class` is `emulator` or `hardware`; mode can also be `test`, `faulted` or `unknown`.
`gate` identifies `emulator`, interactive `arm` or standing `bench` permission.
`writes` is a tuple of `Written` records. `audit` names the hardware audit record when present.
Scripts do not create test verdicts or run journals.

[Live tags](Live-tags) · [Hardware writes](Hardware-writes) · [Errors](Python-errors)
