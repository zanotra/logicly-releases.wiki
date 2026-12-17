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

- **`list` (offline):** Lists source projects with derived projects beneath each, then `--generated-by` groups. `--sources` hides derived projects; `--json` outputs `registry`, `derivedRegistry`, and `projects` (with `derived`, `parent`, `group`, `simulation`) and refuses `--sources`. Commands reading the register warn on stderr if a derived project is still in committed `.logicly/projects.json`.
- **`new` & `processors`:** Require a Studio-capable engine (otherwise `capability_absent`). `processors` lists valid catalogs for `--revision` (default: newest Studio on the engine). `new` creates and explodes the controller project (defaulting to `plc/<controller>/` under the workspace root unless `--dest`, initializing Git unless `--no-git`, optionally assigning a carried `--standard`). See [Start a new project](Workspaces-and-projects#start-a-new-project).
- **`add`:** Registers an already-exploded tree without running explode. Uses `.logicly/derived/projects.json` when `--from`, `--generated-by`, `.logicly/`, or a gitignored folder is given, otherwise `.logicly/projects.json`. Re-running for the same tree replaces its entry (`replaced` in JSON); a conflicting tree for the same name is refused.
- **`sim`:** Creates or rebuilds a derived Echo simulation under `.logicly/derived/<name>` (recorded in `.logicly/derived/projects.json`). Pass the simulation's own name to rebuild with saved options, or pass `harness.project` on a fresh clone to build from [`harness.build`](Files-and-configuration#build-the-harness-project). JSON includes `unsealed` (safety copies) and `renamed_instructions`/`renamed_rungs` (rev 36+). Derivation/validation refusals keep the previous build; read post-install errors before relying on the copy. See [Simulation projects](Simulation-projects).
- **`remove`:** Unregisters the project and clears its pins while keeping files and history. Pass `--delete-tree` to remove files (`--force` to remove files Git cannot recover). Refused during active downloads.

## project

```text
logicly project [OPTIONS] <COMMAND>
```

### Commands

| Name                                | Description                                                                        |
| ----------------------------------- | ---------------------------------------------------------------------------------- |
| [`list`](#project-list)             | List the registered projects                                                       |
| [`add`](#project-add)               | Register a tree a script generated or converted, exploding nothing                 |
| [`new`](#project-new)               | Have Studio make a new project for a controller, and explode it into the workspace |
| [`processors`](#project-processors) | List the controllers Studio can make a new project for at a revision               |
| [`remove`](#project-remove)         | Take a project out of the register, which is what undoes an explode                |
| [`sim`](#project-sim)               | Rebuild a generated Echo simulation project from its registered parent             |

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
| `--dest <DEST>`         | Where the tree goes (default: plc/&lt;controller&gt; under the workspace root)                                                                                      |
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
