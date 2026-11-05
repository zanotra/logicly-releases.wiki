# Connect a coding agent

Give an agent that speaks the Model Context Protocol (MCP) access to your project: it reads the routines, tags, cross-reference, uncommitted changes and check reports, validates and checks the tree, and runs your specs on an emulator.
The agent still edits the tree's files; no tool writes them, and none runs anything on hardware.

## Add the server

Logicly's MCP server is the `logicly mcp` command. Your agent starts it when a session begins, in the folder you opened the agent in.

Open **Settings > Agents** and choose **Install** under **MCP server**. This registers the server for your user on the server's machine with each agent found there: Claude Code, Codex, Cursor, Gemini CLI, OpenCode, Copilot in VS Code or the Copilot CLI, and Amp. Each then starts it in every project; in a folder that is not a Logicly workspace, its tools answer that there is nothing to read.
From a terminal on that machine, the same is:

```sh
logicly mcp install --user
```

To keep the registration with one repository instead, run this from the workspace folder, which writes each agent's file there:

```sh
logicly mcp install
```

For another client, add a stdio server whose command is `logicly` with the argument `mcp`. A client that does not start servers in the workspace folder also needs `--workspace` and the folder's path:

```json
{
  "mcpServers": {
    "logicly": {
      "command": "logicly",
      "args": ["mcp", "--workspace", "/home/you/plants/line3"]
    }
  }
}
```

Only running specs needs a daemon: start one with `logicly start` before the agent calls `run_specs`, or `check` with a target. Start a new agent session after adding the server, and check that the agent lists the `logicly` tools. Run the install again if you move Logicly; **Settings > Agents** marks an entry that runs something else as **Stale**. See [mcp](CLI-mcp#registering-it) for each agent's file.

## Ask about the project

Use the Conveyor example's names, or your own:

> Where is StartPressed written?

The agent calls `xref` and answers with the rung that writes it, `MainProgram/IOMap:0`, and the rungs that read it.

> Read rung 1 of MainProgram/Main and explain what it does.

The agent calls `read_rung` or `explain_rung`. `explain_rung` adds each tag's declaration and the other rungs that write or read the same tag, so the agent can say what else drives an output.

> What have I changed since the last commit?

The agent calls `diff`, which compares the working tree with `HEAD`, or with any commit you name.

## Check and test a change

> Check my change, and run the specs on the bench emulator.

The agent calls `validate` after an edit, then `check`, which records a check report as `logicly check` does, and `run_specs` with `target` set to `bench`. Each case's verdict comes back as `logicly test show` prints the run, and the run is in the workspace's history beside a person's.

A run the agent asks for goes only to a target that answers as an emulator. On hardware the engine refuses every case and writes nothing, even where a person has armed the target. Testing on hardware stays a person's job, with `logicly test run` under the [hardware write rules](Hardware-writes).

## The tools

| Tool            | Use it to                                                        |
| --------------- | ---------------------------------------------------------------- |
| `list_programs` | Find the programs, routines and add-on instructions              |
| `read_rung`     | Read a rung, or a whole routine                                  |
| `read_tags`     | Read tag declarations                                            |
| `xref`          | Find where a tag or member is written and read, in scan order    |
| `diff`          | See rungs, structured text lines and tags changed since a commit |
| `get_report`    | Read a recorded check report, a page of results at a time        |
| `explain_rung`  | Read a rung with every tag's declaration and its other users     |
| `validate`      | Validate the tree as it is now, a page of findings at a time     |
| `check`         | Check the tree, record the report and read it back               |
| `run_specs`     | Run specs on an emulator through the running daemon              |

References use the [usual forms](References-and-rung-text): `MainProgram/Main:3` for a rung, `AOI:Debounce/Logic:0` in an add-on instruction.
Each call reads the files as they are now, so after an edit the agent's next call sees it.
No tool writes the tree or a controller other than an emulator: edits go through the files, and downloads, tag writes and arming through the other `logicly` commands, under the same [hardware write rules](Hardware-writes).

[mcp command](CLI-mcp) · [Work with an AI agent](AI-agent) · [References and rung text](References-and-rung-text)
