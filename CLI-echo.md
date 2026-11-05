# echo

Create Echo controllers, save snapshots and control simulated time.

## Example

```sh
logicly echo list --via studio
logicly echo create echo --family controllogix-5580 --firmware 38 --chassis Demo --slot 0 --address 192.0.2.10 --via studio
logicly echo snapshot save echo Ready
logicly echo pause echo
logicly echo step echo 500ms
logicly echo resume echo
logicly echo snapshot restore echo Ready
```

## What to know

These operations run on the Windows engine with FactoryTalk Logix Echo and its SDK. Replace the example address with a free address reachable on that machine.

`create` registers the target too, through the Echo machine's engine. Where that machine has no Studio and a connected engine has, the target lists that engine after it, for downloads, mode changes and **Correlate**. `remove` deletes the controller, unregisters its target and removes an empty chassis. It refuses active runs, simulations and downloads.

Snapshots include logic, data, time and execution state. Saving restarts the controller and is refused while paused. Restore restarts it and puts its clock back on PC time. Multi-controller snapshots are refused.

`clock` only reads time. `pause` stops execution but leaves tag access available. `step` requires a paused controller. `resume` synchronizes with PC time. Test runs own their clock controls and block manual changes. See [Echo controllers](Echo-controllers).

## echo

```text
logicly echo [OPTIONS] <COMMAND>
```

### Commands

| Name       | Description                                                                                 |
| ---------- | ------------------------------------------------------------------------------------------- |
| `create`   | Make an Echo controller and register the target it is named after                           |
| `remove`   | Delete a target's Echo controller, the target, and its chassis once empty                   |
| `list`     | List the Echo box's chassis and controllers, and the target each one is                     |
| `clock`    | Where a target's Echo controller's clock stands: paused or running, and its controller time |
| `pause`    | Stop a target's Echo controller's clock, so the sim stands still to look at                 |
| `step`     | Run a paused Echo controller forward by that much of its own time                           |
| `resume`   | Put a target's Echo controller's time on the PC clock and let it run                        |
| `snapshot` | Save, restore, list and delete snapshots of a target's Echo controller                      |

## echo create

```text
logicly echo create [OPTIONS] --family <FAMILY> --firmware <REVISION> --address <IP> <TARGET>
```

Make an Echo controller and register the target it is named after

### Arguments

| Name       | Description                                               |
| ---------- | --------------------------------------------------------- |
| `<TARGET>` | The target to register, and the controller's name in Echo |

### Options

| Name                    | Description                                                                                                              |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------ |
| `--family <FAMILY>`     | The controller family: controllogix-5580, controllogix-5590, guardlogix-5580, compactlogix-5380, compact-guardlogix-5380 |
| `--firmware <REVISION>` | A revision the Echo box offers for that family: a major (38, its newest minor) or 38.11                                  |
| `--chassis <NAME>`      | The chassis to put it in, made if new (not for a 5380)                                                                   |
| `--slot <N>`            | Its slot in that chassis (default: 0)                                                                                    |
| `--address <IP>`        | The IPv4 address the controller serves EtherNet/IP on                                                                    |
| `--netmask <MASK>`      | That address's netmask (default: 255.255.255.0)                                                                          |
| `--via <AGENT>`         | The engine agent on the Echo box (default: the one that has Echo)                                                        |

## echo remove

```text
logicly echo remove [OPTIONS] <TARGET>
```

Delete a target's Echo controller, the target, and its chassis once empty

### Arguments

| Name       | Description                                      |
| ---------- | ------------------------------------------------ |
| `<TARGET>` | The registered target whose Echo controller goes |

## echo list

```text
logicly echo list [OPTIONS]
```

List the Echo box's chassis and controllers, and the target each one is

### Options

| Name            | Description                                                       |
| --------------- | ----------------------------------------------------------------- |
| `--via <AGENT>` | The engine agent on the Echo box (default: the one that has Echo) |

## echo clock

```text
logicly echo clock [OPTIONS] <TARGET>
```

Where a target's Echo controller's clock stands: paused or running, and its controller time

### Arguments

| Name       | Description                                       |
| ---------- | ------------------------------------------------- |
| `<TARGET>` | The registered target whose Echo controller it is |

## echo pause

```text
logicly echo pause [OPTIONS] <TARGET>
```

Stop a target's Echo controller's clock, so the sim stands still to look at

### Arguments

| Name       | Description                                       |
| ---------- | ------------------------------------------------- |
| `<TARGET>` | The registered target whose Echo controller it is |

## echo step

```text
logicly echo step [OPTIONS] <TARGET> <DURATION>
```

Run a paused Echo controller forward by that much of its own time

### Arguments

| Name         | Description                                                |
| ------------ | ---------------------------------------------------------- |
| `<TARGET>`   | The registered target whose paused Echo controller to step |
| `<DURATION>` | How far to run it, as a spec writes one: 500ms, 2s         |

## echo resume

```text
logicly echo resume [OPTIONS] <TARGET>
```

Put a target's Echo controller's time on the PC clock and let it run

### Arguments

| Name       | Description                                       |
| ---------- | ------------------------------------------------- |
| `<TARGET>` | The registered target whose Echo controller it is |

## echo snapshot

```text
logicly echo snapshot [OPTIONS] <COMMAND>
```

Save, restore, list and delete snapshots of a target's Echo controller

### Commands

| Name      | Description                                                              |
| --------- | ------------------------------------------------------------------------ |
| `save`    | Save the whole state of a target's Echo controller as a named snapshot   |
| `restore` | Restore a snapshot onto a target's Echo controller, back on the PC clock |
| `list`    | List the snapshots of a target's Echo controller                         |
| `delete`  | Delete a snapshot of a target's Echo controller                          |

## echo snapshot save

```text
logicly echo snapshot save [OPTIONS] <TARGET> <NAME>
```

Save the whole state of a target's Echo controller as a named snapshot

### Arguments

| Name       | Description                                                                            |
| ---------- | -------------------------------------------------------------------------------------- |
| `<TARGET>` | The registered target whose Echo controller it is                                      |
| `<NAME>`   | The snapshot's name: at most 40 characters, and for a save not already on the Echo box |

## echo snapshot restore

```text
logicly echo snapshot restore [OPTIONS] <TARGET> <NAME>
```

Restore a snapshot onto a target's Echo controller, back on the PC clock

### Arguments

| Name       | Description                                                                            |
| ---------- | -------------------------------------------------------------------------------------- |
| `<TARGET>` | The registered target whose Echo controller it is                                      |
| `<NAME>`   | The snapshot's name: at most 40 characters, and for a save not already on the Echo box |

## echo snapshot list

```text
logicly echo snapshot list [OPTIONS] <TARGET>
```

List the snapshots of a target's Echo controller

### Arguments

| Name       | Description                                       |
| ---------- | ------------------------------------------------- |
| `<TARGET>` | The registered target whose Echo controller it is |

## echo snapshot delete

```text
logicly echo snapshot delete [OPTIONS] <TARGET> <NAME>
```

Delete a snapshot of a target's Echo controller

### Arguments

| Name       | Description                                                                            |
| ---------- | -------------------------------------------------------------------------------------- |
| `<TARGET>` | The registered target whose Echo controller it is                                      |
| `<NAME>`   | The snapshot's name: at most 40 characters, and for a save not already on the Echo box |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
