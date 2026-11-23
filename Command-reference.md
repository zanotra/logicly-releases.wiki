# Command reference

These pages cover the user-facing commands, arguments and options in **Logicly 0.18.1**.
Task guides explain the workflow; command pages give exact syntax and defaults from the released CLI.

```sh
logicly --help
logicly test run --help
logicly help test run
```

## Common options and output

| Option                  | Meaning                                                          |
| ----------------------- | ---------------------------------------------------------------- |
| `--json`                | JSON on stdout: one document, or one object per line for streams |
| `-h`, `--help`          | Help for the current command                                     |
| `-v`, `--version`, `-V` | Installed Logicly version                                        |

Results go to stdout and diagnostics to stderr.
`scripting run` forwards arguments to Python and refuses `--json`, as does `mcp`, whose stdout carries the Model Context Protocol, and `git clean`, `git textconv` and `git pre-commit`, whose stdout Git reads.
Angle brackets in syntax mean a required argument; square brackets mean optional.
Replace example paths, addresses and IDs with yours.

Project commands normally choose `--project`, then the project whose tree or folder contains the current directory, then the workspace's only project.
Controller commands choose `--target`, or the only registered target when supported.
Commands that need a daemon generally start it automatically; history readers, `mcp`, `git` (all but `git clean`) and local transforms work without it.

## Installation and service

| Command                        | Purpose                                                        |
| ------------------------------ | -------------------------------------------------------------- |
| [start](CLI-start)             | Start or reuse the daemon and print the viewer URL             |
| [stop](CLI-stop)               | Stop the daemon and wait for cleanup                           |
| [status](CLI-status)           | Daemon, workspaces, engines and active operations              |
| [engine](CLI-engine)           | Diagnose the local engine and capabilities                     |
| [updates](CLI-updates)         | Check availability and automatic-check preference              |
| [upgrade](CLI-upgrade)         | Install a release or update the desktop app                    |
| [agent](CLI-agent)             | Enroll remote engines and install/manage their Windows service |
| [certificate](CLI-certificate) | Show, install or remove the HTTPS certificate                  |
| [scripting](CLI-scripting)     | Run scripts, and check or repair scripting                     |
| [skills](CLI-skills)           | Install the bundled coding-agent instructions                  |
| [standard](CLI-standard)       | Add, apply and show the standard a workspace is written to     |

## Projects and files

| Command                    | Purpose                                                                               |
| -------------------------- | ------------------------------------------------------------------------------------- |
| [workspace](CLI-workspace) | Add, list and disconnect workspaces                                                   |
| [project](CLI-project)     | Remove projects and generate simulation copies                                        |
| [explode](CLI-explode)     | Import L5X or ACD                                                                     |
| [implode](CLI-implode)     | Validate and export L5X or ACD                                                        |
| [validate](CLI-validate)   | Static findings and coverage                                                          |
| [check](CLI-check)         | Validate, changes, rules and specs as one report, journaled, with a pass or fail exit |
| [verify](CLI-verify)       | Compile through Studio and save the result                                            |
| [convert](CLI-convert)     | Export for another Studio revision                                                    |
| [index](CLI-index)         | Project inventory and cross-reference index                                           |
| [search](CLI-search)       | Find names, rung text and comments                                                    |
| [inspect](CLI-inspect)     | Tag, type, AOI and module definitions and uses                                        |
| [changes](CLI-changes)     | Compare objects or rungs against commits or the last load                             |
| [rung](CLI-rung)           | Read a project reference, render SVG, or inspect a live rung with `rung state`        |
| [mcp](CLI-mcp)             | Serve the project to a coding agent over MCP, never writing it or hardware            |
| [git](CLI-git)             | Commit ACDs with their exported tree, and diff routines as ladder                     |

## Viewer and controller

| Command                  | Purpose                                                   |
| ------------------------ | --------------------------------------------------------- |
| [show](CLI-show)         | Navigate connected viewers to a reference                 |
| [pin](CLI-pin)           | Saved references and notes                                |
| [watch](CLI-watch)       | Saved viewer watch list                                   |
| [events](CLI-events)     | Follow viewer/navigation/reload events                    |
| [target](CLI-target)     | Register, probe, read/change mode, arm and disarm         |
| [tag](CLI-tag)           | Declare a project tag, or list/read/write/watch live tags |
| [routine](CLI-routine)   | Stream live operands and instruction states               |
| [download](CLI-download) | Load a project onto the target                            |
| [upload](CLI-upload)     | Compare the target's program with the workspace           |

## Testing and simulation

| Command                | Purpose                                                            |
| ---------------------- | ------------------------------------------------------------------ |
| [test](CLI-test)       | Validate, run, follow, cancel, rerun and compare tests             |
| [harness](CLI-harness) | Write the harness section of the workspace's logicly.yaml          |
| [history](CLI-history) | Query recorded runs, verifications, loads, simulations and reports |
| [report](CLI-report)   | Merge check reports produced by separate jobs                      |
| [sim](CLI-sim)         | Run models interactively and read simulation history               |
| [echo](CLI-echo)       | Create/remove Echo controllers, snapshots and clock controls       |

## Exit codes

| Code  | General meaning                                                                            |
| ----- | ------------------------------------------------------------------------------------------ |
| `0`   | Success                                                                                    |
| `1`   | Findings or a negative result, such as a test failure, different upload or regression      |
| `2`   | Bad arguments, unavailable operation, target/engine problem, or test setup/execution error |
| `130` | Cancelled by interruption                                                                  |
| `141` | Output reader closed, such as a pipe to `head`                                             |

Read the command's own notes for exceptions.
In particular, test-run validation failures exit `2` because nothing ran, and `scripting run` returns the script's exit code.

[Troubleshooting](Troubleshooting) · [Python API](Python-automation) · [Test spec reference](Test-spec-reference)
