# routine

Stream a routine's live operands and instruction states.

## Example

```sh
logicly routine watch MainProgram/Main --target echo --project Conveyor --interval 500
```

## What to know

The target is a registered name, not an IP address. Ctrl+C ends the watch. `--json` prints one frame per line. Instruction states use each instruction's own operands and do not prove rung continuity.

## routine

```text
logicly routine [OPTIONS] <COMMAND>
```

### Commands

| Name                      | Description                                                    |
| ------------------------- | -------------------------------------------------------------- |
| [`watch`](#routine-watch) | Readings of every readable operand of a routine as they change |

## routine watch

```text
logicly routine watch [OPTIONS] <REF>
```

Readings of every readable operand of a routine as they change

### Arguments

| Name    | Description                       |
| ------- | --------------------------------- |
| `<REF>` | `&lt;Program&gt;/&lt;Routine&gt;` |

### Options

| Name                    | Description                                                           |
| ----------------------- | --------------------------------------------------------------------- |
| `--project <PROJECT>`   | Which registered project the routine is in (default: the one implied) |
| `--target <TARGET>`     | Which registered target (default: the one registered)                 |
| `--interval <INTERVAL>` | How long to pause between polls, in milliseconds                      |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
