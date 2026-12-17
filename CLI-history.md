# history

Read saved test, verification, download, session and check-report history.

## Example

```sh
logicly history list --since 2d
logicly history list --kind run --verdict fail --verdict error
logicly history show <record-id>
logicly history show <report-id> --kind report
```

## What to know

History is local to the workspace and readable without a daemon. Use a complete ID or unique prefix. `--kind` disambiguates record types.

`--since` accepts a timestamp or a span such as `90m` or `2d`. Session records have no project or verdict, so those filters exclude them.

A check report's ID is its tree hash; the text list shows its first 12 characters and `--json` the whole hash. A report is assembled from its sections when it is read: a later section for a layer replaces the earlier one and the earlier one's baseline and configuration are listed under it. A report's list outcome is its overall verdict, `pass`, `warn` or `fail`, under the profile `logicly.yaml` names now; where `logicly.yaml` is refused it is `-`, and stderr says why. Project and target filters exclude reports. Journals keep a current file and one rotated file. Malformed records are reported. See [Results and history](Results-and-history).

## history

```text
logicly history [OPTIONS] <COMMAND>
```

### Commands

| Name                    | Description                                                        |
| ----------------------- | ------------------------------------------------------------------ |
| [`list`](#history-list) | List recorded history, newest first                                |
| [`show`](#history-show) | Read one recorded report by its id or a prefix only it starts with |

## history list

```text
logicly history list [OPTIONS]
```

List recorded history, newest first

### Options

| Name                  | Description                                                                                                                                                                                                                                                                         |
| --------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `--kind <KIND>`       | Only records of this kind [possible values: session, run, verification, load, report]                                                                                                                                                                                               |
| `--project <PROJECT>` | Only records of this project, however cased                                                                                                                                                                                                                                         |
| `--target <TARGET>`   | Only records on this target, however cased                                                                                                                                                                                                                                          |
| `--verdict <VERDICT>` | Only records that came out so: a run's worst verdict, a verification's, or a report's overall. Repeat it for any of several. A load reaches no verdict, so none is listed under one [possible values: pass, warn, fail, setup-failed, error, incomplete, not-run, verified, failed] |
| `--since <SINCE>`     | Only records from this time on: RFC 3339 or a date (2026-08-26), or a span back from now in whole s, m, h or d (90m, 2h, 3d)                                                                                                                                                        |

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

| Name            | Description                                                                                      |
| --------------- | ------------------------------------------------------------------------------------------------ |
| `--kind <KIND>` | Look only among records of this kind [possible values: session, run, verification, load, report] |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
