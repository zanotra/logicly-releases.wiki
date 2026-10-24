# target

Register controllers, check their identity and mode, and manage hardware arms.

## Example

```sh
logicly target add echo 192.0.2.10 --slot 0 --via studio
logicly target list
logicly target probe echo
logicly target mode --target echo
logicly target remove echo
```

## What to know

Replace documentation addresses with reachable addresses. `--via` selects an enrolled Windows engine. Omit it for the local engine. `--via local` is not accepted. Reusing a target name replaces its entry and reports the previous values.

`probe` reads identity, mode, class and pairing. The first probe binds the name to that controller. A changed identity blocks writes until a person resolves it.

`arm` is interactive: a person types the target name in a terminal or viewer. It has no time limit. `disarm`, an engine-session loss or daemon restart ends it. Reading mode needs no arm. Changing mode needs Studio support and passes the write gate.

`remove` only unregisters the target. Use `echo remove` to delete an Echo controller too. See [Connect a target](Targets) and [Hardware writes](Hardware-writes).

## target

```text
logicly target [OPTIONS] <COMMAND>
```

### Commands

| Name     | Description                                                                                                                                        |
| -------- | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| `list`   | List the registered targets (never their class, which only a live probe knows)                                                                     |
| `add`    | Register a controller or emulator, so later commands can name it; adding over a name repoints it                                                   |
| `remove` | Take a target out of the register (what undoes an add)                                                                                             |
| `probe`  | Ask a target what it is, and say whether that makes it an emulator or hardware                                                                     |
| `mode`   | Read what mode a target is in, or with --set put it in run or program behind the arm                                                               |
| `arm`    | Arm a hardware target, so writes to it go through until it is disarmed or the engine session ends. Asks for the target's name, typed at a terminal |
| `disarm` | End an arm, so hardware writes are refused again                                                                                                   |

## target list

```text
logicly target list [OPTIONS]
```

List the registered targets (never their class, which only a live probe knows)

## target add

```text
logicly target add [OPTIONS] <NAME> <ADDRESS>
```

Register a controller or emulator, so later commands can name it; adding over a name repoints it

### Arguments

| Name        | Description                 |
| ----------- | --------------------------- |
| `<NAME>`    | What to call it here        |
| `<ADDRESS>` | Its host name or IP address |

### Options

| Name                          | Description                                                                                                                                 |
| ----------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------- |
| `--slot <SLOT>`               | Which backplane slot its controller is in (default: 0)                                                                                      |
| `--description <DESCRIPTION>` | What it is, for whoever reads the register next                                                                                             |
| `--via <VIA>`                 | The enrolled engine agent a controller operation for this target must go through (default: local)                                           |
| `--model <PATH>`              | A Python model file that stands in for the plant this target lacks; repeat for each (a run hosts them, and refuses a hardware-class target) |

## target remove

```text
logicly target remove [OPTIONS] <NAME>
```

Take a target out of the register (what undoes an add)

### Arguments

| Name     | Description                       |
| -------- | --------------------------------- |
| `<NAME>` | The registered target to take out |

## target probe

```text
logicly target probe [OPTIONS] [NAME]
```

Ask a target what it is, and say whether that makes it an emulator or hardware

### Arguments

| Name     | Description                                           |
| -------- | ----------------------------------------------------- |
| `[NAME]` | Which registered target (default: the one registered) |

### Options

| Name                | Description                                                   |
| ------------------- | ------------------------------------------------------------- |
| `--target <TARGET>` | Which registered target, said the way the tag commands say it |

## target mode

```text
logicly target mode [OPTIONS]
```

Read what mode a target is in, or with --set put it in run or program behind the arm

### Options

| Name                | Description                                                 |
| ------------------- | ----------------------------------------------------------- |
| `--set <SET>`       | run or program: change the mode through the target's engine |
| `--target <TARGET>` | Which registered target (default: the one registered)       |

## target arm

```text
logicly target arm [OPTIONS] <NAME>
```

Arm a hardware target, so writes to it go through until it is disarmed or the engine session ends. Asks for the target's name, typed at a terminal

### Arguments

| Name     | Description           |
| -------- | --------------------- |
| `<NAME>` | The registered target |

## target disarm

```text
logicly target disarm [OPTIONS] <NAME>
```

End an arm, so hardware writes are refused again

### Arguments

| Name     | Description           |
| -------- | --------------------- |
| `<NAME>` | The registered target |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
