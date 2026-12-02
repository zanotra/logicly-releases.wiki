# implode

Validate the project and export an L5X or ACD, or export one add-on instruction for another project.

## Example

```sh
logicly implode --project Conveyor -o Conveyor-reviewed.L5X
logicly implode --project Conveyor --acd -o Conveyor-reviewed.ACD
logicly implode --project Conveyor --instruction Debounce
```

## What to know

Progress goes to stderr: where the job waits its turn and each stage Studio reaches. See [When Studio is busy](Studio-operations#when-studio-is-busy).

Errors stop the export. There is no skip-validation option. Warnings do not block it. With `--acd`, Studio's import warnings, what it ignored or flagged importing the tree, follow the report verbatim (`studioWarnings` under `--json`). The default output is `<Project>.L5X`, or `<Project>.ACD` with `--acd`, in the current directory. A simulation project's default is beside the L5X `logicly project sim` wrote, under `.logicly/derived/<Project>/`.

`--instruction` exports that add-on instruction alone, as Studio's own export of one: the instruction, the add-on instructions and data types it uses at any depth, and nothing else, for Studio to import into another project. Only a finding in what it carries stops it; the report lists the rest of the project as not checked. The default output is `<Instruction>.L5X`. See [Export one add-on instruction](Validate-and-export#export-one-add-on-instruction).

Source-protected logic is written back as it came. An export without Dependencies that holds a source-protected add-on instruction among others cannot be imploded, since nothing says where that instruction goes among them: implode refuses it, naming its folder. Export the project again with Dependencies (Logix Designer SDK 2.2 or later) and replace the tree with it.

ACD output needs Studio and its SDK. A clean export is not a Studio verification or a behavior-test result. See [Validate and export](Validate-and-export).

## implode

```text
logicly implode [OPTIONS]
```

### Options

| Name                     | Description                                                                                                                                             |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `--project <PROJECT>`    | Which registered project to implode (default: the one implied)                                                                                          |
| `-o, --output <out.l5x>` | Where the L5X goes (default: ./&lt;ProjectName&gt;.L5X, or ./&lt;ProjectName&gt;.ACD with --acd; a simulation project's beside the L5X its build wrote) |
| `--acd`                  | Bring back an ACD a Studio can open, saved by Studio from the L5X                                                                                       |
| `--instruction <name>`   | Export this add-on instruction alone, with the instructions and data types it depends on (default output: ./&lt;Instruction&gt;.L5X)                    |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
