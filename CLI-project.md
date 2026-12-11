# project

List a workspace's projects, have Studio make a new one, register a tree a script generated, create a simulation copy or remove a project from a workspace.

## Example

```sh
logicly project list
logicly project list --sources
logicly project processors --revision 36
logicly project new Line1 --processor 1756-L85E --revision 36
logicly project add PumpBench --tree build/unit/PumpBench --generated-by unit-bench
logicly project sim Conveyor --name ConveyorSim --processor controllogix-5580 --revision 38.11
logicly project sim ConveyorSim
logicly project remove ConveyorSim
```

## What to know

`list` reads the register without a daemon. It lists each source project with the projects derived from it indented beneath it, marked `derived`, then each `--generated-by` label as a row of kind `generated` with the projects it generated beneath it, then the other derived projects. `--sources` lists the source projects alone. `--json` gives `registry` and `derivedRegistry`, the two register files, and every project in the same order, each with `derived` and, where known, `parent`, `group` (the label it is listed under) or `simulation`; it refuses `--sources`. See [Projects built from others](Workspaces-and-projects#projects-built-from-others).

`new` has Studio make a project for the controller named, at the `--processor` catalog and the `--revision` major (default: the newest Studio the engine has), then explodes the L5X Studio saved as [`explode`](CLI-explode) does: into a directory named after the controller unless `--dest`, registered with `<name>.L5X` as its source, and committed as the first commit of a workspace no repository holds unless `--no-git`. It prints `explode`'s lines with `Processor` and `Revision` in place of `Source`; `--json` gives `processor` and `revision`. It needs an engine session that can drive Studio and is refused `capability_absent` without one. Studio judges the catalog and the revision, and refuses one it does not take in its own words, adding nothing. `--standard` writes the project to a [standard](Standards) the workspace carries, on its entry in `.logicly/projects.json`. A name already registered, one Logix does not take for a controller, or a standard the workspace does not carry is refused before Studio is asked. See [Start a new project](Workspaces-and-projects#start-a-new-project).

`processors` lists the catalogs `new` takes, one a line: what Studio lists at `--revision`, or at the newest it has, in its order. `--json` gives `revision` and `processors`, each with its `catalog`. It needs the same engine session as `new`.

`add` registers a tree already exploded, as a script that generated or converted it does, and explodes nothing. The tree must hold the controller named. Without `--source`, the source is the `.L5X` beside the tree and named after it. `--from` or `--generated-by`, or a tree inside `.logicly/` or in a folder Git ignores, registers it as derived, in `.logicly/derived/projects.json`; otherwise it is a source project, in `.logicly/projects.json`. The output names the register file. The same tree added again replaces its own entry (`replaced` in JSON); a project of that name at another tree is refused. See [Register a tree a script generates](Workspaces-and-projects#register-a-tree-a-script-generates).

A command that reads the register warns on stderr of each derived project registered in `.logicly/projects.json`, naming the `project add` or `project sim` command that registers it where it belongs.

`sim` registers the simulation in `.logicly/derived/projects.json`, which stays on your machine, with everything the build was asked for. Naming the simulation instead of its parent rebuilds it as it was last built. Naming the project `logicly.yaml`'s `harness.project` names, before this machine has built it, builds it as [`harness.build`](Files-and-configuration#build-the-harness-project) says.

`sim` creates or rebuilds `.logicly/derived/<name>` and its L5X. It removes physical I/O modules and redirects supported module references to generated controller tags. Derivation and validation refusals preserve the previous build. A post-install error can leave the new build in place; read the reported paths and recovery message.

`--link` keeps a remote controller module, so two simulation projects on Echo exchange produced and consumed tags. A safety controller keeps its safety logic: a test writes each safety input through a standard tag, and the copy clears the parent's safety lock and signature and says so (`unsealed` in JSON output). A copy at revision 36 or later gets the current spelling of every instruction Logix renamed, and says how many (`renamed_instructions`, `renamed_rungs`). A GSV or SSV of a removed module reads or writes a `SIM_<module>_<attribute>` tag a model can drive. Model files need scripting. Retargeting supports CompactLogix 5380 and ControlLogix 5580 families. Safety logic, motion tags, redundancy and module-bound tasks cannot be retargeted. See [Simulation projects](Simulation-projects).

`remove` unregisters the project from whichever register file holds it, names that file, and clears its pins. Files remain unless `--delete-tree` is supplied. `--force` permits deletion of files Git cannot recover. History remains. Active downloads block removal.

## project

```text
logicly project [OPTIONS] <COMMAND>
```

### Commands

| Name         | Description                                                                                                                                     |
| ------------ | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| `list`       | List the registered projects: each source project, with those derived from it beneath it, then each script's generated projects under its label |
| `add`        | Register a tree a script generated or converted, exploding nothing                                                                              |
| `new`        | Have Studio make a new project for a controller, and explode it into the workspace                                                              |
| `processors` | List the controllers Studio can make a new project for at a revision                                                                            |
| `remove`     | Take a project out of the register, which is what undoes an explode. Its tree stays                                                             |
| `sim`        | Rebuild a generated Echo simulation project from its registered parent                                                                          |

## project list

```text
logicly project list [OPTIONS]
```

List the registered projects: each source project, with those derived from it beneath it, then each script's generated projects under its label

### Options

| Name        | Description                                                                                                                                                   |
| ----------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `--sources` | Only the source projects, the ones the repository holds. `--json` lists every project, each with its derived flag, parent and group, so it takes no --sources |

## project add

```text
logicly project add [OPTIONS] --tree <DIR> <NAME>
```

Register a tree a script generated or converted, exploding nothing

### Arguments

| Name     | Description                                                          |
| -------- | -------------------------------------------------------------------- |
| `<NAME>` | The controller the tree holds, which the project is registered under |

### Options

| Name                     | Description                                                                                                                                                           |
| ------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `--tree <DIR>`           | The directory the project was exploded into                                                                                                                           |
| `--source <FILE>`        | The file the tree was made from (default: the .L5X beside the tree and named after it)                                                                                |
| `--from <PROJECT>`       | The registered project it was made from, which registers it as derived from that one                                                                                  |
| `--generated-by <LABEL>` | The label of the script that generated it, which registers it as derived and lists it in that label's group. A tree in a folder git ignores is derived without either |

## project new

```text
logicly project new [OPTIONS] --processor <CATALOG> <NAME>
```

Have Studio make a new project for a controller, and explode it into the workspace

### Arguments

| Name     | Description                                                  |
| -------- | ------------------------------------------------------------ |
| `<NAME>` | The controller's name, which the project is registered under |

### Options

| Name                    | Description                                                                                                                                                         |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `--processor <CATALOG>` | The controller's catalog number, as `logicly project processors` lists them: 1756-L85E                                                                              |
| `--revision <MAJOR>`    | The Logix Designer major revision to make it at, such as 38 (default: the newest the engine has installed)                                                          |
| `--dest <DEST>`         | Where the tree goes (default: a directory named after the controller)                                                                                               |
| `--standard <NAME>`     | A standard this workspace carries, to write the project to (default: none). `logicly standard list` names those it carries                                          |
| `--no-git`              | Leave a workspace no repository holds without one. By default such a workspace is made a repository at its root, with the register and the tree as its first commit |

## project processors

```text
logicly project processors [OPTIONS]
```

List the controllers Studio can make a new project for at a revision

### Options

| Name                 | Description                                                                                          |
| -------------------- | ---------------------------------------------------------------------------------------------------- |
| `--revision <MAJOR>` | The Logix Designer major revision to list, such as 38 (default: the newest the engine has installed) |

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
