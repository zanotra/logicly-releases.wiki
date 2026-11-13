# mcp

Serve the workspace to a coding agent over the Model Context Protocol (MCP), and register it with each agent.

## Example

```sh
logicly mcp install --user
logicly mcp install
logicly mcp --workspace ~/plants/line3
```

## What to know

`logicly mcp` is a stdio MCP server: the agent's client starts it, talks to it on stdin and stdout, and stops it by closing them. The agent starts it in the folder the agent was opened in, which is the workspace it serves; `--workspace` names one instead. Outside a workspace it still starts, and each tool answers that there is no workspace to read, so a server registered for every project is quiet in a project that is not Logicly's. It refuses `--json`, because stdout carries the protocol.

It reads the tree, its cross-reference, git and the workspace's check reports itself, and validates and checks the tree in the same process. `run_specs`, and `check` with a target, run specs through a daemon that is already running; no tool starts one. Each call reads the tree as it is on disk, so an edit the agent makes between calls is read on the next one.

No tool writes the tree, arms a target or goes online. `check` adds its report to the workspace's history, as `logicly check` does, after giving the workspace its identity file where it has none. No tool starts a sim, which plays until someone stops it: start one with `logicly sim`. Every run of specs a tool asks for runs only on a target that answers as an emulator: on anything else the engine refuses each case and writes nothing, even on hardware a person has armed. The server marks `check` and `run_specs` as tools that change things and the others as read-only, so an agent that asks before such a call asks for these two.

| Tool            | Answers                                                                                                                                                                                                                                                                                                                                               |
| --------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `list_programs` | Tasks, programs and add-on instructions, with each routine's language and rung or line count                                                                                                                                                                                                                                                          |
| `read_rung`     | One rung as text ladder, with its instructions and the tags each reads or writes; a routine reference reads every rung or line, with the routines each line calls                                                                                                                                                                                     |
| `read_tags`     | Tag declarations: the controller's and every program's, one program's, an add-on instruction's, or only the names asked for                                                                                                                                                                                                                           |
| `xref`          | Every place a tag or member is written and read, in scan order, with the rung's text; a routine a JSR or FOR runs comes where the call runs it, before the rest of its rung or line                                                                                                                                                                   |
| `diff`          | Each routine and rung changed between a commit (`HEAD` by default) and the working tree, the rung before and after as text ladder; a structured text routine's lines added and removed; each tag added, removed or declared otherwise                                                                                                                 |
| `get_report`    | The project's newest check report, or one named by ID: one section or every one, 50 results a section, with `offset` and `limit` for the rest                                                                                                                                                                                                         |
| `explain_rung`  | A rung with each tag's declaration and the other rungs that write and read the same tag or member                                                                                                                                                                                                                                                     |
| `validate`      | The project's findings and warnings, as `logicly validate` reports them: 50 a call, with `offset` and `limit` for the rest                                                                                                                                                                                                                            |
| `check`         | A check of the tree as `logicly check` makes it, recorded in the workspace's history and answered as `get_report` reads it, with the overall verdict. Its test layer runs only where `target` or `check.target` names a target                                                                                                                        |
| `run_specs`     | Specs run on a registered target, as `logicly test run` runs them: the workspace's specs, or a file or folder in the workspace that `path` names. For a harness's system of controllers, `bindings` maps a controller to its target. Answers each case's steps and verdict as `logicly test show` prints the run; cancelling the call cancels the run |

A rung shows as text ladder: its comment as `//` lines, then its rung text, as `git diff` shows a routine in an [ACD repository](Commit-an-ACD-repository).

```text
Ref:      MainProgram/Main:0
// Seal the line in until the stop button is pressed.
[XIC(StartPressed) ,XIC(LineRunning) ]XIO(Motor.Stop)OTE(LineRunning);
```

Each answer is text and the same answer as structured JSON. A reference that names nothing is a tool error naming the program, routine, rung or tag and what is there instead. A workspace with several projects takes `project` on each call. See [Connect a coding agent](Connect-a-coding-agent).

### Registering it

`logicly mcp install` adds a server named `logicly` to each coding agent whose configuration is in your home directory, and leaves out the others. Everything else in each file stays as it was, comments included. An entry named `logicly` that runs something else is replaced; one that already runs this command is left alone. The output lists each file under **New**, **Replaced** or **Current**. **Settings > Agents** does the same as `--user`.

| Agent                          | `--user` writes                                    | In a repository         |
| ------------------------------ | -------------------------------------------------- | ----------------------- |
| Claude Code                    | `~/.claude.json`, through its `claude mcp` command | `.mcp.json`             |
| Codex                          | `~/.codex/config.toml`                             | `.codex/config.toml`    |
| Cursor                         | `~/.cursor/mcp.json`                               | `.cursor/mcp.json`      |
| Gemini CLI                     | `~/.gemini/settings.json`                          | `.gemini/settings.json` |
| OpenCode                       | `~/.config/opencode/opencode.json`                 | `opencode.json`         |
| Copilot (VS Code, Copilot CLI) | `~/.copilot/mcp-config.json`                       | `.mcp.json`             |
| Amp                            | `~/.config/amp/settings.json`                      | `.amp/settings.json`    |

With `--user`, each entry runs this `logicly` by its full path, so an agent opened from a desktop launcher, whose `PATH` may not hold Logicly's folder, still finds it. An upgrade replaces Logicly at the same path, so the entries stay right. Without it, the entries go in the current folder's files and run `logicly` from `PATH`, so a repository can share them with everyone who clones it. Claude Code and Amp ask before they start a server a repository names, and Codex reads a repository's file once you trust the project. Gemini CLI starts no server, your own included, in a folder you have not trusted.

Where an agent keeps its file elsewhere, the install follows `CLAUDE_CONFIG_DIR`, `CODEX_HOME`, `GEMINI_CLI_HOME`, `COPILOT_HOME` and `XDG_CONFIG_HOME` as that agent does. If one file cannot be written, the command names it and the agents it did register with, and exits 2. Start a new agent session afterwards.

## mcp

```text
logicly mcp [OPTIONS]
logicly mcp <COMMAND>
```

Serve the workspace to a coding agent over the Model Context Protocol on stdio, where no tool writes the tree or runs on hardware, and register it with each agent

### Commands

| Name      | Description                                                                                                                                               |
| --------- | --------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `install` | Register this server with each coding agent found here, in the repo's config for each, or with --user in the user's, keeping everything else in each file |

### Options

| Name                | Description                                                                         |
| ------------------- | ----------------------------------------------------------------------------------- |
| `--workspace <DIR>` | The workspace to serve, or any directory inside it (default: the working directory) |

## mcp install

```text
logicly mcp install [OPTIONS]
```

Register this server with each coding agent found here, in the repo's config for each, or with --user in the user's, keeping everything else in each file

### Options

| Name     | Description                                                                            |
| -------- | -------------------------------------------------------------------------------------- |
| `--user` | Register it for this user, in each agent's own config, which it reads in every project |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
