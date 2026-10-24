# history

Read saved test, verification, download and simulation history.

## Example

```sh
logicly history list --since 2d
logicly history list --kind run --verdict fail --verdict error
logicly history show <record-id>
```

## What to know

History is local to the workspace and readable without a daemon. Use a complete ID or unique prefix. `--kind` disambiguates record types.

`--since` accepts a timestamp or a span such as `90m` or `2d`. Simulation records have no project or verdict, so those filters exclude them. Journals keep a current file and one rotated file. Malformed records are reported. See [Results and history](Results-and-history).

## history

```text
logicly history [OPTIONS] <COMMAND>
```

### Commands

| Name   | Description                                                        |
| ------ | ------------------------------------------------------------------ |
| `list` | List recorded history, newest first                                |
| `show` | Read one recorded report by its id or a prefix only it starts with |

## history list

```text
logicly history list [OPTIONS]
```

List recorded history, newest first

### Options

| Name                  | Description                                                                                                                                                                                                                                  |
| --------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `--kind <KIND>`       | Only records of this kind [possible values: sim, run, verification, load]                                                                                                                                                                    |
| `--project <PROJECT>` | Only records of this project, however cased                                                                                                                                                                                                  |
| `--target <TARGET>`   | Only records on this target, however cased                                                                                                                                                                                                   |
| `--verdict <VERDICT>` | Only records that came out so: a run's worst verdict or a verification's. Repeat it for any of several. A load reaches no verdict, so none is listed under one [possible values: pass, fail, setup-failed, error, not-run, verified, failed] |
| `--since <SINCE>`     | Only records from this time on: RFC 3339 or a date (2026-08-26), or a span back from now in whole s, m, h or d (90m, 2h, 3d)                                                                                                                 |

## history show

```text
logicly history show [OPTIONS] <ID>
```

Read one recorded report by its id or a prefix only it starts with

### Arguments

| Name   | Description                        |
| ------ | ---------------------------------- |
| `<ID>` | The record's id, or a prefix of it |

### Options

| Name            | Description                                                                          |
| --------------- | ------------------------------------------------------------------------------------ |
| `--kind <KIND>` | Look only among records of this kind [possible values: sim, run, verification, load] |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
