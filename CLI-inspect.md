# inspect

Read tag, data type, add-on instruction or module definitions and their uses.

## Example

```sh
logicly inspect tag Motor.Stop
logicly inspect tag StartPressed --program MainProgram
logicly inspect type MotorCmd
logicly inspect aoi Debounce
logicly inspect module Inputs
```

## What to know

These commands read project files, not live values. Use `tag read` for controller values.

A JSR's arguments, in a rung or a line of structured text, are reads of its inputs and writes of its returns. A member path narrows references to that member. Container-level uses are listed separately. Use `--controller` or `--program` for a name declared in several scopes. `Program:Tag` also selects a program tag. Module tags use their Logix address, such as `Local:1:I`.

In a [Micro800 project](Micro800-projects) a tag is a variable, global or its program's, and `inspect aoi` reads a user-defined function block or function, labelled `UDFB:` or `UDF:`. It has no modules, so `inspect module` is refused.

## inspect

```text
logicly inspect [OPTIONS] <COMMAND>
```

### Commands

| Name                        | Description                                                                                                         |
| --------------------------- | ------------------------------------------------------------------------------------------------------------------- |
| [`tag`](#inspect-tag)       | Inspect a tag or Micro800 variable, a member of one or a module tag, and its referencing rungs                      |
| [`type`](#inspect-type)     | Inspect a user-defined data type, its members and what is declared of it                                            |
| [`aoi`](#inspect-aoi)       | Inspect an add-on instruction definition, or a Micro800 user-defined function block or function, and its references |
| [`module`](#inspect-module) | Inspect an I/O module, its configuration, connections and addressed references                                      |

## inspect tag

```text
logicly inspect tag [OPTIONS] <NAME>
```

Inspect a tag or Micro800 variable, a member of one or a module tag, and its referencing rungs

### Arguments

| Name     | Description                                                                                                                              |
| -------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| `<NAME>` | Tag, Program:Tag or Local:1:I, with a member path after it to narrow to one (Motor.Cmd.Start); collisions need --controller or --program |

### Options

| Name                  | Description                                           |
| --------------------- | ----------------------------------------------------- |
| `--controller`        | Select controller scope                               |
| `--program <PROGRAM>` | Select a program, including one named controller      |
| `--project <PROJECT>` | Registered project to read (default: the one implied) |

## inspect type

```text
logicly inspect type [OPTIONS] <NAME>
```

Inspect a user-defined data type, its members and what is declared of it

### Arguments

| Name     | Description       |
| -------- | ----------------- |
| `<NAME>` | The declared name |

### Options

| Name                  | Description                                           |
| --------------------- | ----------------------------------------------------- |
| `--project <PROJECT>` | Registered project to read (default: the one implied) |

## inspect aoi

```text
logicly inspect aoi [OPTIONS] <NAME>
```

Inspect an add-on instruction definition, or a Micro800 user-defined function block or function, and its references

### Arguments

| Name     | Description       |
| -------- | ----------------- |
| `<NAME>` | The declared name |

### Options

| Name                  | Description                                           |
| --------------------- | ----------------------------------------------------- |
| `--project <PROJECT>` | Registered project to read (default: the one implied) |

## inspect module

```text
logicly inspect module [OPTIONS] <NAME>
```

Inspect an I/O module, its configuration, connections and addressed references

### Arguments

| Name     | Description       |
| -------- | ----------------- |
| `<NAME>` | The declared name |

### Options

| Name                  | Description                                           |
| --------------------- | ----------------------------------------------------- |
| `--project <PROJECT>` | Registered project to read (default: the one implied) |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
