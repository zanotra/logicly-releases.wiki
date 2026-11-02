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

Use **Add workspace** in the viewer, or:

```sh
logicly workspace add ./plant --name plant
```

Missing folders are created. Existing files stay in place.
The workspace name appears in viewer URLs.
Do not nest one workspace inside another.

The daemon remembers workspaces across restarts.
A disconnected drive appears as **unavailable** until its path returns.

## Add another project

From the workspace folder:

```sh
logicly explode /path/to/Mixer.L5X
```

The project name comes from the controller name in the export.
Use a distinct controller name for each project in a workspace.
Importing the same name into another folder repoints the register at the new folder and reports a warning.

The destination must be empty. Import does not merge into an existing tree.

## Replace a project with a newer backup

When you take a fresh export or ACD backup from site, put it in place of the project's tree rather than beside it.
What it changed then shows against your last commit.

1. Choose **Replace** from the project's breadcrumb menu.
2. Choose the file, from this computer or by its path on the server's machine.
3. Read what replacing takes: the tree's folder and file count, files git cannot bring back, and any verification it stops.
4. Choose **Replace**.

The viewer opens the project's [Review page](Review-changes), showing what changed.
If you choose **Add a project** with a backup of a project already in the workspace, the page offers **Replace** with the same file.

From the command line:

```sh
logicly explode /path/to/Conveyor-site.L5X --replace Conveyor
```

Uncommitted or untracked files in the old tree block the replacement; commit them, or add `--force` to lose them.
A controller renamed since registers the project under its new name, and its pins follow.
Pins and watched tags the new tree no longer has are cleared, and the result lists them.
A download of the project blocks the replacement until it finishes.

![The project menu with Replace Conveyor between Add a project and Remove](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/replace-project-menu.png)

## Select the right project

Commands choose a project in this order:

1. The name supplied with `--project`.
2. The project tree containing your current directory.
3. The only registered project in the workspace.

When more than one project matches, the command asks you to name one:

```sh
logicly validate --project Conveyor
```

The viewer's breadcrumb menus switch workspaces and projects.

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

[Workspace commands](CLI-workspace) · [Project commands](CLI-project) · [Files and configuration](Files-and-configuration)
