# validate

Check project files and report errors, warnings and coverage.

## Example

```sh
logicly validate --project Conveyor
logicly validate --project Conveyor --json
```

## What to know

No controller or Studio installation is required. Errors block export, verification, download and test runs. Duplicate-writer warnings do not.

Read `Checked`, `Not checked` and any unknown instructions or unchecked member layouts. A clean report is not proof of correct runtime behavior. See [Validate and export](Validate-and-export).

## validate

```text
logicly validate [OPTIONS]
```

### Options

| Name                  | Description                                                 |
| --------------------- | ----------------------------------------------------------- |
| `--project <PROJECT>` | Which registered project to read (default: the one implied) |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
