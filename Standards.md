# Standards

A standard is what a project's logic is written to: how tags are named, how programs and routines are laid out, the alarm and mode patterns, which rules a check holds the logic to.
Your coding agent reads it before it writes logic, and a reviewer reads it beside a change.

When a project has no assigned standard, or its standard leaves a choice open, the agent looks for guidance in repository instructions, relevant skills, project or site documentation, and any sources you point it to. Where that guidance is silent, it matches neighbouring routines. If sources disagree and it's unclear which governs, the agent asks you.
If an assigned standard cannot be read, resolve the error before authoring logic.

## What a standard holds

A standard is a folder named for it, holding:

- `conventions.md`: the prose the agent and a reviewer read, as Markdown.
- `rules.yaml`: its version and the rules a check runs, with their severities.
- `ref/`, optional: any documents the conventions draw on, such as your site's standard as a PDF, in folders if you like. `conventions.md` cites each by its path from the standard's folder, such as `ref/site-standard.pdf`. Where the two disagree, `conventions.md` wins: it is the reviewed reading of what applies.

A symbolic link anywhere in the folder refuses the standard.

You keep standards in your library, in Logicly's own files on your computer (see [Per-user locations](Files-and-configuration#per-user-locations)).
A workspace carries the standards its projects are written to in `.logicly/standards/<name>/`, committed, so a teammate and a CI runner read the same standard without your library.
The workspace's copy is its own: you edit it in place and review the edit as a diff.

Each project is written to one standard, or none. Its entry in [`.logicly/projects.json`](Files-and-configuration#project-register) names it, so a line beside an OEM skid, or a Logix project beside a Micro800 one, can each follow its own. A simulation or a copy made from a project follows that project's.

[`examples/standards/line/`](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/examples/standards/line/rules.yaml) is a sample to start from, with its [conventions](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/examples/standards/line/conventions.md).

## Write a project to a standard

1. Put the standard's folder in your library, as `line/` under your library's folder, or save a workspace's to it with `logicly standard save line`.

2. In the workspace, bring it in and write the projects to it:

   ```sh
   logicly standard use line
   ```

   This copies the library's `line` into `.logicly/standards/line/` and names it on every source project's entry in `.logicly/projects.json`. Name projects with `--project`, once for each, to write only those:

   ```sh
   logicly standard use line --project Conveyor
   ```

   ```text
   Brought line 1 in, at /home/me/plant/.logicly/standards/line
   Conveyor is written to line
   Commit .logicly/standards and .logicly/projects.json
   ```

3. Commit `.logicly/standards/` and `.logicly/projects.json` together.

A new project is written to a standard as it is made: **New project** has a **Standard** field, and `logicly project new` takes `--standard`.

`logicly standard list` lists your library's standards, the workspace's with the projects written to each, and the projects with no assigned standard.
`logicly standard unset` clears the standard assignment for every source project or those named with `--project`.
`logicly standard remove line` takes a standard out of the workspace once no project is written to it; while one is, it is refused, naming them.

## Take up a later version

Your library keeps the latest version of each standard. Where it holds a later version than the workspace carries, `logicly standard list`, `logicly standard show` and the viewer say so, and `logicly check` says it beside the standard's name, as `under the standard line 1, which the library holds as line 2`. It fails nothing: taking it up is the workspace's choice.

To take it up, run `use` again:

```sh
logicly standard use line
```

```text
Took up line 2 in place of line 1, at /home/me/plant/.logicly/standards/line:
  tag-name error, was warning
  its conventions.md
What its conventions.md changes:
    - A tag name says what it is: `Conveyor_Speed`, not `CS1`.
  - - An alarm tag ends in `_Alm`.
  + - An alarm tag ends in `Alarm`.
Conveyor is written to line
Commit .logicly/standards and .logicly/projects.json
```

It replaces the workspace's standard whole, `ref/` included, and says what changed: each rule setting by its id, the description, the conventions with the lines they add (`+`) and take out (`-`), and each document added, changed or removed. Review the diff before you commit it.
Where the library holds no later version, `use` keeps the workspace's standard as it is.

On a CI runner, which has no library, the check says nothing of one.

## Change a standard

Edit the workspace's standard in `.logicly/standards/<name>/` and commit it, as you would any file.
To share the change with other workspaces, raise `version` in its `rules.yaml` and save it to your library:

```sh
logicly standard save line
```

```text
Saved line 3 to the library in place of line 2, at /home/me/.logicly/data/standards/line
```

A version names one text: `save` refuses the version your library holds with other content, saying to raise the version in `rules.yaml`, and refuses a version older than your library's. Other workspaces that carry the standard then show the later version until they take it up.

## What a check holds a project to

`logicly standard show` in a workspace, and the **Standard** page in the viewer, list every rule `logicly check` runs on the project, in the order it runs them, each with:

- what it holds the project to, in the words of the project's vendor;
- the severity a finding of it takes, or **Not run** and why;
- where that severity comes from: the standard, Logicly's default where the standard does not name the rule, or the strict profile, which raises a warning to an error;
- its options, or an own rule's query;
- each suppression of it in `.logicly/suppressions.json` that still holds for the project, with **Remove** to take it out.

Then the documents its conventions cite, and the conventions themselves.
They resolve each rule the way a check does, so what they say is what a check will do.

Your coding agent reads `logicly standard show` before it writes logic: it learns the naming pattern and the confined writes before it names a tag, rather than from a failed check.

## See standards in the viewer

Press **Standard** in the activity rail, below **Review**, to open the project's Standard page.
The Review page's **Rules** step links to it.

![The Standard page: the standard the project is written to, its rules and where each severity comes from](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/images/standard-page.png)

- Its head is the standard the project is written to and its version, or **No standard**.
- **Standard** beside it picks the project's standard: one under **This workspace**, **None**, or one under **Bring in from the library**, which brings that standard into the workspace and writes the project to it. A project made from another follows that one's, so its picker is disabled.
- **In this workspace** lists each standard the workspace carries, with the projects written to it, or **No project**. Where your library holds a later version, it shows **Library** and that version, and **Update to** opens what the update changes, the conventions' lines among it, before you take it up. **Save to library** saves it, and **Remove** takes it out of the workspace, disabled while a project is written to it.
- Then the rules, as [above](#what-a-check-holds-a-project-to); **Cited**, the documents in its `ref/`; and the conventions.

A document under **Cited** opens in the desktop app in the app your computer opens its kind with. Any other kind, such as an older Office file (`.doc`, `.xls`, `.ppt`), RTF or CSV, whose macros or formulas could run code, the desktop app shows in its folder for you to open yourself. A browser shows a PDF, text or a picture in a tab of its own and saves any other kind.

The viewer changes which standard a project follows and which the workspace carries. A standard's rules and conventions are its files: edit them, or ask your agent, and commit the change.

## Write a standard

Ask your coding agent, with its [skill installed](AI-agent):

> Write a standard for this project from the program as it stands.

To start from a standard you already have, as text, a PDF, a Word document or a spreadsheet, give it to the agent and say so:

> Write a standard named site from our standard in docs/site-standard.pdf.

The agent drafts `conventions.md` and `rules.yaml` in a folder of their own, with your document in its `ref/` for the conventions to cite.
Review both before you put the folder in your library: a rule in the draft is only as good as the source it came from.

## rules.yaml

```yaml
format: 1
version: 1
description: Conveyor lines written to one pattern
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

| Key           | Meaning                                                                                                                                        |
| ------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| `format`      | Always `1`                                                                                                                                     |
| `version`     | A whole number from 1. Raise it for each change                                                                                                |
| `description` | What the standard is for, in a line                                                                                                            |
| `rules`       | Logicly's built-in rules, each by its id: a severity, or a mapping of `severity` and the rule's options. A finding is of the kind `rules.<id>` |
| `own-rules`   | Rules the standard defines, each by an id of its own, with `says`, `severity` and `query`. A finding is of the kind `rules.own.<id>`           |

A severity is `error`, `warning` or `info`; a built-in rule also takes `off`, so the standard does not run it.
Logicly refuses a mistake with the line it is on. The standard's name is its folder's: lower case letters, digits and `-`. Where its definitions are shared from is said in `conventions.md`. Editors can check the file against [rules.schema.json](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/examples/schemas/rules.schema.json).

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
A standard that names a rule, an option or a query logicly does not have is refused at its line, by `logicly standard` and by `logicly check`.
A rule's severity is set here alone: `check.severities` in `logicly.yaml` refuses a `rules.*` kind. A [suppression](Files-and-configuration#suppressions) still lets one project's finding stand on top of its standard.

[CLI: standard](CLI-standard) · [Files and configuration](Files-and-configuration)
