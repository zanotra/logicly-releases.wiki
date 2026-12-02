# Workspaces and projects

A **workspace** is a folder containing your projects, tests and target registrations.
A **project** is one imported controller program inside that workspace.

```text
plant/
  Conveyor/
  .logicly/
  tests/
    specs/
    fragments/
    models/
```

## Add a workspace

Choose **Add a workspace** in the viewer: on the list of workspaces, or in the workspace switcher in the header. Pick the folder in the server's file browser, then choose **Add workspace**. Or:

```sh
logicly workspace add ./plant --name plant
```

Missing folders are created. Existing files stay in place.
The workspace name appears in viewer URLs.
Do not nest one workspace inside another.

The daemon remembers workspaces across restarts.
After a restart the list shows every workspace at once, and one the daemon is still reading says **Loading** until its projects appear.
A disconnected drive appears as **Unavailable** on the list of workspaces, with the reason under its name, until its path returns, and cannot take a new project until then.

## Work in a git worktree

A git worktree of a workspace's repository is a **checkout** of that workspace. You do not add it: once the workspace is added, every other worktree that has the workspace in it is listed under it.

```sh
git worktree add ../plant-fix-valve -b fix-valve
cd ../plant-fix-valve
logicly validate
```

The checkout is called `plant@fix-valve`: the workspace's name, `@`, and the branch. A worktree with a detached HEAD is called by its folder's name. That name goes wherever a workspace's does: viewer URLs, `logicly status` and `logicly workspace list`.

On the list of workspaces, a workspace's checkouts are rows under its projects, each with its folder. In a project, the header names the checkout you are on after the workspace, and its menu switches to another on the same project.

A checkout has its own changes, baseline, pins, runs and history, kept in its own folder. Its targets are the ones its branch has committed.

The server loads a checkout when a command runs in it or a page opens it, and lets it go after fifteen minutes with no use and nothing running. **Loaded** marks the ones it has now. A checkout keeps the name it was loaded under: if you switch its branch, the list says **On** and the new branch until it is let go.

Removing the worktree with `git worktree remove` removes the checkout. There is nothing to remove in Logicly.

If you run a command in a worktree before its workspace is added, the repository's main worktree is added as the workspace and the worktree becomes its checkout.

## Add another project

![The list of workspaces, one workspace's panel holding Conveyor and Mixer, with the standard it carries and the plus that adds a project on its header](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/workspaces.png)

On the list of workspaces, each workspace is a panel listing its projects. Choose the plus on the workspace's header, or **Add a project** from the project's breadcrumb menu. Choose the L5X or ACD from **This computer**, or browse **The server** for it: the server's browser lists folders and the L5X and ACD files in them, with their sizes. Then choose **Explode**.

The tree goes into a folder named after the controller, in the workspace. To put it somewhere else, choose **Change** beside **Into** and name the folder: relative to the workspace, or an absolute path. **Default** goes back to the controller's name.

![Add a project with The server's browser open on a folder of L5X exports, MotorBench.L5X selected](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/add-project-server.png)

From the workspace folder:

```sh
logicly explode /path/to/Mixer.L5X
```

The project name comes from the controller name in the export.
Use a distinct controller name for each project in a workspace.
Importing the same name into another folder repoints the register at the new folder and reports a warning.
If the server cannot watch the new tree, the project is still added, and the page you land on says why it is not watched yet. The side panel's **Project** view and the status bar say **Not watched**. The server tries again every few seconds, and the page shows the project once it can.

The destination must be empty. Import does not merge into an existing tree.

## Projects built from others

A simulation that `logicly project sim` builds, a copy made from another project, and a tree a script generates are derived projects.
They are registered in `.logicly/derived/projects.json`, which stays on your machine, so building them never changes the committed `.logicly/projects.json`.

A tree you explode inside `.logicly/` or into a folder Git ignores is registered as derived.
For a copy kept anywhere else, name the project it was made from with `--from`:

```sh
logicly convert --project Conveyor --to 38 -o build/Conveyor38.L5X
logicly explode build/Conveyor38.L5X --dest v38/Conveyor38 --from Conveyor
```

A simulation records everything its build was asked for, so `logicly project sim ConveyorSim` rebuilds it as it was.
A fresh clone has no derived projects until you build them. `logicly.yaml`'s `harness.project` can name one before then; a command that needs it says to build it first.

## List the projects

```sh
logicly project list
```

```text
NAME             KIND     TREE
Conveyor         source   Conveyor
  ConveyorSim    derived  .logicly/derived/ConveyorSim/tree
  Conveyor38     derived  v38/Conveyor38
Mixer            source   Mixer
```

Each source project comes first, with the projects derived from it indented beneath it.
The list of workspaces and the project menu show them the same way, each derived project marked **Derived**.

## Replace a project with a newer backup

When you take a fresh export or ACD backup from site, put it in place of the project's tree rather than beside it.
What it changed then shows against your last commit.

1. Choose **Replace** from the project's breadcrumb menu.
2. Choose the file, from **This computer** or by browsing **The server**.
3. Read what replacing takes: the tree's folder and file count, files git cannot bring back, and any verification it stops.
4. Choose **Replace**.

The viewer opens the project's [Review page](Review-changes), showing what changed.
If you choose **Add a project** with a backup of a project already in the workspace, the dialog offers **Replace** with the same file.

From the command line:

```sh
logicly explode /path/to/Conveyor-site.L5X --replace Conveyor
```

Uncommitted or untracked files in the old tree block the replacement; commit them, or add `--force` to lose them.
A controller renamed since registers the project under its new name, and its pins follow.
Pins and watched tags the new tree no longer has are cleared, and the result lists them.
A download of the project blocks the replacement until it finishes.
A Micro800 project has no explode or implode, so it has no **Replace**, and `--replace` refuses it by name.

![The project menu with Replace Conveyor between Add a project and Remove](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/replace-project-menu.png)

## Select the right project

A command works in the workspace whose folder holds your current directory, and chooses a project in this order:

1. The name supplied with `--project`.
2. The project containing your current directory: a Logix project's tree, or a [Micro800 project](Micro800-projects)'s folder, the one holding its solution, or any folder in it.
3. The only registered project in the workspace.

So in a workspace of several projects, run commands from inside the project's folder and leave `--project` off:

```sh
cd plant/Conveyor
logicly validate
```

From anywhere else in such a workspace, the command asks you to name one:

```sh
logicly validate --project Conveyor
```

The viewer's breadcrumb menus switch workspaces, checkouts and projects.

## Remove a project

Choose **Remove** from the project's breadcrumb menu, or:

```sh
logicly project remove Conveyor
```

This removes the registration and its pins. The project folder and recorded history remain.

To delete the folder too, select the viewer's deletion checkbox or use `--delete-tree`.
Logicly refuses to delete uncommitted or untracked files unless `--force` is also supplied.
Read the named directory and file counts before confirming.

Active downloads block removal. A project verification is cancelled when its project is removed.

## Disconnect a workspace

```sh
logicly workspace remove plant
```

This removes the workspace from the daemon without deleting its files.
Runs, simulations, verifications and arms end first.
Downloads and controller holds owned by scripts can block removal until they finish.
Its checkouts are let go with it, and one of them with a download or a hold blocks the removal too.

A workspace whose folder has gone stays listed as **Unavailable** until you remove it: the server never removes one itself, since a folder on a disconnected drive or share comes back.
To remove every workspace whose folder is gone:

```sh
logicly workspace remove --gone
```

It lists each workspace it removed and why its folder counts as gone.
A workspace whose folder the server cannot inspect is kept, with the reason, and the command exits `2`.

[Workspace commands](CLI-workspace) · [Project commands](CLI-project) · [Files and configuration](Files-and-configuration)
