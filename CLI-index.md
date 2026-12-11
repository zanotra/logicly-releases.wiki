# index

List project contents and write the saved cross-reference index.

## Example

```sh
logicly index --project Conveyor
```

## What to know

The index is saved under `.logicly/index/<Project>.json`, and only this command writes it: it is as old as the last run, so run it again after changing the project. It includes programs, routines, tags, add-on instructions and references. Each routine lists its `callers`: the rungs and structured-text lines whose JSR calls it, and the rungs whose FOR runs it. A routine called only from structured text, or run only by a FOR, has its caller there too.

Cross-references cover ladder and supported structured-text references. They do not cover FBD or SFC logic. Tag names shared by several scopes share an index entry. Use scoped inspection when needed.

## index

```text
logicly index [OPTIONS]
```

### Options

| Name                  | Description                                                  |
| --------------------- | ------------------------------------------------------------ |
| `--project <PROJECT>` | Which registered project to index (default: the one implied) |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
