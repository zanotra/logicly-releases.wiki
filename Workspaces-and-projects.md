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

## Add another project

![The list of workspaces, one workspace's panel holding Conveyor and Mixer, with the plus that adds a project on its header](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/workspaces.png)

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

A workspace whose folder has gone stays listed as **Unavailable** until you remove it: the server never removes one itself, since a folder on a disconnected drive or share comes back.
To remove every workspace whose folder is gone, such as checkouts deleted after their work was done:

```sh
logicly workspace remove --gone
```

It lists each workspace it removed and why its folder counts as gone.
A workspace whose folder the server cannot inspect is kept, with the reason, and the command exits `2`.

[Workspace commands](CLI-workspace) · [Project commands](CLI-project) · [Files and configuration](Files-and-configuration)
