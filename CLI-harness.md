# harness

Write the harness section of the workspace's `logicly.yaml` from what the workspace says today, check the harness alone, show its layouts as the daemon reads them, and record the start state every run starts from.

## Example

```sh
logicly harness init --project ConveyorSim
logicly harness check
logicly harness layout --json
logicly harness schema
logicly harness start record --target Echo-1
```

## What to know

The `harness` section of `logicly.yaml` declares the project (or system), models, fragments, spec root, [plant layouts](Plant-layouts), part definitions, and start state. See [Files and configuration](Files-and-configuration#harness).

- **`check` (offline):** Validates layouts, models (loading, wiring, watched/wired tags, and `io`), fragments and the start reset without touching a target. Even if the harness declares only a `fragments` folder, `check` selects the harness project or the one named by `--project` and checks the fragment files for errors. Layouts are checked before models load. Exits `0` when clean or `1` on findings. See [Build a plant from a layout](Build-a-plant-from-a-layout).
- **`layout`:** Asks the daemon for each checked layout (exit `1` on findings; `--json` emits the resolved data a model's `Line` uses). Does not start a physics world; world build errors show in the [Plant view](Plant-view).
- **`schema` (offline):** Writes a workspace-specific `layout.schema.json` combining stock kinds and custom part definitions for editor completion (exits `1` if a definition has findings). See [Define your own parts](Define-your-own-parts#check-it).
- **`init` (offline):** Adds a `harness` section to `logicly.yaml` (preserving existing keys, refusing if `harness` already exists), migrating legacy `harness.yaml`, `.logicly/harnesses.json`, target-attached models, and single-string `via` entries. Safe to re-run if interrupted; `--project` selects the project when multiple exist.
- **`start record`:** Runs the `reset` fragment as a one-case run with models hosted (without restoring at the end), verifies every model's `assumes`, saves each controller's Echo snapshot in harness order, and writes `.logicly/state/starts.json`. Re-run after every download or reset edit; download the checked tree before recording so `logicly check` sees a matching load. See [Start every run from a start state](Run-tests#start-every-run-from-a-start-state).

Start a new session to pick up changes to the harness's spec roots or fragments folder. A running session still reads each fragment's contents when you use it.

## harness

```text
logicly harness [OPTIONS] <COMMAND>
```

### Commands

| Name                        | Description                                                                                                                                |
| --------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| [`init`](#harness-init)     | Write the harness section of logicly.yaml at the workspace root                                                                            |
| [`check`](#harness-check)   | Check the harness alone, offline                                                                                                           |
| [`layout`](#harness-layout) | The harness's layouts as the daemon reads and checks them: each part from end to end, each device's place in plan, and its lamps and pairs |
| [`schema`](#harness-schema) | Write the layout schema of a workspace that defines its own parts                                                                          |
| [`start`](#harness-start)   | The start state every run starts from, which the harness's start declares                                                                  |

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

| Name                              | Description            |
| --------------------------------- | ---------------------- |
| [`record`](#harness-start-record) | Record the start state |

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
