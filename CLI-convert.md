# convert

Export a copy for a newer Studio major revision.

## Example

```sh
logicly convert --project Conveyor --to 38 -o Conveyor-v38.L5X
```

## What to know

The source project stays unchanged. Validation runs first. The default filename is `<Project>-v<revision>.L5X`.

Conversion needs a Windows engine with Studio and its SDK. The requested revision must be installed, at least 31, and not below the project's revision. Conversion does not verify the result. See [Studio operations](Studio-operations).

## convert

```text
logicly convert [OPTIONS]
```

### Options

| Name                     | Description                                                           |
| ------------------------ | --------------------------------------------------------------------- |
| `--to <rev>`             | The Logix Designer major revision to convert to, like 38              |
| `--project <PROJECT>`    | Which registered project to convert (default: the one implied)        |
| `-o, --output <out.l5x>` | Where the copy goes (default: ./&lt;ProjectName&gt;-v&lt;rev&gt;.L5X) |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
