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

A standard is a folder (`rules.yaml`, `conventions.md`, optional `ref/`) stored in your library (`~/.logicly/data/standards` or `%LOCALAPPDATA%\logicly\standards`), copied into `.logicly/standards/<name>/`, and assigned per source project in `.logicly/projects.json`. See [Standards](Standards).

- **`list` & `show` (offline):** Read files directly (with a `<name>`, work outside a workspace). `show` without a name prints the active project's standard (`Standard: None` if unassigned), effective rule severities and their source (standard, default, or strict profile), suppressions from `.logicly/suppressions.json`, cited `ref/` files, and conventions, using vendor terminology (`variable` for Micro800, `tag` for Logix).
- **`use` & `unset` (via daemon):** `use` copies the standard from your library if absent (or upgrades it in place and prints a diff when the library has a newer version) and assigns it to all source projects or those named with `--project` (derived projects follow their parent and cannot be named). `unset` clears assignments. Commit `.logicly/standards` and `.logicly/projects.json` afterwards.
- **`save` & `remove` (via daemon):** `save` copies the workspace's version back into your library (refusing an older version or a changed copy at the same version). `remove` deletes a standard from `.logicly/standards/` once no project uses it.

## standard

```text
logicly standard [OPTIONS] <COMMAND>
```

### Commands

| Name                         | Description                                                                                                                         |
| ---------------------------- | ----------------------------------------------------------------------------------------------------------------------------------- |
| [`list`](#standard-list)     | The standards in your library, and the ones this workspace carries with the projects written to each                                |
| [`show`](#standard-show)     | The standard a project is written to                                                                                                |
| [`use`](#standard-use)       | Bring a standard from your library into this workspace and write projects to it: every project the repository holds, or those named |
| [`unset`](#standard-unset)   | Clear the standard for every project the repository holds, or those named                                                           |
| [`save`](#standard-save)     | Copy this workspace's standard into your library, as the version its rules.yaml names                                               |
| [`remove`](#standard-remove) | Take a standard out of this workspace, once no project is written to it                                                             |

## standard list

```text
logicly standard list [OPTIONS]
```

The standards in your library, and the ones this workspace carries with the projects written to each

## standard show

```text
logicly standard show [OPTIONS] [NAME]
```

The standard a project is written to: the rules it names, logicly's default rules it leaves as they are, the rules that run only where a standard names them, the documents its conventions cite, then the conventions. With a name, that standard: the workspace's where it carries it, else your library's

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
