# project

List a workspace's projects, create a simulation copy or remove a project from a workspace.

## Example

```sh
logicly project list
logicly project sim Conveyor --name ConveyorSim --processor controllogix-5580 --revision 38.11
logicly project sim ConveyorSim
logicly project remove ConveyorSim
```

## What to know

`list` reads the register without a daemon. It lists each source project with the projects derived from it indented beneath it, marked `derived`. `--json` gives `registry` and `derivedRegistry`, the two register files, and `projects` in the same order, each with `derived` and, where known, `parent` or `simulation`. See [Projects built from others](Workspaces-and-projects#projects-built-from-others).

`sim` registers the simulation in `.logicly/derived/projects.json`, which stays on your machine, with everything the build was asked for. Naming the simulation instead of its parent rebuilds it as it was last built.

`sim` creates or rebuilds `.logicly/derived/<name>` and its L5X. It removes physical I/O modules and redirects supported module references to generated controller tags. Derivation and validation refusals preserve the previous build. A post-install error can leave the new build in place; read the reported paths and recovery message.

`--link` keeps a remote controller module, so two simulation projects on Echo exchange produced and consumed tags. A safety controller keeps its safety logic: a test writes each safety input through a standard tag, and the copy clears the parent's safety lock and signature and says so (`unsealed` in JSON output). A copy at revision 36 or later gets the current spelling of every instruction Logix renamed, and says how many (`renamed_instructions`, `renamed_rungs`). A GSV or SSV of a removed module reads or writes a `SIM_<module>_<attribute>` tag a model can drive. Model files need scripting. Retargeting supports CompactLogix 5380 and ControlLogix 5580 families. Safety logic, motion tags, redundancy and module-bound tasks cannot be retargeted. See [Simulation projects](Simulation-projects).

`remove` unregisters the project and clears its pins. Files remain unless `--delete-tree` is supplied. `--force` permits deletion of files Git cannot recover. History remains. Active downloads block removal.

## project

```text
logicly project [OPTIONS] <COMMAND>
```

### Commands

| Name     | Description                                                                              |
| -------- | ---------------------------------------------------------------------------------------- |
| `list`   | List the registered projects: each source project, with those derived from it beneath it |
| `remove` | Take a project out of the register, which is what undoes an explode. Its tree stays      |
| `sim`    | Rebuild a generated Echo simulation project from its registered parent                   |

## project list

```text
logicly project list [OPTIONS]
```

List the registered projects: each source project, with those derived from it beneath it

## project remove

```text
logicly project remove [OPTIONS] <NAME>
```

Take a project out of the register, which is what undoes an explode. Its tree stays

### Arguments

| Name     | Description                        |
| -------- | ---------------------------------- |
| `<NAME>` | The registered project to take out |

### Options

| Name            | Description                                                                                                                                                               |
| --------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `--delete-tree` | Delete the exploded tree too: only one inside the workspace root, never the root or .logicly/, holding or inside no other project's tree, and not a repository of its own |
| `--force`       | With --delete-tree, delete a tree holding files git cannot bring back                                                                                                     |

## project sim

```text
logicly project sim [OPTIONS] <PARENT>
```

Rebuild a generated Echo simulation project from its registered parent

### Arguments

| Name       | Description                                                                          |
| ---------- | ------------------------------------------------------------------------------------ |
| `<PARENT>` | Registered production controller, or a simulation project to rebuild as it was built |

### Options

| Name                      | Description                                                                                                                                                                |
| ------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `--name <NAME>`           | Simulation controller name (default: &lt;parent&gt;Sim)                                                                                                                    |
| `--model <MODEL>...`      | Model files declaring owned controller tags                                                                                                                                |
| `--processor <PROCESSOR>` | Echo family compactlogix-5380 or controllogix-5580, or one of their catalogs. A family keeps the parent's catalog when it is one, and takes the family's largest otherwise |
| `--revision <REVISION>`   | Processor major.minor revision (no downgrade)                                                                                                                              |
| `--link <MODULE=TARGET>`  | Keep a remote controller module, pointed at a registered target's address: MODULE=TARGET                                                                                   |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
