# GitHub Action reference

The inputs and outputs of `zanotra/logicly-action`. See [Check in GitHub Actions](Check-in-GitHub-Actions) to set it up.

## Inputs

| Name                | Default                  | Meaning                                                                                                            |
| ------------------- | ------------------------ | ------------------------------------------------------------------------------------------------------------------ |
| `version`           | The release of the tag   | The logicly release to install                                                                                     |
| `logicly-path`      |                          | A logicly binary already on the runner, run in place of installing a release; a relative path is from the checkout |
| `base`              | The pull request's base  | The commit `changes` compares against. On an event other than a pull request, the workspace's baseline             |
| `working-directory` | `.`                      | The workspace to check, from the checkout                                                                          |
| `report`            | `report.json`            | Where the report is written, from the working directory                                                            |
| `args`              |                          | Further options to [check](CLI-check), separated by spaces, such as `--skip test` or `--project Conveyor`          |
| `artifact-name`     | `logicly-report`         | The name the report is kept under, unique within the workflow run                                                  |
| `retention-days`    | The repository's setting | Days the report is kept                                                                                            |

## Outputs

| Name        | Meaning                                                                      |
| ----------- | ---------------------------------------------------------------------------- |
| `exit-code` | check's exit code: `0` passed, `1` failed, `2` no check could be made        |
| `report`    | The report's path, or empty when no check could be made and none was written |

Read an output from a later step by the action step's `id`:

```yaml
- id: logicly
  uses: zanotra/logicly-action@vX.Y.Z
- if: always()
  run: echo "check exited ${{ steps.logicly.outputs.exit-code }}"
```

## Exit codes

The action's step ends as check does. See [check](CLI-check) for what each exit means.

| Exit | The step |
| ---- | -------- |
| `0`  | passes   |
| `1`  | fails    |
| `2`  | fails    |

The action also stops with exit `2` when the base commit is not in the checkout. Check out with `fetch-depth: 0`.

[Check in GitHub Actions](Check-in-GitHub-Actions) · [All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
