# show

Open a project reference in connected viewer tabs.

## Example

```sh
logicly show MainProgram/Main:0 --project Conveyor
```

## What to know

This navigates the viewer without going online or editing the project. It reports how many tabs received the request. No connected viewer is still a successful result. No running daemon exits `2`.

A historical reference such as `MainProgram/Main:0@<commit>` opens that rung in Changes. See [Work with an AI agent](AI-agent).

## show

```text
logicly show [OPTIONS] <REF>
```

### Arguments

| Name    | Description                                   |
| ------- | --------------------------------------------- |
| `<REF>` | Project reference, such as MainProgram/Main:0 |

### Options

| Name                  | Description                                                 |
| --------------------- | ----------------------------------------------------------- |
| `--project <PROJECT>` | Which registered project to read (default: the one implied) |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
