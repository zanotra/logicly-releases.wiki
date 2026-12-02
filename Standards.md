# Standards

A standard is what a workspace's logic is written to: how tags are named, how programs and routines are laid out, the alarm and mode patterns, which rules a check holds the logic to.
Your coding agent reads it before it writes logic, and a reviewer reads it beside a change.

A workspace with no standard follows the existing code: the agent matches the program already in the tree.
That is the built-in standard, `existing-code`, and it needs no files.

## What a standard holds

A standard is a folder of two files:

- `conventions.md`: the prose the agent and a reviewer read, as Markdown.
- `standard.yaml`: its name and version, where the add-on instructions and data types your projects share come from, and its rule settings.

You keep standards in your library, in Logicly's own files on your computer.
A workspace carries a committed copy of one, in its `standard/` folder, so a teammate and a CI runner read the same standard without your library.

[`examples/standards/line/`](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/examples/standards/line/standard.yaml) is a sample to start from, with its [conventions](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/examples/standards/line/conventions.md).

## Give a workspace a standard

1. Put the standard into your library:

   ```sh
   logicly standard add path/to/line
   ```

2. In the workspace, copy it in:

   ```sh
   logicly standard apply line
   ```

   This writes `standard/standard.yaml` and `standard/conventions.md`, and names the copy in [logicly.yaml](Files-and-configuration#standard).

3. Commit the `standard/` folder and `logicly.yaml` together.

`logicly standard list` lists your library's standards and says which one the workspace carries.

## Check whether a workspace is up to date

```sh
logicly standard show
```

In a workspace, with no name, `show` prints the standard the workspace carries and how its copy stands against your library, then every rule a check holds the project to and its conventions (see [What a check holds a project to](#what-a-check-holds-a-project-to)). How the copy stands is one of:

| Status                 | Meaning                                                                                                    |
| ---------------------- | ---------------------------------------------------------------------------------------------------------- |
| Matches the library    | The copy is the library's version, as it was applied                                                       |
| Behind the library     | Your library holds a later version. `logicly standard apply <name>` copies it in                           |
| Newer than the library | The copy is of a later version than your library holds, applied from someone else's library                |
| Differs                | Your library holds other content under the same version                                                    |
| Not in the library     | Your library has no standard of that name. `logicly standard add standard` puts the workspace's copy there |
| Edited                 | The copy was changed in the workspace since it was applied                                                 |

A copy checked out with Windows line endings is not edited: line endings are read as LF.

`logicly check` says the same beside the standard's name in its rules section, as `under the standard plant 1, whose copy was edited since plant 1 was applied`. An edited copy, one that differs from your library's under the same version, or one your library does not hold, is a `rules.standard-copy` finding naming each rule setting that differs, such as `unused-tag off, was info`: it informs under the default profile and fails under `strict`. A version names one text, so rewriting the digest `logicly.yaml` records does not make an edit a new version. `check.severities` and `check.suppress` in `logicly.yaml` cannot change it: to keep an edit, make it a new version of the standard. A copy behind or newer than your library's is only said. On a CI runner, which has no library, the check still finds an edit, comparing the copy with the one at the baseline, and says how the copy stands against a library is not known, which fails nothing.

## Change a standard

A version names one text, so a change is a new version.

1. Edit the workspace's copy in `standard/`.
2. Raise `version` in `standard/standard.yaml`.
3. Put it into your library, and apply it to record the new version in `logicly.yaml`:

   ```sh
   logicly standard add standard
   logicly standard apply line
   ```

4. Commit both. Other workspaces that carry the standard now show **Behind the library** until you apply it there.

`apply` refuses to replace a copy edited in the workspace, naming it, so an edit is not lost by accident.
`--force` replaces it.
To go back to following the existing code, run `logicly standard apply existing-code`, which takes the copy and its `logicly.yaml` section out.

## What a check holds a project to

`logicly standard show` in a workspace, and the **Standard** page in the viewer, list every rule `logicly check` runs on the project, in the order it runs them, each with:

- what it holds the project to, in the words of the project's vendor;
- the severity a finding of it takes, or **Not run** and why;
- where that severity comes from: the standard, Logicly's default where the standard does not name the rule, `check.severities` in `logicly.yaml`, or the strict profile, which raises a warning to an error;
- its options, or an own rule's query;
- each suppression of it in `logicly.yaml` that still holds.

They resolve each rule the way a check does, so what they say is what a check will do.

Your coding agent reads `logicly standard show` before it writes logic: it learns the naming pattern and the confined writes before it names a tag, rather than from a failed check.

## See standards in the viewer

Press **Standard** in the activity rail, below **Review**, to open the project's Standard page.
Its head is the standard the workspace carries and how its copy stands against the server's library; then the rules, as [above](#what-a-check-holds-a-project-to); then the conventions.
A workspace with no standard says **Existing code** and lists the rules at their defaults.
The Review page's **Rules** step links to it.

![The Standard page: the standard the workspace carries, its rules and where each severity comes from](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/standard-page.png)

On the [list of workspaces](Workspaces-and-projects#add-another-project), each workspace's header names the standard it carries and how its copy stands against the server's library, such as **Behind** where the library holds a later version.
The standard's name opens its Standard page. A workspace that follows the existing code says nothing there.
`logicly standard list` lists the standards in your library.

The viewer shows standards and changes none.
To change one, edit its files or ask your agent, as [Change a standard](#change-a-standard) describes; a workspace takes a new version up with `logicly standard apply <name>`, and you commit the copy.

## Write a standard

Ask your coding agent, with its [skill installed](AI-agent):

> Write a standard for this project from the program as it stands.

To start from a standard you already have, as text, a PDF, a Word document or a spreadsheet, give it to the agent and say so:

> Write a standard named site from our standard in docs/site-standard.pdf.

The agent drafts `conventions.md` and `standard.yaml` in a folder of their own.
Review both before you add the folder to your library: a rule in the draft is only as good as the source it came from.

## standard.yaml

```yaml
format: 1
name: line
version: 1
description: Conveyor lines written to one pattern
shared:
  add-on-instructions: https://github.com/example/plc-library
  data-types: https://github.com/example/plc-library
rules:
  unused-tag: warning
  tag-name:
    severity: error
    pattern: '[A-Z][A-Za-z0-9]*'
  rung-comment:
    rungs: writing-shared
own-rules:
  bypass-writes-confined:
    says: A bypass tag is written only in the maintenance program.
    severity: error
    query:
      use: writes-confined
      tags: '*Bypass'
      programs: [Maintenance]
```

| Key           | Meaning                                                                                                                                                                                                                                                                                       |
| ------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `format`      | Always `1`                                                                                                                                                                                                                                                                                    |
| `name`        | Lower case letters, digits and `-`. The library keeps each standard in a folder of this name                                                                                                                                                                                                  |
| `version`     | A whole number from 1. Raise it for each change                                                                                                                                                                                                                                               |
| `description` | What the standard is for, in a line                                                                                                                                                                                                                                                           |
| `shared`      | Where the add-on instructions (`add-on-instructions`) and data types (`data-types`) your projects share come from: a repository or a path. Text only: to compare a workspace's projects with the one holding them, name it under [`check.shared`](Files-and-configuration#shared-definitions) |
| `rules`       | Logicly's built-in rules, each by its id: a severity, or a mapping of `severity` and the rule's options. A finding is of the kind `rules.<id>`                                                                                                                                                |
| `own-rules`   | Rules the standard defines, each by an id of its own, with `says`, `severity` and `query`. A finding is of the kind `rules.own.<id>`                                                                                                                                                          |

A severity is `error`, `warning` or `info`; a built-in rule also takes `off`, so the standard does not run it.
Logicly refuses a mistake with the line it is on. Editors can check the file against [standard.schema.json](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/examples/schemas/standard.schema.json).

### Built-in rules

`logicly check` runs every rule below. A rule the standard does not name runs at its default; `tag-name` and `rung-comment` need what the standard says, so they run only where it names them. See [Rules](Check-a-change#rules) for what each finds.

| Rule                       | Default              | Options                                                                                             |
| -------------------------- | -------------------- | --------------------------------------------------------------------------------------------------- |
| `latch-without-unlatch`    | warning              | none                                                                                                |
| `storage-reused`           | warning              | none                                                                                                |
| `written-by-several-tasks` | warning              | none                                                                                                |
| `unused-tag`               | info                 | none                                                                                                |
| `tag-name`                 | warning, where named | `pattern`: a regular expression the whole name matches, such as `'[A-Z][A-Za-z0-9]*'`. Required     |
| `rung-comment`             | warning, where named | `rungs`: `all`, the default, or `writing-shared`, each rung that writes a tag another program reads |
| `differs-between-projects` | warning              | none                                                                                                |

### Own rules

An own rule's `query` names what it uses under `use`. Logicly knows one query so far:

| Query             | Keys                                                                                                                                          | Finds                                                       |
| ----------------- | --------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------- |
| `writes-confined` | `tags`: a name or a list, `*` matching any run of characters, case aside. `programs` and `routines` (`Program/Routine`): where a write may be | Each write of a matching tag, or an alias of one, elsewhere |

A finding of an own rule says the rule's `says`, at the write.
A standard that names a rule, an option or a query logicly does not have is refused at its line, by `logicly standard add` and by `logicly check`.
In `logicly.yaml`, `check.severities` and `check.suppress` still apply to one workspace on top of its standard.

[CLI: standard](CLI-standard) · [Files and configuration](Files-and-configuration)
