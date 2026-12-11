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

A path is one YAML spec, a directory searched recursively, or `-` for standard input. Directories run in alphabetical path order.

Reports, history and case names give a spec by its path from the workspace root with `/` on every platform, such as `tests/specs/tank-fill.yaml[n=2]`, so a run reads the same on Windows and Linux. A path typed with `\` is the same spec. A spec outside the workspace is named by its full path.

`run` checks the whole project and every spec before reaching the target. Findings here exit `2` because nothing ran. `--fail-fast` stops execution after the first non-passing case, including within an `each` spec. Unreached cases are recorded as `not-run`.

`--failed-from` reruns only non-passing cases. It rereads the current files and reports removed or unrecoverable cases.

A harness that declares a `start` starts every run from its start state, the snapshot `logicly harness start record` saved, and refuses the run before holding anything when that snapshot is not on the Echo box as it was saved, the target was loaded since it was recorded, or the reset fragment has changed since. `--from` starts from another saved Echo snapshot instead, and `--as-found` from whatever the controllers hold. The report's `Start` line says which. See [Start every run from a start state](Run-tests#start-every-run-from-a-start-state).

A harness's system of controllers binds each controller with `--target <controller>=<target>`, and each one left unbound runs on the registered target of its own name. See [Test a system of controllers](Run-tests#test-a-system-of-controllers).

`runs`, `show`, `diff` and `trace` read saved history, and need no daemon. IDs can be unique prefixes. `diff` exits `1` for regressions and `0` otherwise.

`trace` reads a case's trace: see [Read a case's trace](Results-and-history#read-a-cases-trace). It exits `2` where the trace cannot be read, saying why: not traced, let go, missing, damaged or of another format, or a `--tag` it did not read, naming those it did. A trace that is cut, stopped or never closed is read and exits `0`, saying so in its last line, in `ended` and in `cut`. A value in its `--json` is the value, or `{value, quality, reason}` where it did not read whole, or `{nonFinite}` for a REAL that is `nan`, `inf` or `-inf`. With `--json` it prints one object:

| Field                 | What                                                                                                   |
| --------------------- | ------------------------------------------------------------------------------------------------------ |
| `run`, `case`, `turn` | The case read                                                                                          |
| `verdict`             | Its verdict, or null where it has no record yet, `unrecorded` saying why                               |
| `passedOver`          | With no case named: each earlier case that did not pass, with no trace to read, as `{case, verdict}`   |
| `clock`               | `lockstep` or `wall`                                                                                   |
| `world`               | `{version, identity}` its worlds stepped under, `{said}` where its identity does not read, or null     |
| `traced`              | Every tag the trace read                                                                               |
| `tags`                | The tags asked with `--tag`                                                                            |
| `ticks`               | Ticks it held, those cut among them                                                                    |
| `firstMs`, `lastMs`   | Its first and last tick's time, or null with none                                                      |
| `fromMs`, `toMs`      | The span read; no `toMs` without `--to`                                                                |
| `cut`                 | `{fromMs, toMs, ticks}`: the middle let go, after `fromMs` and before `toMs`; or null                  |
| `ended`               | `{kind}`: `closed`, `stopped` (with `atMs` and `why`), `writing` or `unclosed` (with `lastMs`)         |
| `lines`               | Each `{tMs, values}`, `{tMs, step}` (the step's record), `{tMs, stepUnread}` or `{cut}`, in time order |
| `before`              | With `--before`: the earlier one's `lines`, span and `ended`, and its `case` or `segment`              |

Where every case recorded passed and none is named, it prints `{run, case: null, running, cases}` instead, `running` saying whether the run is still under way.

Ctrl+C during `run` cancels it and waits for cleanup. Ctrl+C during `follow` only stops following. `cancel` returns when cancellation is accepted, before cleanup finishes.

See [Run tests](Run-tests), [Test spec reference](Test-spec-reference) and [Results and history](Results-and-history).

## test

```text
logicly test [OPTIONS] <COMMAND>
```

### Commands

| Name       | Description                                                                                                                                                                                                                                                                                  |
| ---------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `validate` | Check specs offline: versions 1 and 2, base symbols against the project                                                                                                                                                                                                                      |
| `run`      | Run specs against a live target: pass 0, fail 1, setup-failed or error 2                                                                                                                                                                                                                     |
| `follow`   | Follow a run another client started, or read a finished one back, as test run prints it                                                                                                                                                                                                      |
| `runs`     | Every run recorded in this workspace, newest first (read from the journal)                                                                                                                                                                                                                   |
| `show`     | One run's report, rebuilt from what it recorded                                                                                                                                                                                                                                              |
| `diff`     | Two runs compared case by case, from the journal: regressions, fixes, new and gone cases, the first step where each changed case parted, where each case's world parted, before its steps or in them, and how long each run waited for them where that differed. 0 none regressed, 1 one did |
| `trace`    | A case's trace, read from its file: the named tags where any changed, every one's value on each line, the steps where they settled, and where its middle was let go                                                                                                                          |
| `cancel`   | Request cancellation of a daemon-owned run, including one another client started                                                                                                                                                                                                             |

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
