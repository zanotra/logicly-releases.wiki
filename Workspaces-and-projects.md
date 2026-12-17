# Workspaces and projects

A **workspace** is a folder containing your projects, tests, and target registrations. A **project** is one imported controller program inside that workspace.

```text
plant/
  plc/
    Conveyor/
  .logicly/
  tests/
    specs/
    fragments/
    models/
    layouts/
    parts/
```

## Add a workspace

Choose **Add a workspace** in the viewer (or the header workspace switcher), pick a folder, check the path above the folder list, and click **Add workspace**. Or from a terminal:

```sh
logicly workspace add ./plant --name plant
```

- Missing folders are created; existing files are untouched. If neither `tests/specs/` nor `specs/` exists, Logicly creates `tests/specs/` as the default spec root (other folders are created as needed and referenced by path in `logicly.yaml` or specs).
- The daemon refuses a folder inside a held workspace or containing one. Git worktrees of the same workspace are checkouts, even inside the workspace.
- The daemon remembers workspaces across restarts (disconnected drives show **Unavailable** until their path returns).

## Work in a git worktree

Any Git worktree of a registered workspace's repository is automatically discovered as a **checkout** named `<workspace>@<branch>` (or folder name on detached HEAD):

```sh
git worktree add ../plant-fix-valve -b fix-valve
cd ../plant-fix-valve
logicly validate
```

- Each checkout keeps its own changes, baseline, pins, runs, and history, using the targets committed on its branch. Switch checkouts from the workspace list or the project header menu.
- Checkouts load on demand and unload after 15 minutes idle. Removing the worktree with `git worktree remove` removes the checkout automatically.
- When the main worktree has a register, running a command in another worktree can add the main one and use the other as its checkout. If an inner worktree was registered first on its own, [adding the outer workspace](CLI-workspace#what-to-know) makes the inner one a checkout.

## Add another project

![The plant workspace with Conveyor and two derived projects under unit-bench, each drawn with the derived icon. All projects is selected beside Add a workspace.](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/workspaces.png)

Choose **Add a project** on the workspace row or in the project menu, choose **Import an L5X or ACD**, pick an L5X or ACD from **This computer** or **The server**, use **Change folder** under **Into** to override the default `plc/<project>` folder if needed, and click **Create project**.

If the project already exists, **Review replacement** takes the place of **Create project**. Review opens a separate confirmation for the file you tried and the registered project folder. Changing the file or destination hides the offer and lets you try **Create project** again.

In **Add a workspace**, enter a unique **Name** without `@`. Logicly reserves that character for checkouts. If the folder name contains it, type a name instead of accepting the default.

![Add a project with The server's browser open on a folder of L5X exports, MotorBench.L5X selected](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/add-project-server.png)

Or from the workspace folder:

```sh
logicly explode /path/to/Mixer.L5X
```

- Logicly creates `plc/Mixer/` under the workspace root, even when you run the command from a subfolder. Use `git log -- plc/` or `git diff main -- plc/` to review all imported projects together.
- The destination must be absent or empty. Use `--dest <dir>` to choose another path relative to your current directory or give an absolute path.
- Existing projects stay where they are. Use `--replace` to update a registered tree in place. Choosing a different destination explicitly repoints the registration with a warning.
- If the daemon cannot watch the new folder (for example, Linux inotify limits), the project still registers as **Not watched** and retries automatically.

## Start a new project

To create a blank project through Studio 5000 (requires a Studio-capable engine): click **Add a project > New project**, name the controller, choose a Logix Designer **Revision**, search by catalog number (e.g. `L85` or `5069-L3`), optionally assign a carried [standard](Standards), and click **Create**.

![New project in plant, the Controller list searched for 1756-L8 at v36, listing three catalogs](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/new-project.png)

Or from a terminal:

```sh
logicly project processors --revision 36
logicly project new Line1 --processor 1756-L85E --revision 36
```

Studio saves the project as `<name>.L5X` and Logicly explodes it into `plc/<name>/` by default.

## Projects built from others

Simulations (`logicly project sim`), converted copies, and script-generated trees are **derived projects** registered in machine-local `.logicly/derived/projects.json` (gitignored), keeping committed `.logicly/projects.json` clean.

- Trees exploded inside `.logicly/` or a gitignored folder register as derived automatically; pass `--from <project>` for copies elsewhere:

```sh
logicly convert --project Conveyor --to 38 -o build/Conveyor38.L5X
logicly explode build/Conveyor38.L5X --dest v38/Conveyor38 --from Conveyor
```

- Simulations remember their build flags (`logicly project sim ConveyorSim` rebuilds in place). On a fresh clone, record the build command in [`harness.build`](Files-and-configuration#build-the-harness-project) so commands tell teammates how to build `harness.project`.

### Register a tree a script generates

Register an already-exploded tree without running `explode`:

```sh
logicly project add PumpBench --tree build/unit/PumpBench --generated-by unit-bench
```

`--generated-by` or `--from` registers it as derived; re-running for the same tree replaces its entry in place. See [CLI project](CLI-project).

### A derived project in projects.json

On first load, Logicly automatically moves legacy derived projects from `.logicly/projects.json` into `.logicly/derived/projects.json` and prompts you to commit `.logicly/projects.json`. Any derived project written back into `.logicly/projects.json` later raises a register warning naming the `project add` or `project sim` command to fix it.

## List the projects

```sh
logicly project list
```

```text
NAME              KIND       TREE
Conveyor          source     plc/Conveyor
  ConveyorSim     derived    .logicly/derived/ConveyorSim/tree
  Conveyor38      derived    v38/Conveyor38
Mixer             source     plc/Mixer
unit-bench        generated
  PumpBench       derived    build/unit/PumpBench
    PumpBenchSim  derived    .logicly/derived/PumpBenchSim/tree
```

Pass `--sources` to list source projects alone. When a workspace has derived projects, choose **Sources only** or **All projects** in the viewer. You can also toggle **Show derived projects** in the project menu or **Settings > Appearance**. You can still open hidden projects by name and check them.

The project menu lists the current checkout’s projects and highlights the open one, even when hidden by the filter. A copy icon marks a derived project. If its tree fails to load, the icon turns amber and the menu shows **Unreadable**.

## Replace a project with a newer backup

Overwrite an existing Logix tree with a fresh L5X or ACD export so [Review](Review-changes) diffs the backup against your last commit:

1. Choose **Replace** from the project's breadcrumb menu (or pick an already-registered export in **Add a project**).
2. Select the file, review any uncommitted-file warnings, and click **Replace**.

Or from a terminal:

```sh
logicly explode /path/to/Conveyor-site.L5X --replace Conveyor
```

- Uncommitted or untracked files in the old tree block replacement unless `--force` is passed (which discards edits Git cannot recover). Active downloads block replacement; active verifications, ACD implodes, and conversions for the project are cancelled first.
- Renamed controllers update their registration and keep pins; pins and watched tags missing from the new tree are cleared and listed.
- Micro800 projects have no **Replace** (`--replace` refuses them by name). Rebuild simulations with `logicly project sim`.

![The project menu highlights PumpBench and offers Replace PumpBench between Add a project and Remove](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/replace-project-menu.png)

## Select the right project

CLI commands resolve the project in this order:

1. `--project <name>`.
2. The Logix tree or [Micro800](Micro800-projects) folder containing your current directory.
3. The only registered project in the workspace.

```sh
cd plant/plc/Conveyor && logicly validate
# or from anywhere in the workspace:
logicly validate --project Conveyor
```

## Remove a project

Choose **Remove** from the project menu, or:

```sh
logicly project remove Conveyor
```

Removes the registration and pins while keeping files and history. Add `--delete-tree` (or check the viewer's deletion box) to delete the folder (`--force` to delete files Git cannot recover). Blocked by active downloads; cancels active verifications.

## Disconnect a workspace

```sh
logicly workspace remove plant
```

Unregisters the workspace without deleting files (ending active runs, sessions, verifications, and arms; blocked by active downloads or script holds on the workspace or its checkouts).

- On Windows, run `logicly stop` before renaming or moving a held workspace folder (file watching otherwise causes `Access is denied`).
- Run `logicly workspace remove --gone` to unregister all workspaces whose folders no longer exist (uninspectable folders are kept and exit `2`).

[Workspace commands](CLI-workspace) · [Project commands](CLI-project) · [Files and configuration](Files-and-configuration)
