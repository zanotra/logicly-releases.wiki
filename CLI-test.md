# test

Validate specs, run them on a target, and inspect or compare results.

## Example

```sh
logicly test validate tests/specs
logicly test run tests/specs --target echo --project MotorBench
logicly test runs
logicly test show <run-id>
logicly test diff <before-id> <after-id>
logicly test run --failed-from <run-id>
logicly test trace <run-id> --tag Motor.Sts.Running --from 2s --to 5s
```

## What to know

- **Paths:** Pass one YAML spec, a directory (searched recursively in alphabetical path order), or `-` for stdin. Case names normalize paths with `/` on all platforms (`tests/specs/tank-fill.yaml[n=2]`).
- **Running (`run`, `follow`, `cancel`):** `run` validates the project and every spec before touching a target (findings exit `2`). `--fail-fast` stops on the first non-passing case (marking remaining cases `not-run`). `--failed-from` re-reads current files and reruns only non-passing cases. A harness with `start` starts from its recorded snapshot unless `--from` or `--as-found` is passed; see [Start every run from a start state](Run-tests#start-every-run-from-a-start-state). Multi-controller harnesses use `--target <controller>=<target>`.
- **Interrupts:** Ctrl+C during `run` cancels and waits for cleanup; Ctrl+C during `follow` only detaches. `cancel` returns once accepted, before cleanup finishes.
- **Offline history (`runs`, `show`, `diff`, `trace`):** Read saved history with no daemon; IDs accept unique prefixes. `diff` exits `1` on regressions, `0` otherwise.

### Trace JSON

`trace` exits `2` when a trace cannot be read (missing, damaged, or missing a requested `--tag`) and `0` even for cut, stopped, or unclosed traces (reporting that in `ended` and `cut`). Values appear directly, as `{value, quality, reason}` on read issues, as `{integer}` with decimal text at or beyond ±2^53 for integer tags, or as `{nonFinite}` (`nan`, `inf`, `-inf`). If all cases passed and no case is named, `--json` returns `{run, case: null, running, cases}`. Otherwise:

| Field                 | What                                                                                                                                         |
| --------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- |
| `run`, `case`, `turn` | The case read                                                                                                                                |
| `verdict`             | Its verdict, or `null` when unrecorded (`unrecorded` explains why)                                                                           |
| `passedOver`          | When no case is named: earlier non-passing cases lacking a trace (`{case, verdict}`)                                                         |
| `clock`               | `lockstep` or `wall`                                                                                                                         |
| `world`               | `{version, identity}`, `{said}` if unreadable, or `null`                                                                                     |
| `traced`              | Every tag recorded by the trace                                                                                                              |
| `tags`                | Tags requested via `--tag`                                                                                                                   |
| `ticks`               | Total ticks captured (including trimmed ticks)                                                                                               |
| `firstMs`, `lastMs`   | First and last tick timestamps, or `null`                                                                                                    |
| `fromMs`, `toMs`      | Requested span (`toMs` omitted without `--to`)                                                                                               |
| `cut`                 | `{fromMs, toMs, ticks}` trimmed from the middle, or `null`                                                                                   |
| `ended`               | `{kind}`: `closed`, `stopped` (`atMs`, `why`), `writing`, or `unclosed` (`lastMs`)                                                           |
| `lines`               | Time-ordered `{tMs, values}`, `{tMs, step}`, `{tMs, stepUnread}`, or `{cut}` entries                                                         |
| `before`              | With `--before`: the preceding case in the same run (or preceding segment in the same session): `lines`, span, `ended`, and `case`/`segment` |

See [Run tests](Run-tests), [Test spec reference](Test-spec-reference), and [Results and history](Results-and-history).

## test

```text
logicly test [OPTIONS] <COMMAND>
```

### Commands

| Name                         | Description                                                                             |
| ---------------------------- | --------------------------------------------------------------------------------------- |
| [`validate`](#test-validate) | Check specs offline: versions 1 and 2, base symbols against the project                 |
| [`run`](#test-run)           | Run specs against a live target: pass 0, fail 1, setup-failed or error 2                |
| [`follow`](#test-follow)     | Follow a run another client started, or read a finished one back, as test run prints it |
| [`runs`](#test-runs)         | Every run recorded in this workspace, newest first (read from the journal)              |
| [`show`](#test-show)         | One run's report, rebuilt from what it recorded                                         |
| [`diff`](#test-diff)         | Two runs compared case by case, from the journal                                        |
| [`trace`](#test-trace)       | A case's trace, read from its file                                                      |
| [`cancel`](#test-cancel)     | Request cancellation of a daemon-owned run, including one another client started        |

## test validate

```text
logicly test validate [OPTIONS] <PATH>
```

Check specs offline: versions 1 and 2, base symbols against the project

### Arguments

| Name     | Description                                              |
| -------- | -------------------------------------------------------- |
| `<PATH>` | A spec file, a directory of specs, or - for one on stdin |

### Options

| Name                  | Description                                                                                                                      |
| --------------------- | -------------------------------------------------------------------------------------------------------------------------------- |
| `--project <PROJECT>` | Which registered project to resolve tags against (default: the harness's project or system of controllers, else the one implied) |

## test run

```text
logicly test run [OPTIONS] [PATH]
```

Run specs against a live target: pass 0, fail 1, setup-failed or error 2

### Arguments

| Name     | Description                                                                                                         |
| -------- | ------------------------------------------------------------------------------------------------------------------- |
| `[PATH]` | The spec to run: a file, a directory of specs, or - for one piped unsaved. The target binds here, never in the spec |

### Options

| Name                             | Description                                                                                                                                                                                                                                                                                                           |
| -------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `--failed-from <RUN>`            | Run again the cases of this run that did not pass, by its id or a prefix only it starts with, each spec read afresh from the tree                                                                                                                                                                                     |
| `--target <[CONTROLLER=]TARGET>` | Which registered target to run against (default: the one registered, or with --failed-from the one that run used). For a harness's system of controllers, CONTROLLER=TARGET once for each controller bound (default: the registered target of the controller's own name, or with --failed-from the one that run used) |
| `--project <PROJECT>`            | Which registered project the spec belongs to (default: with --failed-from the one that run named, else the harness's, else the one implied)                                                                                                                                                                           |
| `--fail-fast`                    | Stop after the first non-passing case, including an `each` combination; record unreached cases as `not-run`                                                                                                                                                                                                           |
| `--from <[CONTROLLER=]SNAPSHOT>` | Start from this snapshot of the target's Echo controller, which every case restores at its end, instead of one the run takes. For a system, CONTROLLER=SNAPSHOT once for each controller started from one                                                                                                             |
| `--attended`                     | Run the attended specs too, each ask waiting for a person to answer it here or from the viewer. Without it they are left out, recorded not run                                                                                                                                                                        |
| `--plant`                        | Say each model's plant as the Plant view would draw it, on stderr: for each tick, a row for each model with its items, the parts that moved, those its model says jammed and how many items fell, then a row of the tags the tick carries for its lamps, pairs and wires                                              |
| `--as-found`                     | Start from whatever the controllers hold, not from the start state the harness declares                                                                                                                                                                                                                               |
| `--trace <TAG>`                  | Have each case's trace read this tag too, as a spec names it, beside the harness's trace.tags; once for each tag                                                                                                                                                                                                      |

## test follow

```text
logicly test follow [OPTIONS] <RUN>
```

Follow a run another client started, or read a finished one back, as test run prints it

### Arguments

| Name    | Description                                             |
| ------- | ------------------------------------------------------- |
| `<RUN>` | Run id or a prefix that names one run in this workspace |

### Options

| Name      | Description                                                                                                                                                                                                                                                              |
| --------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `--plant` | Say each model's plant as the Plant view would draw it, on stderr: for each tick, a row for each model with its items, the parts that moved, those its model says jammed and how many items fell, then a row of the tags the tick carries for its lamps, pairs and wires |

## test runs

```text
logicly test runs [OPTIONS]
```

Every run recorded in this workspace, newest first (read from the journal)

## test show

```text
logicly test show [OPTIONS] <RUN>
```

One run's report, rebuilt from what it recorded

### Arguments

| Name    | Description                                              |
| ------- | -------------------------------------------------------- |
| `<RUN>` | The run id, or any prefix of one that names a single run |

## test diff

```text
logicly test diff [OPTIONS] <BEFORE> <AFTER>
```

Two runs compared case by case, from the journal: regressions, fixes, new and gone cases, the first step where each changed case parted, where each case's world parted, before its steps or in them, and how long each run waited for them where that differed. 0 none regressed, 1 one did

### Arguments

| Name       | Description                                                           |
| ---------- | --------------------------------------------------------------------- |
| `<BEFORE>` | The earlier run: its id, or any prefix of one that names a single run |
| `<AFTER>`  | The later run, named the same way                                     |

## test trace

```text
logicly test trace [OPTIONS] <RUN> [CASE]
```

A case's trace, read from its file: the named tags where any changed, every one's value on each line, the steps where they settled, and where its middle was let go

### Arguments

| Name     | Description                                                                                                                                                                                                                   |
| -------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `<RUN>`  | The run id, or any prefix of one that names a single run                                                                                                                                                                      |
| `[CASE]` | The case, as the run names it or by its turn in the run from 1. Where none is named, the run's first case that did not pass and has a trace; else the case under way, or the one its daemon ended in, which has no record yet |

### Options

| Name                  | Description                                                                                                                      |
| --------------------- | -------------------------------------------------------------------------------------------------------------------------------- |
| `--tag <TAG>`         | A tag to read, repeated for each; as the trace names it, in any letter case. Without one, the tags the trace holds and its steps |
| `--from <DURATION>`   | Case time to read from, as a spec writes a duration (500ms, 2s)                                                                  |
| `--to <DURATION>`     | Case time to read to                                                                                                             |
| `--before <DURATION>` | Read the case before's last span of this length first, as the controllers came into this case                                    |

## test cancel

```text
logicly test cancel [OPTIONS] <RUN>
```

Request cancellation of a daemon-owned run, including one another client started

### Arguments

| Name    | Description                                             |
| ------- | ------------------------------------------------------- |
| `<RUN>` | Run id or a prefix that names one run in this workspace |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
