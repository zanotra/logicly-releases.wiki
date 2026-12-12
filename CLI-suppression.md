# suppression

The workspace's suppressions: reasoned decisions that a kind of finding does not count at a place in one project.

## Example

```sh
logicly suppression add rules.latch-without-unlatch --tag Motor --reason "the drive clears the stop"
logicly suppression list --project Conveyor
logicly suppression remove rules.latch-without-unlatch --tag Motor
```

## What to know

A suppression is kept in [`.logicly/suppressions.json`](Files-and-configuration#suppressions), which you commit. It names its project, a kind (`rules.<rule>` or `validate.<rule>`), where it holds (`--tag`, `--routine`, or neither for anywhere in the project), a reason, and optionally `--until`, the last day it holds. `--project` names the project; without it, `add` and `remove` take the one the working directory is in, or the workspace's only one. A validation error is never suppressed, and a rung is suppressed in its own comment instead: see [Suppress a result](Check-a-change#suppress-a-result).

`add` refuses a kind already suppressed at that place, naming its reason, and a project made from another, which follows that one's suppressions. `remove` takes out the suppression of a kind at a place, whatever its reason.

`list` reads the file. A suppression naming a project the repository no longer registers, as a rename leaves, holds nowhere: `list` marks it `(not registered)`, and `remove --project <old name>` takes it out. `add` and `remove` go through the daemon, which they start where none runs, so the viewer's **Allow** and an agent at the command line never write the file over each other.

## suppression

```text
logicly suppression [OPTIONS] <COMMAND>
```

### Commands

| Name                            | Description                                                                                             |
| ------------------------------- | ------------------------------------------------------------------------------------------------------- |
| [`list`](#suppression-list)     | Each suppression the workspace holds, or one project's                                                  |
| [`add`](#suppression-add)       | Have a check let a kind of finding stand at a place: on a tag, in a routine, or anywhere in the project |
| [`remove`](#suppression-remove) | Take out the suppression of a kind at a place, so a check holds the project to it again                 |

## suppression list

```text
logicly suppression list [OPTIONS]
```

Each suppression the workspace holds, or one project's

### Options

| Name                  | Description                                                       |
| --------------------- | ----------------------------------------------------------------- |
| `--project <PROJECT>` | The project whose suppressions to list (default: every project's) |

## suppression add

```text
logicly suppression add [OPTIONS] --reason <REASON> <KIND>
```

Have a check let a kind of finding stand at a place: on a tag, in a routine, or anywhere in the project

### Arguments

| Name     | Description                                                      |
| -------- | ---------------------------------------------------------------- |
| `<KIND>` | The kind of finding: rules.&lt;rule&gt; or validate.&lt;rule&gt; |

### Options

| Name                  | Description                                                                                                                                                   |
| --------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `--project <PROJECT>` | The project it holds in (default: the one the working directory is in, or the workspace's only one)                                                           |
| `--tag <TAG>`         | The tag it holds on                                                                                                                                           |
| `--routine <ROUTINE>` | The routine it holds in, &lt;Program&gt;/&lt;Routine&gt; or AOI:&lt;AOI&gt;/&lt;Routine&gt; (with neither a tag nor a routine, it holds in the whole project) |
| `--reason <REASON>`   | Why the finding stands here: what a reviewer reads beside it                                                                                                  |
| `--until <UNTIL>`     | The last day it holds, YYYY-MM-DD; after it, the check says so                                                                                                |

## suppression remove

```text
logicly suppression remove [OPTIONS] <KIND>
```

Take out the suppression of a kind at a place, so a check holds the project to it again

### Arguments

| Name     | Description                                                      |
| -------- | ---------------------------------------------------------------- |
| `<KIND>` | The kind of finding: rules.&lt;rule&gt; or validate.&lt;rule&gt; |

### Options

| Name                  | Description                                                                                                                                                   |
| --------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `--project <PROJECT>` | The project it holds in (default: the one the working directory is in, or the workspace's only one)                                                           |
| `--tag <TAG>`         | The tag it holds on                                                                                                                                           |
| `--routine <ROUTINE>` | The routine it holds in, &lt;Program&gt;/&lt;Routine&gt; or AOI:&lt;AOI&gt;/&lt;Routine&gt; (with neither a tag nor a routine, it holds in the whole project) |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
