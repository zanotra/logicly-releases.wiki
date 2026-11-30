# check

Check the project's tree: validate, changes, rules and test, each a section of one report.

## Example

```sh
logicly check --report report.json
```

## What to know

`check` runs its layers in order, in this process: `validate`, `changes`, `rules` and `test`. Each writes one section of the report, with its own verdict, results and coverage. It prints each section as it lands, then the overall verdict. See [Check a change](Check-a-change).

It checks the tree as it is on disk. The report records the tree's commit when the tree is clean, and `dirty` otherwise. Each section is added to `.logicly/state/reports.jsonl`, where `history list --kind report` and the viewer read it. `--report` writes this run's report as JSON for CI to keep.

Validation always runs. A validation finding leaves `rules` and `test` not run, though `changes` still runs. `rules` runs the rule settings of the workspace's [standard](Standards), or logicly's defect rules at their defaults where it has none, and counts a finding the baseline already had as info; see [Rules](Check-a-change#rules). `test` runs the workspace's specs only when a target is named, by `--target` or `check.target` in [logicly.yaml](Files-and-configuration#check), and only through a daemon already running: `check` never starts one, and refuses when none runs. A CI job that reaches no daemon passes `--skip test`; see [Run specs in CI](Run-specs-in-CI).

| Exit | Meaning                                                                                                                                                                                                                                                      |
| ---- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `0`  | The report passes, warnings and layers not run included                                                                                                                                                                                                      |
| `1`  | The report fails: a validation finding, a rule finding at `error`, a failed case, or what the `strict` profile fails                                                                                                                                         |
| `2`  | No check could be made: a tree that does not load, a refused `logicly.yaml` or standard copy, a target with no daemon or one another run holds, a tree edited while the specs ran, a `--report` path that cannot be written. Nothing is added to the journal |

## check

```text
logicly check [OPTIONS]
```

### Options

| Name               | Description                                                                                                                    |
| ------------------ | ------------------------------------------------------------------------------------------------------------------------------ |
| `--base <commit>`  | The commit changes compares against, in place of the workspace's baseline, which this does not change                          |
| `--report <path>`  | Write the assembled report here as JSON, as report.schema.json publishes it                                                    |
| `--target <name>`  | The registered target test runs the workspace's specs on (default: check.target in logicly.yaml); without one, test is not run |
| `--only <layer>`   | Run only these layers, comma-separated; the rest are not run, skipped by flag. Validation always runs                          |
| `--skip <layer>`   | Skip these layers, comma-separated: each is not run, skipped by flag. Validation cannot be skipped                             |
| `--project <name>` | Which registered project to check (default: the harness's, else the one implied)                                               |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
