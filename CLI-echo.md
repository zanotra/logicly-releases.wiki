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

Requires a Windows engine with FactoryTalk Logix Echo and its SDK. See [Echo controllers](Echo-controllers) for workflows and recovery details.

- **`list` & `create`:** `list` shows free adapter addresses, slots, controller modes (including emulator errors and `low fidelity`), and loaded projects. `create` requires a free adapter address and slot (inheriting the adapter's netmask unless `--netmask` is given), registers the target locally in `.logicly/state/targets.json` (use `--shared` for committed `.logicly/targets.json`; reported in JSON `registry`), appends a connected Studio engine to `via` if the Echo host lacks Studio, and pairs the target with the new controller.
- **`remove`:** Deletes the controller, unregisters the target, drops its pairing for that controller (keeping any pairing to another controller), and removes empty chassis. Refused during active runs, sessions, or downloads. Snapshots block removal unless you pass `--with-snapshots` to delete them too. A shared snapshot always blocks removal.
- **`snapshot`:** Saves/restores logic, data, time, and execution state for a single controller. Saving restarts the controller and is refused while paused; restore restarts it on PC time. Save, restore, and delete through a target are refused during a test run or lockstep session. Use `snapshot list --orphans` and `snapshot delete --orphan <name>` for snapshots whose controllers are all gone.
- **Clock (`clock`, `pause`, `step`, `resume`):** `clock` is read-only; `step` requires a paused controller; `resume` returns to PC time. Manual clock controls are refused during a test run or lockstep session.
- **Power & key (`stop`, `start`, `key`):** `stop` and `key` are refused while paused, and `key` while off; all three are refused during a test run or lockstep session. A controller left off for minutes may lose its program in Echo (restore a snapshot or download again). Setting `key` to `run` or `program` blocks mode changes and downloads until returned to `remote`.

## echo

```text
logicly echo [OPTIONS] <COMMAND>
```

### Commands

| Name                         | Description                                                                                 |
| ---------------------------- | ------------------------------------------------------------------------------------------- |
| [`create`](#echo-create)     | Make an Echo controller and register the target it is named after                           |
| [`remove`](#echo-remove)     | Delete a target's Echo controller, the target, and its chassis once empty                   |
| [`list`](#echo-list)         | List the Echo box's chassis, network addresses and controllers, and the target each one is  |
| [`clock`](#echo-clock)       | Where a target's Echo controller's clock stands: paused or running, and its controller time |
| [`pause`](#echo-pause)       | Stop a target's Echo controller's clock, so what plays on it stands still to look at        |
| [`step`](#echo-step)         | Run a paused Echo controller forward by that much of its own time                           |
| [`resume`](#echo-resume)     | Put a target's Echo controller's time on the PC clock and let it run                        |
| [`start`](#echo-start)       | Turn a target's Echo controller on                                                          |
| [`stop`](#echo-stop)         | Turn a target's Echo controller off                                                         |
| [`key`](#echo-key)           | Turn the key switch of a target's Echo controller to run, program or remote                 |
| [`snapshot`](#echo-snapshot) | Save, restore, list and delete snapshots of a target's Echo controller                      |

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

### Options

| Name               | Description                                                                      |
| ------------------ | -------------------------------------------------------------------------------- |
| `--with-snapshots` | Also delete this controller's snapshots. Shared snapshots always prevent removal |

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

| Name                                | Description                                                                      |
| ----------------------------------- | -------------------------------------------------------------------------------- |
| [`save`](#echo-snapshot-save)       | Save the whole state of a target's Echo controller as a named snapshot           |
| [`restore`](#echo-snapshot-restore) | Restore a snapshot onto a target's Echo controller, back on the PC clock         |
| [`list`](#echo-snapshot-list)       | List a controller's snapshots or the Echo box's orphan snapshots                 |
| [`delete`](#echo-snapshot-delete)   | Delete a snapshot through its controller, or by name if every controller is gone |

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
logicly echo snapshot list [OPTIONS] [TARGET]
```

List a controller's snapshots or the Echo box's orphan snapshots

### Arguments

| Name       | Description                                       |
| ---------- | ------------------------------------------------- |
| `[TARGET]` | The registered target whose Echo controller it is |

### Options

| Name             | Description                                                     |
| ---------------- | --------------------------------------------------------------- |
| `--orphans`      | List snapshots whose controllers are all gone from the Echo box |
| `--via <ENGINE>` | The Echo box to check for orphans (local or an agent name)      |

## echo snapshot delete

```text
logicly echo snapshot delete [OPTIONS] [TARGET] [NAME]
```

Delete a snapshot through its controller, or by name if every controller is gone

### Arguments

| Name       | Description                                       |
| ---------- | ------------------------------------------------- |
| `[TARGET]` | The registered target whose Echo controller it is |
| `[NAME]`   | The name of the target's snapshot                 |

### Options

| Name              | Description                                                                 |
| ----------------- | --------------------------------------------------------------------------- |
| `--orphan <NAME>` | Delete this snapshot only if none of its controllers remain on the Echo box |
| `--via <ENGINE>`  | The Echo box (local or an agent name). Required if any agent is enrolled    |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
