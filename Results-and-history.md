# Results and history

The **Tests** view's **History** lists current and completed tests, Studio verifications and downloads, newest first.
Fold the specs under the **Tests** title to give **History** the whole view.
A finished job's notification opens **History** on its record.
Open a test run, a tab of its project, for its cases, steps, observed values, models, timing and cleanup results.
A run whose records name no project, which another producer can write, has no tab: read it with `logicly test show`.
A step's tags open their tag tabs, which list the rungs that use them.
While a run goes on an Echo controller, **Light up its rungs** puts the tab online against its target, so the rungs it drives light up in the ladder.

## Understand a result

| Result         | Meaning                                                                                                                       | Test command exit      |
| -------------- | ----------------------------------------------------------------------------------------------------------------------------- | ---------------------- |
| `pass`         | Every sampled assertion passed                                                                                                | `0`                    |
| `fail`         | An assertion in `steps` failed                                                                                                | `1`                    |
| `setup-failed` | Preconditions or `require` did not establish a valid starting state                                                           | `2`                    |
| `error`        | The case could not execute, such as a refused write, unreadable tag or model fault                                            | `2`                    |
| `not-run`      | The case was not reached after cancellation, fail-fast or a model fault, or is an attended spec in a run not started attended | No independent verdict |

The run uses its worst result: `error`, then `setup-failed`, then `fail`, then `pass`, then `not-run`.
A failed step aborts that case; dependent steps are shown as skipped.
Fail-fast operates on cases, including later `each` combinations within one spec.
An operational error is not evidence that the ladder's behavior failed.

Check the report in this order:

1. **Project and target:** the intended program, controller identity and project hash.
2. **First non-passing step:** expected condition and actual readings.
3. **Timing:** poll interval, controller time and wall time.
4. **Models:** names, log, tick rate, skipped polls or faults.
5. **Cleanup:** restored tags or snapshot, clock restoration and run-end errors.

A validation refusal before reaching the target creates no run record.
A journal write failure is reported separately from a test that already happened.
In an attended run, each ask's step says who answered, what they answered and how long it waited.
A step the spec names shows its name beside its place, in the report and on the run's tab.

## Read and follow from a terminal

```sh
logicly test runs
logicly test show <run-id>
logicly test follow <run-id>
logicly test cancel <run-id>
```

Use a full ID or unique prefix for saved records.
Ctrl+C in `follow` stops following, not the run.
`cancel` acknowledges the request before cleanup completes; keep following until the run settles.
A cancel records the case in flight as `error`, cancelled, and later cases as `not-run`.
A cancel that lands before the first case, or between two, records the case it kept from starting as `error`, cancelled.

## Rerun and compare

Use **Re-run** on a run's tab for the same specs, target, fail-fast setting and attendance.
The new run reads files from disk again, so edits are included.
Use the failed-case action, or:

```sh
logicly test run --failed-from <run-id>
logicly test diff <before-id> <after-id>
```

Failed-case reruns select the previous non-passing cases and report cases that disappeared or cannot be recovered.
Comparison aligns cases and identifies regressions, improvements and added or removed cases.
`test diff` exits `1` if it finds a regression, otherwise `0`.
The viewer also provides run selection and comparison controls.

A spec's workspace-relative path is its identity in history.
Renaming or moving the file creates a new identity; parameter values distinguish cases of an `each` spec.

## Read all kinds of history

```sh
logicly history list --since 2d
logicly history list --kind run --verdict fail --verdict error
logicly history show <record-id>
```

History reads local workspace records without a running daemon.
Filter by kind, project, target, verdict or time using the [history options](CLI-history).
Simulation records have no project or verdict, so those filters exclude them.

Verification results name the engine, revisions, import warnings and tree hash.
The viewer marks a verdict stale after the tree changes.
Load records identify the last successful download. **Correlate** checks the current controller independently.

## Simulation history

Open the target's simulation panel for its current, latest and earlier simulations.
Or use:

```sh
logicly sim list
logicly sim follow <sim-id>
```

Completed simulations remain readable after daemon restarts within history limits.
Logs are bounded and state when frames were omitted.
They show model execution, not a test verdict.

## Check reports

A check report is the sections the checking layers wrote for one tree: each section has its own verdict, results, suppressions and coverage. [`logicly check`](Check-a-change) writes one.

```sh
logicly check
logicly history list --kind report
logicly history show <report-id> --json
logicly report merge validate.json test.json > report.json
```

The report's ID is its tree hash. The list shows its overall verdict, `pass`, `warn` or `fail`, under the workspace's profile. A later section for a layer replaces the earlier one, which is listed under it with the baseline and configuration it was computed from.
`report merge` merges report files of one tree, earliest first, and exits `1` naming both hashes when a file is of another tree. Reports of two checkouts of one commit merge, and a section that did not run never replaces one that ran.
Reports follow [report.schema.json](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/examples/schemas/report.schema.json).

## Keep evidence

Workspace journals rotate at 8 MiB and retain one previous file.
Copy reports and needed run artifacts elsewhere when you need longer retention.
Malformed journal lines are reported with their file and line number rather than silently skipped.
If the previous file cannot be read, `test runs`, `test show` and `history list` stop with exit `2` and name it.
The viewer's **History** and run tabs show what they could read, with a warning naming the file above it.
See [Files and configuration](Files-and-configuration) for the local paths.

[Test commands](CLI-test) · [History commands](CLI-history)
