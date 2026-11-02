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
Importing the same name again repoints the register at the new folder and reports a warning.

The destination must be empty. Import does not merge into an existing tree.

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
