# explode

Import an L5X or ACD as an editable project folder.

## Example

```sh
logicly workspace add ./plant
cd plant
logicly explode /path/to/Conveyor.L5X
```

## What to know

Progress goes to stderr: where the job waits its turn and each stage Studio reaches. See [When Studio is busy](Studio-operations#when-studio-is-busy).

A source-protected add-on instruction or routine is imported as Studio exported it, its logic encoded. See [Source-protected logic](Browse-a-project#source-protected-logic).

Create the workspace first. The default destination is the controller name from the file. The destination must be empty.

Errors validation finds in the file are ones Studio wrote, so they are recorded as accepted and stop nothing: the report says how many on an `Accepted:` line, and `--json` as `accepted`. See [Findings Studio accepted](Validate-and-export#findings-studio-accepted).

A file Studio exported for one add-on instruction explodes as a project of its own, named after the instruction, holding the instruction and the add-on instructions and data types it carries. It implodes to the same kind of file. See [Export one add-on instruction](Validate-and-export#export-one-add-on-instruction).

Outside an existing Git repository, explode creates a repository and initial commit when Git and your author identity are available. A Git failure leaves the imported project usable and reports how to finish setup. `--no-git` skips repository creation.

If the daemon cannot start watching the new tree, explode still succeeds: the project is written and registered, and a warning says why it is not watched, such as Linux's limit on inotify instances (`/proc/sys/fs/inotify/max_user_instances`). Until the daemon can watch it, the project stays registered and a command that reads it says why; the daemon tries again every few seconds. `--json` reports the reason as `unwatchedTree`. A replacement reports it the same way.

A tree exploded inside `.logicly/` or into a folder Git ignores is a derived project, registered in `.logicly/derived/projects.json` rather than the committed `.logicly/projects.json`; the report's `Registry:` line names the file. `--from <project>` registers the tree as derived from that registered project wherever it goes, as for a copy `logicly convert` wrote. A tree a script already exploded is registered with [`logicly project add`](CLI-project) instead, which explodes nothing. See [Projects built from others](Workspaces-and-projects#projects-built-from-others).

ACD import needs a Windows engine with Studio and its SDK. Importing an already registered controller name into another folder repoints that project at the new folder and reports a warning. It does not merge the two trees.

## Replace a project with a newer backup

A newer export or ACD backup of a project you already exploded goes in place of its tree with `--replace`:

```sh
logicly explode /path/to/Conveyor-site.L5X --replace Conveyor
```

The new tree is written in the old tree's folder, so `logicly changes` and the viewer's [Review page](Review-changes) show what the backup changed against the last commit. A plain explode of that file is refused, and the error names the `--replace` command to run.

- The old tree's files that git cannot bring back are counted first. The replacement is refused while there are any; commit them, or add `--force` to lose them.
- If the controller was renamed, the project is registered under its new name, and its pins follow it. A name another project is registered under is refused.
- Pins whose rung, tag or routine the new tree no longer has are cleared, and so are watched tags that no project declares any more. The output lists each one.
- The project's verifications and ACD implodes and converts are stopped first. A download of it refuses the replacement until it ends.
- A simulation project is rebuilt with `logicly project sim`, not replaced.
- A [Micro800 project](Micro800-projects) has no explode or implode, so it is refused by name and its folder is left as it was.
- `--replace` takes no `--dest`. Inside an existing repository nothing is committed; in a workspace with none, a repository is made as for any explode unless `--no-git` is given.

In the viewer, choose **Replace** from the project's breadcrumb menu. See [Workspaces and projects](Workspaces-and-projects#replace-a-project-with-a-newer-backup).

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

| Name                  | Description                                                                                                                                                                                                                                                             |
| --------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `--dest <DEST>`       | Where the tree goes (default: a directory named after the project)                                                                                                                                                                                                      |
| `--no-git`            | Leave a workspace no repository holds without one. By default such a workspace is made a repository at its root, with the register and the tree as its first commit                                                                                                     |
| `--replace <project>` | Replace this registered project's tree with the file's, in the same directory: for a newer backup of the same project, whose controller may since have been renamed                                                                                                     |
| `--force`             | With `--replace`, replace a tree holding files git cannot bring back                                                                                                                                                                                                    |
| `--from <project>`    | The registered project this file was made from, as a copy `logicly convert` wrote: the project is registered as derived from it, in .logicly/derived/projects.json, which git leaves alone. A tree put inside .logicly/ or a folder git ignores is registered there too |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
