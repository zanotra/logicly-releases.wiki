# workspace

Create, list or disconnect workspaces.

## Example

```sh
logicly workspace add ./plant --name plant
logicly workspace list
logicly workspace remove plant
logicly workspace remove --gone
```

## What to know

`add` creates missing directories and the workspace register. It preserves existing files. The default name is the directory name. Nested workspaces, the home directory, a name already used for another folder and a name containing `@` are refused.

A git worktree of a held workspace's repository is its checkout and needs no `add`: any command run in it works there. `add` in one answers `holding plant@fix-valve at <root>, a checkout of plant`; `--name` names a workspace, and a checkout is named by its branch. See [Work in a git worktree](Workspaces-and-projects#work-in-a-git-worktree).

`list` answers at once, even just after the daemon starts. A workspace the daemon is still reading is marked `(loading)`, with `"loading": true` in `--json`; a command about that workspace waits for it.

Each workspace's checkouts are listed under it, set in, as git lists them now:

```text
plant              /home/me/plant
  plant@fix-valve  /home/me/plant-fix-valve (loaded)
  plant@review     /home/me/plant-review (detached)
```

`(loaded)` marks one the daemon has taken up, `(detached)` one with a detached HEAD, and `(on <branch>)` a loaded one whose branch has changed since. In `--json` a workspace has `checkouts`, each with `name`, `checkout`, `root`, `branch` (null when detached) and `loaded`. If git cannot list them, the workspace is still listed and a warning on stderr says why.

`remove` disconnects the workspace without deleting its files, and lets its checkouts go with it. It ends runs, sessions, verifications and arms. Downloads or script holds can block removal. Missing folders remain listed as unavailable until explicitly removed; the daemon never removes one itself, since a folder can come back. `remove --gone` removes every workspace whose folder is not there or is not a directory, and lists each with why. One whose folder cannot be inspected is kept, said on stderr, and the command exits 2. See [Workspaces and projects](Workspaces-and-projects).

## workspace

```text
logicly workspace [OPTIONS] <COMMAND>
```

### Commands

| Name                          | Description                                                                                |
| ----------------------------- | ------------------------------------------------------------------------------------------ |
| [`add`](#workspace-add)       | Make a directory a workspace and have the daemon hold it                                   |
| [`list`](#workspace-list)     | The held workspaces, whether each root is there or still loading, and each one's checkouts |
| [`remove`](#workspace-remove) | Let a held workspace go, or every one whose folder is gone                                 |

## workspace add

```text
logicly workspace add [OPTIONS] [DIR]
```

Make a directory a workspace and have the daemon hold it

### Arguments

| Name    | Description                                                        |
| ------- | ------------------------------------------------------------------ |
| `[DIR]` | The workspace directory to create or use (default: this directory) |

### Options

| Name            | Description                                            |
| --------------- | ------------------------------------------------------ |
| `--name <NAME>` | What the daemon calls it (default: the directory name) |

## workspace list

```text
logicly workspace list [OPTIONS]
```

The held workspaces, whether each root is there or still loading, and each one's checkouts

## workspace remove

```text
logicly workspace remove [OPTIONS] [NAME]
```

Let a held workspace go, or every one whose folder is gone. Nothing in a workspace is touched

### Arguments

| Name     | Description                   |
| -------- | ----------------------------- |
| `[NAME]` | The held workspace to release |

### Options

| Name     | Description                                                                  |
| -------- | ---------------------------------------------------------------------------- |
| `--gone` | Release every held workspace whose folder the daemon finds gone, naming each |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
