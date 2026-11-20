# workspace

Create, list or disconnect workspaces.

## Example

```sh
logicly workspace add ./plant --name plant
logicly workspace list
logicly workspace remove plant
```

## What to know

`add` creates missing directories and the workspace register. It preserves existing files. The default name is the directory name. Nested workspaces, the home directory and a name already used for another folder are refused.

`list` answers at once, even just after the daemon starts. A workspace the daemon is still reading is marked `(loading)`, with `"loading": true` in `--json`; a command about that workspace waits for it.

`remove` disconnects the workspace without deleting its files. It ends runs, simulations, verifications and arms. Downloads or script holds can block removal. Missing folders remain listed as unavailable until explicitly removed. See [Workspaces and projects](Workspaces-and-projects).

## workspace

```text
logicly workspace [OPTIONS] <COMMAND>
```

### Commands

| Name     | Description                                                          |
| -------- | -------------------------------------------------------------------- |
| `add`    | Make a directory a workspace and have the daemon hold it             |
| `list`   | The held workspaces, and whether each root is there or still loading |
| `remove` | Let a held workspace go. Nothing in the workspace is touched         |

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

The held workspaces, and whether each root is there or still loading

## workspace remove

```text
logicly workspace remove [OPTIONS] <NAME>
```

Let a held workspace go. Nothing in the workspace is touched

### Arguments

| Name     | Description                   |
| -------- | ----------------------------- |
| `<NAME>` | The held workspace to release |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
