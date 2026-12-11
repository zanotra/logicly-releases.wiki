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

Replace documentation addresses with reachable addresses. `--via` selects an enrolled Windows engine; repeat it to name several, in order. Tags and arms go through the first, a download or mode change through the first with Studio, and Echo's clock, snapshots and test runs through the first with Echo. Only an emulator may name more than one. Omit it for the local engine. `--via local` is not accepted. Reusing a target name replaces its entry and reports the previous values. `add` always writes `.logicly/targets.json`, which the team shares, moving a target of that name out of this machine's `.logicly/state/targets.json`, where `echo create` keeps the Echo controllers it makes. `list` reads both files as one register.

`probe` reads identity, mode, class and pairing. The first probe binds the name to that controller. A changed identity blocks writes until a person re-pairs it with `repair`, which shows the controller that answers and what the name is paired with, and asks for the target name in a terminal. It takes back an arm made for the controller the name was paired with.

`arm` is interactive: a person types the target name in a terminal or viewer. It has no time limit. `disarm`, an engine-session loss or daemon restart ends it. Reading mode needs no arm. Changing mode needs Studio support and passes the write gate. It takes its turn among the engine's Studio jobs, and says on stderr where it waits and each stage it reaches; see [When Studio is busy](Studio-operations#when-studio-is-busy).

`remove` only unregisters the target, from whichever file holds it, and names that file. Use `echo remove` to delete an Echo controller too. See [Connect a target](Targets) and [Hardware writes](Hardware-writes).

## target

```text
logicly target [OPTIONS] <COMMAND>
```

### Commands

| Name     | Description                                                                                                                                                 |
| -------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `list`   | List the registered targets (never their class, which only a live probe knows)                                                                              |
| `add`    | Register a controller or emulator, so later commands can name it; adding over a name repoints it                                                            |
| `remove` | Take a target out of the register (what undoes an add)                                                                                                      |
| `probe`  | Ask a target what it is, and say whether that makes it an emulator or hardware                                                                              |
| `mode`   | Read what mode a target is in, or with --set put it in run or program behind the arm                                                                        |
| `arm`    | Arm a hardware target, so writes to it go through until it is disarmed or the engine session ends. Asks for the target's name, typed at a terminal          |
| `disarm` | End an arm, so hardware writes are refused again                                                                                                            |
| `repair` | Pair a target's name with the controller that answers now, where it was paired with another. Shows both and asks for the target's name, typed at a terminal |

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

| Name                          | Description                                                                                                                                                                                                                                      |
| ----------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `--slot <SLOT>`               | Which backplane slot its controller is in (default: 0)                                                                                                                                                                                           |
| `--description <DESCRIPTION>` | What it is, for whoever reads the register next                                                                                                                                                                                                  |
| `--via <VIA>`                 | An enrolled engine agent that serves this target; repeat for several, in order. Its tags, holds and arms go to the first, and a download, an upload, a mode change and Echo's clock and snapshots to the first that can do them (default: local) |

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

## target repair

```text
logicly target repair [OPTIONS] <NAME>
```

Pair a target's name with the controller that answers now, where it was paired with another. Shows both and asks for the target's name, typed at a terminal

### Arguments

| Name     | Description           |
| -------- | --------------------- |
| `<NAME>` | The registered target |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
