# explode

Import an L5X or ACD as an editable project folder.

## Example

```sh
logicly workspace add ./plant
cd plant
logicly explode /path/to/Conveyor.L5X
```

## What to know

Create the workspace first. The default destination is the controller name from the file. The destination must be empty.

Outside an existing Git repository, explode creates a repository and initial commit when Git and your author identity are available. A Git failure leaves the imported project usable and reports how to finish setup. `--no-git` skips repository creation.

ACD import needs a Windows engine with Studio and its SDK. Importing an already registered controller name repoints that project at the new folder and reports a warning. It does not merge the two trees.

See [First project](First-project) and [Workspaces and projects](Workspaces-and-projects).

## explode

```text
logicly explode [OPTIONS] <file>
```

### Arguments

| Name     | Description               |
| -------- | ------------------------- |
| `<file>` | The L5X or ACD to explode |

### Options

| Name            | Description                                                                                                                                                         |
| --------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `--dest <DEST>` | Where the tree goes (default: a directory named after the project)                                                                                                  |
| `--no-git`      | Leave a workspace no repository holds without one. By default such a workspace is made a repository at its root, with the register and the tree as its first commit |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
