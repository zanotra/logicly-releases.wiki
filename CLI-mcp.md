# mcp

Serve the workspace to a coding agent over the Model Context Protocol (MCP).

## Example

```sh
claude mcp add logicly -- logicly mcp
logicly mcp --workspace ~/plants/line3
```

## What to know

`logicly mcp` is a stdio MCP server: the agent's client starts it, talks to it on stdin and stdout, and stops it by closing them. Run it in the workspace folder, or name the workspace with `--workspace`. It refuses to start outside a workspace, and refuses `--json`, because stdout carries the protocol.

It reads the tree, its cross-reference, git and the workspace's check reports itself; no daemon is started. Every tool reads, and none writes. Each call reads the tree as it is on disk, so an edit the agent makes between calls is read on the next one.

| Tool            | Answers                                                                                                                           |
| --------------- | --------------------------------------------------------------------------------------------------------------------------------- |
| `list_programs` | Tasks, programs and add-on instructions, with each routine's language and rung or line count                                      |
| `read_rung`     | One rung as text ladder, with its instructions and the tags each reads or writes; a routine reference reads every rung or line    |
| `read_tags`     | Tag declarations: the controller's and every program's, one program's, an add-on instruction's, or only the names asked for       |
| `xref`          | Every place a tag or member is written and read, in scan order, with the rung's text                                              |
| `diff`          | Each routine and rung changed between a commit (`HEAD` by default) and the working tree, the rung before and after as text ladder |
| `get_report`    | The newest check report in the workspace's history, or one named by ID                                                            |
| `explain_rung`  | A rung with each tag's declaration and the other rungs that write and read the same tag or member                                 |

A rung shows as text ladder: its comment as `//` lines, then its rung text, as `git diff` shows a routine in an [ACD repository](Commit-an-ACD-repository).

```text
Ref:      MainProgram/Main:0
// Seal the line in until the stop button is pressed.
[XIC(StartPressed) ,XIC(LineRunning) ]XIO(Motor.Stop)OTE(LineRunning);
```

Each answer is text and the same answer as structured JSON. A reference that names nothing is a tool error naming the program, routine, rung or tag and what is there instead. A workspace with several projects takes `project` on each call. See [Connect a coding agent](Connect-a-coding-agent).

## mcp

```text
logicly mcp [OPTIONS]
```

Serve the workspace to a coding agent over the Model Context Protocol on stdio; no tool writes

### Options

| Name                | Description                                                                         |
| ------------------- | ----------------------------------------------------------------------------------- |
| `--workspace <DIR>` | The workspace to serve, or any directory inside it (default: the working directory) |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
