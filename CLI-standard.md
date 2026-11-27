# standard

The standards in your library, the copy a workspace carries and how it stands, adding a standard and applying one.

## Example

```sh
logicly standard add path/to/line
logicly standard apply line
logicly standard show
logicly standard list
```

## What to know

A standard is a folder of `standard.yaml` and `conventions.md`; see [Standards](Standards). Your library is in Logicly's data directory (`~/.local/share/logicly/standards`, `%LOCALAPPDATA%\logicly\standards`) and keeps the latest version of each standard. `add` refuses the same version with other content, or a version older than the library's.

`apply` copies the standard into the folder `logicly.yaml`'s `standard.path` names, `standard/` where it names none, and records the name, version and digest it applied. It refuses to replace a copy edited since it was applied, or to write into a folder `logicly.yaml` names no standard in, unless `--force`. `apply existing-code` takes the copy and the section out, so the workspace follows the existing code.

`show` with no name, in a workspace, prints what a check holds the project to: the standard the workspace carries and how the copy stands (matches the library, behind it, newer than it, differs from it, not in it, or edited), every rule the check runs or leaves out with its severity and where that comes from, and then the conventions themselves. A rule's severity comes from the standard, Logicly's default, `check.severities` in `logicly.yaml`, or the strict profile, and its suppressions in `logicly.yaml` are listed under it. This is what your coding agent reads before it writes logic. `show` with a name prints a standard in your library the same way, its rules as written over Logicly's defaults.

The rules read in the words of the project's vendor: a Micro800 project's say variable where a Logix project's say tag, and leave out what a Micro800 project has none of. In a workspace holding projects of both vendors, name one with `--project`, or run `show` from inside its directory.

`list` and `show` with a name work outside a workspace. None of these needs a daemon.

## standard

```text
logicly standard [OPTIONS] <COMMAND>
```

### Commands

| Name    | Description                                                                                                                                                                                                                                                                  |
| ------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `list`  | The standards in your library, beside the built-in existing-code, and the one this workspace carries with how its copy stands                                                                                                                                                |
| `show`  | The standard this workspace carries, how its copy stands against your library, every rule a check holds the project to and where each one's severity comes from, then the conventions. With a name, a standard in your library, its rules as written over logicly's defaults |
| `add`   | Put the standard in a folder into your library, as the version its standard.yaml names: a draft, or a workspace's copy                                                                                                                                                       |
| `apply` | Copy a standard from your library into this workspace and name it in logicly.yaml; existing-code takes the workspace's standard out                                                                                                                                          |

## standard list

```text
logicly standard list [OPTIONS]
```

The standards in your library, beside the built-in existing-code, and the one this workspace carries with how its copy stands

## standard show

```text
logicly standard show [OPTIONS] [NAME]
```

The standard this workspace carries, how its copy stands against your library, every rule a check holds the project to and where each one's severity comes from, then the conventions. With a name, a standard in your library, its rules as written over logicly's defaults

### Arguments

| Name     | Description                                                                            |
| -------- | -------------------------------------------------------------------------------------- |
| `[NAME]` | A standard in your library, or existing-code (default: the one this workspace carries) |

### Options

| Name                  | Description                                                                                                                                           |
| --------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| `--project <PROJECT>` | The project whose vendor's words the rules read in, where the workspace holds projects of both vendors (default: the one the working directory is in) |

## standard add

```text
logicly standard add [OPTIONS] <DIR>
```

Put the standard in a folder into your library, as the version its standard.yaml names: a draft, or a workspace's copy

### Arguments

| Name    | Description                                                        |
| ------- | ------------------------------------------------------------------ |
| `<DIR>` | The folder holding the standard's standard.yaml and conventions.md |

## standard apply

```text
logicly standard apply [OPTIONS] <NAME>
```

Copy a standard from your library into this workspace and name it in logicly.yaml; existing-code takes the workspace's standard out

### Arguments

| Name     | Description                                  |
| -------- | -------------------------------------------- |
| `<NAME>` | A standard in your library, or existing-code |

### Options

| Name      | Description                                                                                          |
| --------- | ---------------------------------------------------------------------------------------------------- |
| `--force` | Replace a copy edited since it was applied, or write into a folder logicly.yaml names no standard in |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
