# upload

Compare the controller's current project with the workspace project.

## Example

```sh
logicly upload --project ConveyorSim --target echo
```

## What to know

The Windows engine uploads the controller project for comparison. This command does not replace the workspace tree or create a backup file.

Exit `0` means `holds`, `1` means `differs`, and `2` means the operation could not run. The answer is current only when sampled and is not saved as a load record. In the viewer, use **Correlate**.

## upload

```text
logicly upload [OPTIONS]
```

### Options

| Name                  | Description                                                            |
| --------------------- | ---------------------------------------------------------------------- |
| `--target <TARGET>`   | Which registered target to ask                                         |
| `--project <PROJECT>` | Which registered project to compare against (default: the one implied) |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
