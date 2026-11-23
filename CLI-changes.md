# changes

Compare project changes with a baseline or between commits.

## Example

```sh
logicly changes
logicly changes MainProgram/Main --against HEAD
logicly changes --at <new-commit> --against <old-commit>
logicly changes --against last-load --target echo
```

## What to know

Without a routine reference, the report lists workspace changes. With one, it shows aligned rungs and their previous text.

`--at` compares that commit with its first parent unless `--against` selects another baseline. These options do not change the viewer's shared baseline.

`last-load` requires a load made from a reproducible commit. A dirty or uncommitted load is refused. Spell a branch literally named last-load as `heads/last-load`. See [Review changes](Review-changes).

## changes

```text
logicly changes [OPTIONS] [ref]
```

### Arguments

| Name    | Description                                                                                                                                                                                                                                                                                                                                  |
| ------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `[ref]` | A routine, &lt;Program&gt;/&lt;Routine&gt;, for its rungs: AOI:&lt;AOI&gt;/&lt;Routine&gt; in a Logix add-on instruction, and in a Micro800 project &lt;Program&gt;/&lt;Program&gt;, UDFB:&lt;Name&gt;/&lt;Name&gt; or UDF:&lt;Name&gt;/&lt;Name&gt;. Without one, every changed object of the workspace, each ladder routine with its rungs |

### Options

| Name                 | Description                                                                                                                            |
| -------------------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| `--against <commit>` | The commit to measure against, or last-load with --target (default: the workspace's baseline, or with --at that commit's first parent) |
| `--target <name>`    | The target whose last load --against last-load measures against                                                                        |
| `--at <commit>`      | The commit to read in place of the working tree                                                                                        |
| `--project <name>`   | Which registered project the routine is in (default: the one implied)                                                                  |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
