# implode

Validate the project and export an L5X or ACD.

## Example

```sh
logicly implode --project Conveyor -o Conveyor-reviewed.L5X
logicly implode --project Conveyor --acd -o Conveyor-reviewed.ACD
```

## What to know

Progress goes to stderr: where the job waits its turn and each stage Studio reaches. See [When Studio is busy](Studio-operations#when-studio-is-busy).

Errors stop the export. There is no skip-validation option. Warnings do not block it. With `--acd`, Studio's import warnings, what it ignored or flagged importing the tree, follow the report verbatim (`studioWarnings` under `--json`). The default output is `<Project>.L5X`, or `<Project>.ACD` with `--acd`, in the current directory. A simulation project's default is beside the L5X `logicly project sim` wrote, under `.logicly/derived/<Project>/`.

ACD output needs Studio and its SDK. A clean export is not a Studio verification or a behavior-test result. See [Validate and export](Validate-and-export).

## implode

```text
logicly implode [OPTIONS]
```

### Options

| Name                     | Description                                                                                                                                             |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `--project <PROJECT>`    | Which registered project to read (default: the one implied)                                                                                             |
| `-o, --output <out.l5x>` | Where the L5X goes (default: ./&lt;ProjectName&gt;.L5X, or ./&lt;ProjectName&gt;.ACD with --acd; a simulation project's beside the L5X its build wrote) |
| `--acd`                  | Bring back an ACD a Studio can open, saved by Studio from the L5X                                                                                       |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
