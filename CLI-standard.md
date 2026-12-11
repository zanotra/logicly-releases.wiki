# standard

The standards in your library and the ones a workspace carries, which standard each project is written to, bringing one in from your library and saving one back.

## Example

```sh
logicly standard list
logicly standard use line --project Conveyor
logicly standard show --project Conveyor
logicly standard save line
```

## What to know

A standard is a folder named for it, of `rules.yaml`, `conventions.md` and an optional `ref/`; see [Standards](Standards). Your library is in Logicly's data directory (`~/.logicly/data/standards`, `%LOCALAPPDATA%\logicly\standards`) and keeps the latest version of each standard. A workspace carries its own in `.logicly/standards/<name>/`, and each project's entry in `.logicly/projects.json` names the one it is written to.

`use` brings the standard into the workspace and writes projects to it: every source project, or each named with `--project`. Where the workspace carries none of its name, it copies the library's in. Where the library holds a later version, it replaces the workspace's whole and lists what changed, with the lines its `conventions.md` adds and takes out; otherwise it keeps the workspace's, which is its own to edit. A project made from another follows that one's and cannot be named. `unset` clears the selected projects' standard assignments. Commit `.logicly/standards` and `.logicly/projects.json` after either.

`save` copies the workspace's standard into your library as the version its `rules.yaml` names. It refuses the version the library holds with other content, saying to raise the version in `rules.yaml`, and a version older than the library's. `remove` takes a standard out of the workspace, and is refused while a project is written to it, naming each.

`show` with no name, in a workspace, prints what a check holds the project to: the standard it is written to and its folder, the library's later version where it holds one, every rule the check runs or leaves out with its severity and where that comes from, the documents its conventions cite, and then the conventions themselves. A rule's severity comes from the standard, Logicly's default, or the strict profile, and the project's suppressions of it in `.logicly/suppressions.json` are listed under it. If none is assigned, it prints `Standard: None` and lists the applicable rules. An assigned standard that cannot be read gives an error. This is what your coding agent reads before it writes logic. `show` with a name prints that standard, the workspace's where it carries it, else your library's, its rules as written over Logicly's defaults.

The rules read in the words of the project's vendor: a Micro800 project's say variable where a Logix project's say tag, and leave out what a Micro800 project has none of. `--project` names the project; without it, `show` takes the one the working directory is in, or the workspace's only one.

`list` and `show` read the files, and with a name work outside a workspace. `use`, `unset`, `save` and `remove` go through the daemon, which they start where none runs, so a person in the viewer and an agent at the command line never write the register over each other.

## standard

```text
logicly standard [OPTIONS] <COMMAND>
```

### Commands

| Name     | Description                                                                                                                                                                                                                                                   |
| -------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `list`   | The standards in your library, and the ones this workspace carries with the projects written to each                                                                                                                                                          |
| `show`   | The standard a project is written to: every rule a check holds it to and where each one's severity comes from, the documents its conventions cite, then the conventions. With a name, that standard: the workspace's where it carries it, else your library's |
| `use`    | Bring a standard from your library into this workspace and write projects to it: every project the repository holds, or those named                                                                                                                           |
| `unset`  | Clear the standard for every project the repository holds, or those named                                                                                                                                                                                     |
| `save`   | Copy this workspace's standard into your library, as the version its rules.yaml names                                                                                                                                                                         |
| `remove` | Take a standard out of this workspace, once no project is written to it                                                                                                                                                                                       |

## standard list

```text
logicly standard list [OPTIONS]
```

The standards in your library, and the ones this workspace carries with the projects written to each

## standard show

```text
logicly standard show [OPTIONS] [NAME]
```

The standard a project is written to: every rule a check holds it to and where each one's severity comes from, the documents its conventions cite, then the conventions. With a name, that standard: the workspace's where it carries it, else your library's

### Arguments

| Name     | Description                                                                                          |
| -------- | ---------------------------------------------------------------------------------------------------- |
| `[NAME]` | A standard this workspace carries or your library holds (default: the one the project is written to) |

### Options

| Name                  | Description                                                                                                                                               |
| --------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `--project <PROJECT>` | The project whose standard to show and whose vendor's words the rules read in (default: the one the working directory is in, or the workspace's only one) |

## standard use

```text
logicly standard use [OPTIONS] <NAME>
```

Bring a standard from your library into this workspace and write projects to it: every project the repository holds, or those named

### Arguments

| Name     | Description                                               |
| -------- | --------------------------------------------------------- |
| `<NAME>` | A standard in your library, or one this workspace carries |

### Options

| Name                   | Description                                                                             |
| ---------------------- | --------------------------------------------------------------------------------------- |
| `--project <PROJECTS>` | A project to write to it; repeat for more (default: every project the repository holds) |

## standard unset

```text
logicly standard unset [OPTIONS]
```

Clear the standard for every project the repository holds, or those named

### Options

| Name                   | Description                                                                                       |
| ---------------------- | ------------------------------------------------------------------------------------------------- |
| `--project <PROJECTS>` | A project to take its standard off; repeat for more (default: every project the repository holds) |

## standard save

```text
logicly standard save [OPTIONS] <NAME>
```

Copy this workspace's standard into your library, as the version its rules.yaml names

### Arguments

| Name     | Description                       |
| -------- | --------------------------------- |
| `<NAME>` | A standard this workspace carries |

## standard remove

```text
logicly standard remove [OPTIONS] <NAME>
```

Take a standard out of this workspace, once no project is written to it

### Arguments

| Name     | Description                       |
| -------- | --------------------------------- |
| `<NAME>` | A standard this workspace carries |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
