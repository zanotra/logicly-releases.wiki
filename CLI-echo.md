# echo

Create Echo controllers, turn them on and off, turn their key switch, save snapshots and control simulated time.

## Example

```sh
logicly echo list --via studio
logicly echo create echo --family controllogix-5580 --firmware 38 --chassis Demo --slot 0 --address 192.0.2.10 --via studio
logicly echo snapshot save echo Ready
logicly echo pause echo
logicly echo step echo 500ms
logicly echo resume echo
logicly echo snapshot restore echo Ready
logicly echo key echo program
logicly echo stop echo
logicly echo start echo
```

## What to know

These operations run on the Windows engine with FactoryTalk Logix Echo and its SDK. Replace the example address with a free address of that machine's network adapters, as `logicly echo list` shows them.

`list` shows the Echo box's network adapter addresses and the controller holding each. A controller is made on a free one: `create` refuses any other, and a slot that is not free, naming the free ones. A controller made without `--netmask` takes its adapter's. `list` also shows each controller's mode and the project it holds. Its MODE column instead says what went wrong with the emulator where Echo reports something (`Closed outside Echo`, `Echo could not start it`), and adds `low fidelity` where the controller's continuous task falls behind its own clock.

`create` registers the target too, through the Echo machine's engine, in `.logicly/state/targets.json`, which stays on this machine, so making and removing a controller leaves what Git tracks as it was. `--shared` registers it in `.logicly/targets.json` instead, for a controller the team shares, such as CI's. The JSON's `registry` names the file it wrote. Where that machine has no Studio and a connected engine has, the target lists that engine after it, for downloads, mode changes and **Correlate**. It pairs the target with the controller it made in each engine the target lists, in place of any controller the name was paired with, and says which. `remove` deletes the controller, unregisters its target, drops the target's pairing with the deleted controller and removes an empty chassis. A pairing with another controller is kept and named. It refuses active runs, sessions and downloads.

Snapshots include logic, data, time and execution state. Saving restarts the controller and is refused while paused. Restore restarts it and puts its clock back on PC time. Multi-controller snapshots are refused. Save, restore and delete are refused under a test run or a session in lockstep.

`clock` only reads time. `pause` stops execution but leaves tag access available. `step` requires a paused controller. `resume` synchronizes with PC time. A test run or a session in lockstep owns the clock and refuses manual changes.

`stop` turns the controller off and `start` turns it back on, with the program and tag values it was turned off with; `start` returns once it answers. Echo can lose the program of a controller left off for minutes: it then starts in Remote Program with no tags to read, and a snapshot restore or a download puts it back. A controller that is off answers nothing, so `start` finds it by the controller its target is paired with. `key` turns the key switch to `run`, `program` or `remote`, and returns once Echo reports the mode it puts the controller in. Under `run` or `program` a mode change and a download are refused until the key is back in `remote`, which keeps that mode. `stop` and `key` are refused while the controller is paused, and `key` while it is off. All three are refused under a test run or a session in lockstep. See [Echo controllers](Echo-controllers).

## echo

```text
logicly echo [OPTIONS] <COMMAND>
```

### Commands

| Name       | Description                                                                                 |
| ---------- | ------------------------------------------------------------------------------------------- |
| `create`   | Make an Echo controller and register the target it is named after                           |
| `remove`   | Delete a target's Echo controller, the target, and its chassis once empty                   |
| `list`     | List the Echo box's chassis, network addresses and controllers, and the target each one is  |
| `clock`    | Where a target's Echo controller's clock stands: paused or running, and its controller time |
| `pause`    | Stop a target's Echo controller's clock, so what plays on it stands still to look at        |
| `step`     | Run a paused Echo controller forward by that much of its own time                           |
| `resume`   | Put a target's Echo controller's time on the PC clock and let it run                        |
| `start`    | Turn a target's Echo controller on                                                          |
| `stop`     | Turn a target's Echo controller off                                                         |
| `key`      | Turn the key switch of a target's Echo controller to run, program or remote                 |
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

| Name                    | Description                                                                                                                                                                  |
| ----------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `--family <FAMILY>`     | The controller family: controllogix-5580, controllogix-5590, guardlogix-5580, compactlogix-5380, compact-guardlogix-5380                                                     |
| `--firmware <REVISION>` | A revision the Echo box offers for that family: a major (38, its newest minor) or 38.11                                                                                      |
| `--chassis <NAME>`      | The chassis to put it in, made if new (not for a 5380)                                                                                                                       |
| `--slot <N>`            | Its slot in that chassis (default: 0)                                                                                                                                        |
| `--address <IP>`        | The IPv4 address the controller serves EtherNet/IP on: a free one of the Echo box's network adapters, as `logicly echo list` shows them                                      |
| `--netmask <MASK>`      | That address's netmask (default: its adapter's)                                                                                                                              |
| `--via <AGENT>`         | The engine agent on the Echo box (default: the one that has Echo)                                                                                                            |
| `--shared`              | Register the target in .logicly/targets.json, which the repository shares, for a controller a team runs on purpose (default: .logicly/state/targets.json, on this box alone) |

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

List the Echo box's chassis, network addresses and controllers, and the target each one is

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

Stop a target's Echo controller's clock, so what plays on it stands still to look at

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

## echo start

```text
logicly echo start [OPTIONS] <TARGET>
```

Turn a target's Echo controller on

### Arguments

| Name       | Description                                       |
| ---------- | ------------------------------------------------- |
| `<TARGET>` | The registered target whose Echo controller it is |

## echo stop

```text
logicly echo stop [OPTIONS] <TARGET>
```

Turn a target's Echo controller off

### Arguments

| Name       | Description                                       |
| ---------- | ------------------------------------------------- |
| `<TARGET>` | The registered target whose Echo controller it is |

## echo key

```text
logicly echo key [OPTIONS] <TARGET> <POSITION>
```

Turn the key switch of a target's Echo controller to run, program or remote

### Arguments

| Name         | Description                                               |
| ------------ | --------------------------------------------------------- |
| `<TARGET>`   | The registered target whose Echo controller's key to turn |
| `<POSITION>` | Where to turn it [possible values: run, program, remote]  |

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
