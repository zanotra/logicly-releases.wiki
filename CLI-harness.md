# harness

Write the harness section of the workspace's `logicly.yaml` from what the workspace says today, check the harness alone, show its layouts as the daemon reads them, and record the start state every run starts from.

## Example

```sh
logicly harness init --project ConveyorSim
logicly harness check
logicly harness layout --json
logicly harness start record --target Echo-1
```

## What to know

The harness names the project the specs resolve against, the model files every run and session hosts, the fragments a session uses, the spec root, the [plant layouts](Plant-layouts) and the start state every run starts from. See [Files and configuration](Files-and-configuration#harness).

`check` checks the harness with no spec: its layouts, its models (that each loads, its wiring on its layout, every tag it wires or watches, and its `io`) and its start reset. These are the checks `logicly test validate` makes of the harness beside its specs, with the same findings at the same places and the same exit codes: 0 when nothing is found, 1 for findings. A finding about a model is at its file and its wiring entry, such as `tests/models/line.py wiring["M101.run"]`, and says what to change. A layout with findings is checked before its models are loaded, so the models' findings follow once it has none. Text output leaves out what every check covers, which `--help` lists, and says what this one could not check, such as models where scripting is not prepared; `--json` carries all of it. A harness that declares no layouts, models or start says it has nothing to check and exits 0. Nothing reaches a target. See [Build a plant from a layout](Build-a-plant-from-a-layout).

`layout` asks the daemon for each layout, read and checked as a run reads it: a line per layout with its parts, devices and items, or with `--json` each layout's path and the checked layout. A layout with findings refuses it with exit 1, naming each; `logicly harness check` reports them at their lines. It starts no world, so it draws nothing: a layout that reads clean but does not build is said by the [Plant view](Plant-view), as **Not drawn** with why.

`init` moves a `harness.yaml` left from before into `logicly.yaml` and removes it; Logicly refuses a `harness.yaml` otherwise, naming this command. Without one, it writes the section from the models the targets name and the spec root `.logicly/harnesses.json` names, then takes the models off the targets and removes that file. A target's `via` written as one name, as release 0.10.0 wrote it, becomes a list of that name. Logicly refuses a register that still names models, and a `.logicly/harnesses.json`, naming this command. Where none of these is there, it writes a harness naming the project alone. It adds the section to an existing `logicly.yaml`, keeping the rest of it, and refuses one that already holds a harness.

`--project` names the project; without it, the workspace's only registered project is used. It refuses, moving nothing, where two targets name different models or the old file names several spec roots. Run again after a step failed, it finishes the rest where what is left agrees with the harness it wrote.

It edits the checkout's files and needs no daemon. A running daemon reads the target register again once it changes.

`start record` records the start state the harness's `start` declares. It runs the `reset` fragment as a run of one case, on each controller as it is, with the models hosted, restoring nothing at its end. Once the reset passes and each model's `assumes` holds, it saves each controller's Echo snapshot under the name `start` gives it, replacing one of that name, and writes `.logicly/state/starts.json`. That file says, for each controller, the target, the snapshot and when Echo saved it, the last load of the target, the reset's path and SHA-256, the run and the time. Nothing is recorded when the reset does not pass or a model's assumption does not hold. A system's controllers are saved in the harness's order, each one before the last restored to its snapshot and paused while the next is saved, as a run saves its own, and all resumed after; a save that fails records nothing. See [Test a system of controllers](Run-tests#test-a-system-of-controllers). Run it after each download and each edit of the reset: a run refuses a start state recorded before the last load or from a reset that has changed since. A start state proves only that the program was not loaded again since; whether that program is the tree checked is the last load's to say, which `logicly check` reads, so download the tree you check before you record. See [Start every run from a start state](Run-tests#start-every-run-from-a-start-state).

## harness

```text
logicly harness [OPTIONS] <COMMAND>
```

### Commands

| Name     | Description                                                                                                                                                                                                                                                                                                                                                          |
| -------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `init`   | Write the harness section of logicly.yaml at the workspace root: a harness.yaml left from before, else the project its specs resolve against, the models its targets name and the spec root .logicly/harnesses.json names, taking each off where it was, and write a via of one name as a list. Run again after a step failed, it finishes the rest                  |
| `check`  | Check the harness alone, offline: its layouts, its models' loading, wiring, wired and watched tags and io, and its start reset, as test validate checks them beside its specs. 0 none found, 1 findings                                                                                                                                                              |
| `layout` | The harness's layouts as the daemon reads and checks them: each part from end to end, each device's place in plan, and its lamps and pairs. With --json, the data a model's line is built from                                                                                                                                                                       |
| `schema` | Write the layout schema of a workspace that defines its own parts: the stock kinds and those the definition files its harness names define, for an editor to check its layouts against, to layout.schema.json beside logicly.yaml unless --out says where. A harness that names no definition file takes the published schema. 1 when a definition file has findings |
| `start`  | The start state every run starts from, which the harness's start declares                                                                                                                                                                                                                                                                                            |

## harness init

```text
logicly harness init [OPTIONS]
```

Write the harness section of logicly.yaml at the workspace root: a harness.yaml left from before, else the project its specs resolve against, the models its targets name and the spec root .logicly/harnesses.json names, taking each off where it was, and write a via of one name as a list. Run again after a step failed, it finishes the rest

### Options

| Name                  | Description                                                                         |
| --------------------- | ----------------------------------------------------------------------------------- |
| `--project <PROJECT>` | The registered project the specs resolve against (default: the only one registered) |

## harness check

```text
logicly harness check [OPTIONS]
```

Check the harness alone, offline: its layouts, its models' loading, wiring, wired and watched tags and io, and its start reset, as test validate checks them beside its specs. 0 none found, 1 findings

### Options

| Name                  | Description                                                                                                                                 |
| --------------------- | ------------------------------------------------------------------------------------------------------------------------------------------- |
| `--project <PROJECT>` | Which registered project the harness's tags resolve against (default: the harness's project or system of controllers, else the one implied) |

## harness layout

```text
logicly harness layout [OPTIONS] [PATH]
```

The harness's layouts as the daemon reads and checks them: each part from end to end, each device's place in plan, and its lamps and pairs. With --json, the data a model's line is built from

### Arguments

| Name     | Description                                                       |
| -------- | ----------------------------------------------------------------- |
| `[PATH]` | One layout, as the harness's layouts name it (default: every one) |

## harness schema

```text
logicly harness schema [OPTIONS]
```

Write the layout schema of a workspace that defines its own parts: the stock kinds and those the definition files its harness names define, for an editor to check its layouts against, to layout.schema.json beside logicly.yaml unless --out says where. A harness that names no definition file takes the published schema. 1 when a definition file has findings

### Options

| Name           | Description                                                         |
| -------------- | ------------------------------------------------------------------- |
| `--out <PATH>` | Where to write it (default: layout.schema.json beside logicly.yaml) |

## harness start

```text
logicly harness start [OPTIONS] <COMMAND>
```

The start state every run starts from, which the harness's start declares

### Commands

| Name     | Description                                                                                                                                                                                                                                                                                                                                                         |
| -------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `record` | Record the start state: run the harness's reset fragment on the controllers as they are, with the models hosted, as a run of one case that restores nothing; then save each controller's Echo snapshot under the name the harness gives it, replacing one of that name, and write what it was recorded after to .logicly/state/starts.json. Run it after a download |

## harness start record

```text
logicly harness start record [OPTIONS]
```

Record the start state: run the harness's reset fragment on the controllers as they are, with the models hosted, as a run of one case that restores nothing; then save each controller's Echo snapshot under the name the harness gives it, replacing one of that name, and write what it was recorded after to .logicly/state/starts.json. Run it after a download

### Options

| Name                             | Description                                                                                                                                                                                      |
| -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `--target <[CONTROLLER=]TARGET>` | Which registered target to record on (default: the one registered). For a system, CONTROLLER=TARGET once for each controller bound (default: the registered target of the controller's own name) |
| `--project <PROJECT>`            | Which registered project the reset belongs to (default: the harness's, else the one implied)                                                                                                     |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
