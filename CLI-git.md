# git

Commit ACD files with the project tree Studio exports of each one beside it.

## Example

```sh
logicly git install-hooks
git add "Line 1/Conveyor.ACD"
git commit -m "Run the motor while the line is stopped"
```

## What to know

Run `install-hooks` once in each clone. Git then runs the other commands itself: `clean` when it adds an ACD, `textconv` when it diffs a routine, and `pre-commit` from the hook. The repository must be inside a Logicly workspace, and ACD export needs a Windows engine with Studio and its SDK.

`clean` writes the tree beside the ACD, named after it: `Line 1/Conveyor.ACD` gets `Line 1/Conveyor/`. A failed export fails `git add` and leaves the tree as it was. The tree is never written over edits made to it by hand. `clean`, `textconv` and `pre-commit` write to Git and refuse `--json`. See [Commit an ACD repository](Commit-an-ACD-repository).

## git

```text
logicly git [OPTIONS] <COMMAND>
```

### Commands

| Name                                  | Description                                                                                                                       |
| ------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------- |
| [`clean`](#git-clean)                 | The clean filter git runs on an ACD it adds: exports it through Studio, writes the tree beside it, and gives git the ACD to store |
| [`textconv`](#git-textconv)           | The diff driver's text conversion: a routine fragment as text ladder                                                              |
| [`install-hooks`](#git-install-hooks) | Set this repository up to commit ACDs: .gitattributes, the filter and diff driver in its config, and the pre-commit hook          |
| [`pre-commit`](#git-pre-commit)       | What the pre-commit hook runs: stages the tree beside each staged ACD and refuses a commit whose tree is not what the ACD exports |

## git clean

```text
logicly git clean [OPTIONS] <path>
```

The clean filter git runs on an ACD it adds: exports it through Studio, writes the tree beside it, and gives git the ACD to store

### Arguments

| Name     | Description                                                      |
| -------- | ---------------------------------------------------------------- |
| `<path>` | The ACD, as git names it: relative to the repository's top level |

### Options

| Name                             | Description                                                                                                                          |
| -------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------ |
| `--unsafe-skip-dependency-check` | Commit an export that holds an encoded add-on instruction without the dependency metadata that orders it, which is refused otherwise |

## git textconv

```text
logicly git textconv [OPTIONS] <file>
```

The diff driver's text conversion: a routine fragment as text ladder

### Arguments

| Name     | Description                                             |
| -------- | ------------------------------------------------------- |
| `<file>` | The file git hands over: one side of a routine fragment |

## git install-hooks

```text
logicly git install-hooks [OPTIONS]
```

Set this repository up to commit ACDs: .gitattributes, the filter and diff driver in its config, and the pre-commit hook

### Options

| Name                             | Description                                                                                                                             |
| -------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| `--unsafe-skip-dependency-check` | Have the clean filter commit an export without dependency metadata that holds an encoded add-on instruction, which it refuses otherwise |

## git pre-commit

```text
logicly git pre-commit [OPTIONS]
```

What the pre-commit hook runs: stages the tree beside each staged ACD and refuses a commit whose tree is not what the ACD exports

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
