# pin

Save project references and notes for yourself or an AI agent.

## Example

```sh
logicly pin add MainProgram/Main:0 --note "Explain how Stop breaks the seal-in."
logicly pin add Motor.Stop --tag
logicly pin list
logicly pin note <pin-id> "Check the stop condition."
logicly pin remove <pin-id>
logicly pin clear
```

## What to know

Pins and notes appear in the Inspector and `.logicly/context.md`. Use `list` to find an ID. An empty note clears it. Program tags use `Program:Tag`.

Historical rung pins include a commit, such as `MainProgram/Main:0@<commit>`. A historical rung that is still unchanged is refused in favor of its current reference. See [Work with an AI agent](AI-agent).

## pin

```text
logicly pin [OPTIONS] <COMMAND>
```

### Commands

| Name                    | Description                                                              |
| ----------------------- | ------------------------------------------------------------------------ |
| [`list`](#pin-list)     | List the pins in this workspace                                          |
| [`add`](#pin-add)       | Pin a rung, element, tag, or a rung of a commit from a routine's changes |
| [`note`](#pin-note)     | Change a pin note                                                        |
| [`remove`](#pin-remove) | Remove one pin                                                           |
| [`clear`](#pin-clear)   | Remove every pin in this workspace                                       |

## pin list

```text
logicly pin list [OPTIONS]
```

List the pins in this workspace

## pin add

```text
logicly pin add [OPTIONS] <REF>
```

Pin a rung, element, tag, or a rung of a commit from a routine's changes

### Arguments

| Name    | Description                                                                                                                                                        |
| ------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `<REF>` | A rung or element ref, a rung of a commit (&lt;Program&gt;/&lt;Routine&gt;:&lt;rung&gt;@&lt;commit&gt;) for one removed or changed since, or a tag name with --tag |

### Options

| Name                  | Description                          |
| --------------------- | ------------------------------------ |
| `--tag`               | Interpret the ref as a tag name      |
| `--project <PROJECT>` | Which registered project to pin from |
| `--note <NOTE>`       | A note for the agent                 |

## pin note

```text
logicly pin note [OPTIONS] <ID> <TEXT>
```

Change a pin note

### Arguments

| Name     | Description                              |
| -------- | ---------------------------------------- |
| `<ID>`   | The pin id from pin list                 |
| `<TEXT>` | The note text; an empty string clears it |

## pin remove

```text
logicly pin remove [OPTIONS] <ID>
```

Remove one pin

### Arguments

| Name   | Description              |
| ------ | ------------------------ |
| `<ID>` | The pin id from pin list |

## pin clear

```text
logicly pin clear [OPTIONS]
```

Remove every pin in this workspace

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
