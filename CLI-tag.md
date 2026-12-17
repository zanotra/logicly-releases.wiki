# tag

Declare project tags or list, read, write and watch live controller tags.

## Example

```sh
logicly tag declare SpeedSetpoint REAL --description "Requested speed" --dry-run
logicly tag list --target echo
logicly tag read Motor.Start Motor.Stop --target echo
logicly tag write Motor.Stop=1 --target echo
logicly tag watch LineRunning Motor.Start --snapshot --interval 200 --target echo
```

## What to know

`declare` edits project files only. It validates before saving. Repeat `--dim` for up to three array dimensions. `--dry-run` reports the proposed edit.

The other commands use the live target. `list --program` lists that program's tag table. Read and write atomic values, structure members, constant array elements, integer bits and STRING values. Live program tags use `Program:MainProgram.StartPressed`, unlike the project-reference form `MainProgram:StartPressed`. `read` also takes a whole structure or array and prints each value it holds by its own path, up to 10,000 in one read; `write` and `watch` refuse one.

Integer bits start at 0. A DINT has bits 0 to 31. Reading `Faults.32` on a DINT fails with `tag_unreadable`.

Write arguments use `Tag=value`. Quote the whole argument when text contains spaces. BOOL accepts `0`, `1`, `true` or `false`. A batch can partially succeed. Failed members are reported and the command exits `2`. Hardware writes require an arm.

If a value fails validation, the engine sends none of the batch. A timeout after sending
is `outcome_unknown` (exit `2`). The CLI still prints confirmed changes. When the engine
returns a report, `--json` includes each write in order, with `error.code` set to
`outcome_unknown` for each unconfirmed write, plus the gate and hardware audit path.
The controller may apply the write later. Read the affected tags before deciding whether to write again.

Under a [session](CLI-session) in lockstep on the target, the session sends your write itself at its next tick, with the clock still, and records it as a `set` from outside; the write answers as ever. A session that is starting, resetting or stopping refuses it, naming the session, as does one whose Reset or stop came before the write was sent, which says the write was not sent. Each exits `2`.

A REAL that holds NaN or an infinity reads and watches as `.nan`, `.inf` or `-.inf`, and as `{ "nonFinite": "nan" }`, `"inf"` or `"-inf"` under `--json`. `write` refuses `NaN` and `Infinity` as text; a [test spec](Test-spec-reference#nan-and-infinity) writes one.

`watch` prints changes after its first poll. Add `--snapshot` to print initial values. The default interval is 500 ms, with a 100 ms minimum. This does not edit the viewer's watch list. See [Live tags](Live-tags).

## tag

```text
logicly tag [OPTIONS] <COMMAND>
```

### Commands

| Name                      | Description                                                                                                               |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------- |
| [`declare`](#tag-declare) | Declare a tag in the project's tree, as a fragment of its own, through the project transform                              |
| [`list`](#tag-list)       | List what a target holds, with the shape each tag is in (the controller's word)                                           |
| [`read`](#tag-read)       | Read tags off a live target and print what they hold: a structure or an array as each of its members or elements, by path |
| [`write`](#tag-write)     | Set tags on a live target: emulators take writes, hardware has to be armed                                                |
| [`watch`](#tag-watch)     | Poll tags and print each change, with its time, until stopped                                                             |

## tag declare

```text
logicly tag declare [OPTIONS] <NAME> <TYPE>
```

Declare a tag in the project's tree, as a fragment of its own, through the project transform

### Arguments

| Name     | Description                                                                               |
| -------- | ----------------------------------------------------------------------------------------- |
| `<NAME>` | The tag's name: letters, digits and underscores, opening with a letter or an underscore   |
| `<TYPE>` | Its data type, as the project names it: BOOL, DINT, TIMER, a UDT or an add-on instruction |

### Options

| Name                   | Description                                                                                         |
| ---------------------- | --------------------------------------------------------------------------------------------------- |
| `--scope <SCOPE>`      | The scope to declare it in: controller, or one of the project's programs [default: controller]      |
| `--dim <N>`            | An extent of an array, outermost first; repeat for each, up to three (--dim 4 --dim 2 is DINT[4,2]) |
| `--description <TEXT>` | Its description                                                                                     |
| `--dry-run`            | Validate and name the file it would write, writing nothing                                          |
| `--project <PROJECT>`  | Which registered project's tree (default: the one implied)                                          |

## tag list

```text
logicly tag list [OPTIONS]
```

List what a target holds, with the shape each tag is in (the controller's word). A tag shown as DINT[7] is seven values: a read answers each, and a write or a watch takes one element: Tag[0]

### Options

| Name                  | Description                                           |
| --------------------- | ----------------------------------------------------- |
| `--target <TARGET>`   | Which registered target (default: the one registered) |
| `--program <PROGRAM>` | A program's own tags (default: the controller's own)  |

## tag read

```text
logicly tag read [OPTIONS] <TAGS>...
```

Read tags off a live target and print what they hold: a structure or an array as each of its members or elements, by path

### Arguments

| Name        | Description                                                                                    |
| ----------- | ---------------------------------------------------------------------------------------------- |
| `<TAGS>...` | Tags to read: atomics, member paths, array elements, bits, STRING, whole structures and arrays |

### Options

| Name                | Description                                           |
| ------------------- | ----------------------------------------------------- |
| `--target <TARGET>` | Which registered target (default: the one registered) |

## tag write

```text
logicly tag write [OPTIONS] <WRITES>...
```

Set tags on a live target: emulators take writes, hardware has to be armed

### Arguments

| Name          | Description                                                                                            |
| ------------- | ------------------------------------------------------------------------------------------------------ |
| `<WRITES>...` | What to set, as Tag=value: a BOOL takes 0, 1, true or false; everything after the first = is the value |

### Options

| Name                | Description                                           |
| ------------------- | ----------------------------------------------------- |
| `--target <TARGET>` | Which registered target (default: the one registered) |

## tag watch

```text
logicly tag watch [OPTIONS] <TAGS>...
```

Poll tags and print each change, with its time, until stopped

### Arguments

| Name        | Description                                                                             |
| ----------- | --------------------------------------------------------------------------------------- |
| `<TAGS>...` | Tags to watch, one value each: a member or an element, never a whole structure or array |

### Options

| Name                | Description                                                   |
| ------------------- | ------------------------------------------------------------- |
| `--target <TARGET>` | Which registered target (default: the one registered)         |
| `--interval <ms>`   | How long to pause between polls (default: 500, floor 100)     |
| `--snapshot`        | Print what each tag holds on the first poll, not only changes |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
