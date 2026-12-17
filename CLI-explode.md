# explode

Import an L5X or ACD as an editable project folder.

## Example

```sh
logicly workspace add ./plant
cd plant
logicly explode /path/to/Conveyor.L5X
```

## What to know

- **Destination & Git:** Create the workspace first. The default is `plc/<project>/` under the workspace root. Use `--dest` for another path. The destination must be absent or empty. Outside an existing Git repo, `explode` initializes Git and makes an initial commit (skip with `--no-git`).
- **ACD & special exports:** ACD files require a Studio-capable Windows engine (progress streams to stderr; see [When Studio is busy](Studio-operations#when-studio-is-busy)). Single add-on instruction exports explode as standalone projects named after the instruction ([Export one add-on instruction](Validate-and-export#export-one-add-on-instruction)). Source-protected logic is preserved encoded ([Source-protected logic](Browse-a-project#source-protected-logic)).
- **Accepted findings & derived registration:** Validation errors already present in Studio's export are recorded as accepted (`Accepted:` / JSON `accepted`) and do not block work ([Findings Studio accepted](Validate-and-export#findings-studio-accepted)). Trees exploded inside `.logicly/`, a gitignored folder, or with `--from <project>` register in `.logicly/derived/projects.json`.
- **Watcher failure (`unwatchedTree`):** If the daemon cannot watch the new tree (for example, Linux inotify limit `/proc/sys/fs/inotify/max_user_instances`), `explode` still succeeds with a warning (JSON `unwatchedTree`) and the daemon retries watching automatically.

## Replace a project with a newer backup

```sh
logicly explode /path/to/Conveyor-site.L5X --replace Conveyor
```

Overwrites the existing tree in place so [Review](Review-changes) and `logicly changes` diff the backup against your last commit. Refuses uncommitted/untracked files unless `--force` (which discards unrecoverable edits), cancels active verifications, ACD implodes, and conversions, blocks during active downloads, refuses `--dest`, and refuses Micro800 projects (rebuild simulations with `logicly project sim` instead). See [Replace a project with a newer backup](Workspaces-and-projects#replace-a-project-with-a-newer-backup).

## explode

```text
logicly explode [OPTIONS] <file>
```

### Arguments

| Name     | Description               |
| -------- | ------------------------- |
| `<file>` | The L5X or ACD to explode |

### Options

| Name                  | Description                                                                                                                                                                                                                                                             |
| --------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `--dest <DEST>`       | Where the tree goes (default: plc/&lt;project&gt; under the workspace root)                                                                                                                                                                                             |
| `--no-git`            | Leave a workspace no repository holds without one. By default such a workspace is made a repository at its root, with the register and the tree as its first commit                                                                                                     |
| `--replace <project>` | Replace this registered project's tree with the file's, in the same directory: for a newer backup of the same project, whose controller may since have been renamed                                                                                                     |
| `--force`             | With `--replace`, replace a tree holding files git cannot bring back                                                                                                                                                                                                    |
| `--from <project>`    | The registered project this file was made from, as a copy `logicly convert` wrote: the project is registered as derived from it, in .logicly/derived/projects.json, which git leaves alone. A tree put inside .logicly/ or a folder git ignores is registered there too |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
