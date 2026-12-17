# check

Check the project's tree: validate, changes, rules and test, each a section of one report.

## Example

```sh
logicly check --report report.json
```

## What to know

Runs four layers in order (`validate`, `changes`, `rules`, `test`) on the tree currently on disk, journaling each section to `.logicly/state/reports.jsonl` (and optionally writing JSON via `--report`). Clean trees record their commit hash; uncommitted trees record `dirty`. See [Check a change](Check-a-change).

- **`validate`:** Always runs. Errors stop `rules` and `test` (but not `changes`), except findings [Studio accepted](Validate-and-export#findings-studio-accepted), which warn.
- **`changes` & `rules`:** `rules` uses the project's assigned [standard](Standards) and Logicly's default rules it does not name (the default rules alone with no standard) and lowers baseline findings to info. Without a usable baseline (outside Git or on the base branch), `changes` is skipped and every finding counts, so a check on `main` returns `warn` at best.
- **`test`:** Runs only when `--target` or `check.target` is set, and only against an already-running daemon (`check` never starts one; pass `--skip test` in daemon-less CI). Fails with `test.load` under every profile unless the target's last Logicly-recorded load matches this exact tree. If an Echo snapshot restore fails, the case keeps its verdict, the check fails and later cases are listed as unchecked.

| Exit | Meaning                                                                                                                                        |
| ---- | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| `0`  | Passed (including warnings and skipped layers)                                                                                                 |
| `1`  | Failed: validation error, `error`-level rule finding, failed test case or restore, `test.load` mismatch, or `strict`-profile warning           |
| `2`  | Could not run (unreadable tree/config/standard, missing daemon, held target, tree edited mid-run, unwritable `--report`); nothing is journaled |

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
