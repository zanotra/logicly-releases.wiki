# convert

Export a copy for another Studio major revision, newer or older.

## Example

```sh
logicly convert --project Conveyor --to 38 -o Conveyor-v38.L5X
```

## What to know

Progress goes to stderr: where the job waits its turn and each stage Studio reaches. See [When Studio is busy](Studio-operations#when-studio-is-busy).

The source project stays unchanged. Validation runs first. The default filename is `<Project>-v<revision>.L5X`.

Conversion needs a Windows engine with Studio and its SDK. The requested revision must be installed and at least 31. Conversion does not verify the result.

Studio converts forward only. For an older revision, logicly writes the copy down and that Studio only opens and saves it, so the report says `Older: unchecked` and lists Studio's import warnings: verify the copy in that revision of Studio before you use it. See [Studio operations](Studio-operations#convert-to-another-revision).

## convert

```text
logicly convert [OPTIONS]
```

### Options

| Name                     | Description                                                                          |
| ------------------------ | ------------------------------------------------------------------------------------ |
| `--to <rev>`             | The Logix Designer major revision to convert to, like 38, or an older one down to 31 |
| `--project <PROJECT>`    | Which registered project to convert (default: the one implied)                       |
| `-o, --output <out.l5x>` | Where the copy goes (default: ./&lt;ProjectName&gt;-v&lt;rev&gt;.L5X)                |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
