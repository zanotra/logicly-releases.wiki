# search

Find routine names, tag names, rung text and comments: in a [Micro800 project](Micro800-projects), its programs, user-defined function blocks and functions, and its variables.

## Example

```sh
logicly search Motor --project Conveyor --limit 20
```

## What to know

Search uses a case-insensitive substring. An empty query has no results. The default limit is 50. The report says when results were truncated. See [Browse a project](Browse-a-project).

## search

```text
logicly search [OPTIONS] <QUERY>
```

### Arguments

| Name      | Description                                              |
| --------- | -------------------------------------------------------- |
| `<QUERY>` | Case-insensitive substring; blank queries return no hits |

### Options

| Name                  | Description                                           |
| --------------------- | ----------------------------------------------------- |
| `--project <PROJECT>` | Registered project to read (default: the one implied) |
| `--limit <LIMIT>`     | Maximum hits, with truncation reported [default: 50]  |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
