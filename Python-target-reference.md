# Python target API

Use `logicly.workspace.connect()` to access registered workspace targets through the daemon.
Target operations and result types live in `logicly.target`; errors live in `logicly.errors`.
All times in this API are **seconds**, unlike CLI watch intervals in milliseconds.
Tag values are `bool | int | float | str`, also named `logicly.target.Value`.

## connect and Workspace

```python
import logicly

with logicly.workspace.connect() as workspace:
    print(workspace.url, workspace.name)
    target = logicly.workspace.getTarget(workspace, "echo")
    print(logicly.target.probe(target))
```

`logicly.workspace.connect(workspace=None)` returns a `Workspace` context manager.
With no name, it selects the workspace containing the current directory; in a git worktree of a workspace's repository, that is the worktree's [checkout](Workspaces-and-projects#work-in-a-git-worktree).
A name may be a checkout's, such as `plant@fix-valve`.
It discovers the daemon through `LOGICLY_DAEMON` or the local daemon record and starts the CLI on PATH if needed.
A different daemon release is refused.

Entering the context yields that same `Workspace`; leaving it releases remaining holds and closes remaining watches.
All target operations require the workspace to remain open. Cleanup attempts every owned resource;
failures are retained in an exception group together with any original body failure.
It never arms or disarms hardware and never restores tag values.

| Member                                         | Meaning                                                                       |
| ---------------------------------------------- | ----------------------------------------------------------------------------- |
| `Workspace.url`                                | Connected daemon URL, available after entering                                |
| `Workspace.name`                               | Registered workspace name                                                     |
| `logicly.workspace.getTarget(workspace, name)` | `Target` handle; refuses an unregistered name without contacting a controller |

## Target

| Target field or `logicly.target` function                                                                                           | Meaning                                                                                                          |
| ----------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| `name`, `address`, `slot`, `via`                                                                                                    | Target registration; `via` lists its engine agents in order, empty for local                                     |
| `probe(target)`                                                                                                                     | Current `ProbeResult`, never a cached classification                                                             |
| `read(target, tags)`                                                                                                                | Map from each address read to its `Reading`; a whole structure or array maps each value it holds by its own path |
| `write(target, values)`                                                                                                             | Sequential gated writes from an ordered mapping; returns `WriteReport` on success                                |
| `watch(target, tags, intervalSeconds=0.1)`                                                                                          | A `Watch` iterator/context manager                                                                               |
| `hold(target, kind="run")`                                                                                                          | A `Hold` context manager, taken when entered                                                                     |
| `expect(target, tag, *, eq, ne, gt, gte, lt, lte, withinSeconds=None, holdsSeconds=None, tolerance=None, pollIntervalSeconds=None)` | Supply exactly one comparator; returns its settling `Reading`, or raises `ExpectationFailed`                     |

Reads return per-tag `ok` or `error` quality rather than aborting the entire read for one bad tag.
`read(target, ["Motor"])` of a structure answers `Motor.Speed`, `Motor.Cmd.Start` and its other members, never `Motor`; `write`, `watch` and `expect` take one value.
Check quality before using a value.
Live program-tag addresses use `Program:MainProgram.StartPressed` in `read`, `write`, `watch` and `expect`.
That differs from the project-inspection reference `MainProgram:StartPressed`; YAML specs remain controller-scope only.

```python
import logicly

with logicly.workspace.connect() as workspace:
    target = logicly.workspace.getTarget(workspace, "echo")
    reading = logicly.target.read(target, ["Motor.Sts.Running"])["Motor.Sts.Running"]
    if reading.quality != "ok":
        raise RuntimeError(str(reading))
    print(reading.value)
```

### Write and expect

```python
import logicly

with logicly.workspace.connect() as workspace:
    target = logicly.workspace.getTarget(workspace, "echo")
    with logicly.target.hold(target, "run"):
        logicly.target.write(target, {"Motor.Cmd.Start": False, "Motor.Cmd.Stop": True})
        logicly.target.expect(target, "Motor.Sts.Running", eq=False, withinSeconds=2.0)
```

This stops the example motor and leaves those command values in place.
The hold excludes other writers but grants no hardware permission.

Supply exactly one comparator: `eq`, `ne`, `gt`, `gte`, `lt` or `lte`.
Choose `withinSeconds` or `holdsSeconds`, never both. With neither, the default is `withinSeconds=5.0`.
`pollIntervalSeconds` controls sampling (default 0.1 s); `tolerance` widens numeric equality for REAL/LREAL.
All durations must be finite numbers, not booleans. Windows allow zero; polling must be positive.
The Python `expect` interface takes a literal comparison value; YAML also supports live tag operands and multiple conditions.

A gate refusal prevents the entire write and raises `Refused`. A confirmed batch with failed tags raises
`WriteFailed`, retaining every success and failure in `error.report.writes` in native order.
Its `code` is the first failure code; it is not a `Refused` and does not imply rollback or an atomic batch.
A sent write without confirmation raises `OutcomeUnknown`. On a controller timeout,
`error.report` holds the whole `WriteReport` and `error.tags` names only the unconfirmed writes.
If no report came back, `error.report` is `None` and `error.tags` names every requested tag.
The controller may still apply a write. Read the affected tags before deciding to retry.

## Watches and frames

```python
import logicly

with logicly.workspace.connect() as workspace:
    target = logicly.workspace.getTarget(workspace, "echo")
    with logicly.target.watch(target, ["Motor.Sts.Running"], intervalSeconds=0.2) as watch:
        for frame in watch:
            for tag in frame.changedTags:
                print(frame.readings[tag])
```

`Watch` yields a `WatchFrame` for each delivered daemon batch.
Use its context manager or call `logicly.target.closeWatch(watch)` when done; closure is idempotent.
An ended daemon stream raises `DaemonUnavailable`. A closed watch ends iteration; using it after
workspace closure raises `Refused` with code `finished`. Returned frames remain readable.
Shared subscriptions poll at the fastest requested interval, no faster than 100 ms.
Frames are sampled readings, not atomic controller scans.

| WatchFrame field  | Meaning                                                               |
| ----------------- | --------------------------------------------------------------------- |
| `readings`        | Map of every watched address to its latest `Reading`                  |
| `changedTags`     | Frozen set of addresses whose reading differs from the previous frame |
| `connectionState` | `online`, `stale`, `offline`, or `None` before reported               |
| `mode`            | Last reported controller mode, or `None`                              |

| `logicly.target` function  | Result                                                              |
| -------------------------- | ------------------------------------------------------------------- |
| `reading(frame, tag)`      | `Reading`, with `absent` quality if missing                         |
| `value(frame, tag)`        | Value only while its quality is `ok`; otherwise `None`              |
| `requireValue(frame, tag)` | Current value, or `ReadingUnavailable` with tag, quality and reason |

`Reading(tag, value, quality, reason=None)` carries one value:

| Quality  | Meaning                                                       |
| -------- | ------------------------------------------------------------- |
| `ok`     | Current successful read                                       |
| `stale`  | Last value retained after the connection stopped supplying it |
| `error`  | Failed read; `reason` explains it                             |
| `absent` | No reading received yet                                       |

`Reading.value` can retain a stale value. Use quality or `logicly.target.requireValue(frame, tag)` when only a current value is acceptable.

## Holds

`logicly.target.hold(target, "run")` excludes other writers.
`logicly.target.hold(target, "session")` permits interactive writes but excludes runs and other sessions.
The hold applies to writes through that target handle inside the block.

| Hold member  | Meaning                                          |
| ------------ | ------------------------------------------------ |
| `kind`       | `run` or `session`                               |
| `id`         | Active hold identifier, or `None` before entry   |
| `since`      | Acquisition timestamp, or `None` before entry    |
| `lostReason` | Reason the engine link ended the hold, or `None` |

`logicly.target.releaseHold(hold)` releases explicitly and is idempotent; block exit also releases.
A failed release stays owned for workspace cleanup.

Nested holds on the same target handle are refused.
A lost hold is not reacquired automatically. Later writes and expectations under it raise `HoldLost`.
Ctrl+C unwinds contexts. Reads and waits stop promptly; a write is answered before interruption is delivered.
A failed or mixed confirmed write is retained as the `KeyboardInterrupt` cause; only a fully
successful batch receives a note that it landed.

## Identity, pairing and write reports

| Type                 | Fields                                                                             |
| -------------------- | ---------------------------------------------------------------------------------- |
| `ControllerIdentity` | `vendorId`, `deviceType`, `productCode`, `serialNumber`, `revision`, `productName` |
| `TargetPairing`      | `status`, `pairedAt`, `register`, `fix`                                            |
| `ProbeResult`        | `targetClass`, `identity`, `mode`, `statusWord`, `pairing`                         |
| `TagWrite`           | `tag`, `dataType`, `previousValue`, `value`                                        |
| `TagWriteFailure`    | `tag`, `dataType`, `previousValue`, `code`, `reason`                               |
| `WriteReport`        | `targetClass`, `identity`, `gate`, `pairing`, `writes`, `audit`                    |

`targetClass` is `emulator` or `hardware`; mode can also be `test`, `faulted` or `unknown`.
`gate` identifies `emulator`, interactive `arm` or standing `bench` permission.
`writes` is a tuple of `TagWrite` or `TagWriteFailure` records. `audit` names the hardware audit record when present.
Scripts do not create test verdicts or run journals.

[Live tags](Live-tags) · [Hardware writes](Hardware-writes) · [Errors](Python-errors)
