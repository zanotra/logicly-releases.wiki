# validate

Check project files and report errors, warnings and coverage.

## Example

```sh
logicly validate --project Conveyor
logicly validate --project Conveyor --json
```

## What to know

No controller or Studio installation is required. Errors block export, download and test runs. An error Studio accepted does not: the report counts it on an `Accepted:` line, marks it `accepted`, and `--json` lists it under `accepted`. Duplicate-writer warnings block nothing. See [Findings Studio accepted](Validate-and-export#findings-studio-accepted).

The text ends with any unknown instructions or unchecked member layouts of this project. `logicly validate --help` lists what every validation checks and leaves unchecked, and `--json` carries all of it as `coverage`. A clean report is not proof of correct runtime behavior. See [Validate and export](Validate-and-export).

## validate

```text
logicly validate [OPTIONS]
```

### Options

| Name                  | Description                                                     |
| --------------------- | --------------------------------------------------------------- |
| `--project <PROJECT>` | Which registered project to validate (default: the one implied) |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
