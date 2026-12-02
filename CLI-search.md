# search

Find routine names, tag names, rung text and comments: in a [Micro800 project](Micro800-projects), its programs, user-defined function blocks and functions, and its variables.

## Example

```sh
logicly search Motor --project Conveyor --limit 20
```

## What to know

Search ignores case. A name matches when it holds the query's letters in order, so `mtrspd` finds `Motor_Speed`; rung text, comments and structured-text lines match only the query as typed.

Results come in this order:

- Names holding the query as typed, best first: a whole name, then one starting with it, then one with it at a word's start, then the rest.
- Rungs and structured-text lines, in project order.
- Names holding the query's letters with others between them.

An empty query has no results. The default limit is 50, applied after ranking. The report says when results were truncated. See [Browse a project](Browse-a-project).

## search

```text
logicly search [OPTIONS] <QUERY>
```

### Arguments

| Name      | Description                                                                            |
| --------- | -------------------------------------------------------------------------------------- |
| `<QUERY>` | Any case: names by their letters in order, text as typed; blank queries return no hits |

### Options

| Name                  | Description                                           |
| --------------------- | ----------------------------------------------------- |
| `--project <PROJECT>` | Registered project to read (default: the one implied) |
| `--limit <LIMIT>`     | Maximum hits, with truncation reported [default: 50]  |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
