# Command reference

These pages cover the user-facing commands, arguments and options in **Logicly 0.24.0**.
Task guides explain the workflow; command pages give exact syntax and defaults from the released CLI.
`logicly --help` lists the commands under the same headings as this page, after a line pointing a coding agent at the skill pack (`logicly skills install`).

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
`scripting run` forwards arguments to Python and refuses `--json`, as do `git clean`, `git textconv` and `git pre-commit`, whose stdout Git reads.
Angle brackets in syntax mean a required argument; square brackets mean optional.
Replace example paths, addresses and IDs with yours.

Project commands normally choose `--project`, then the project whose tree or folder contains the current directory, then the workspace's only project.
Controller commands choose `--target`, or the only registered target when supported.
Commands that need a daemon generally start it automatically; history readers, `git` (all but `git clean`) and local transforms work without it.

## Projects and files

| Command                    | Purpose                                                                             |
| -------------------------- | ----------------------------------------------------------------------------------- |
| [workspace](CLI-workspace) | Add, list and disconnect workspaces                                                 |
| [project](CLI-project)     | Make, remove and list projects, and generate simulation copies                      |
| [explode](CLI-explode)     | Import L5X or ACD                                                                   |
| [implode](CLI-implode)     | Validate and export L5X or ACD                                                      |
| [convert](CLI-convert)     | Export for another Studio revision                                                  |
| [standard](CLI-standard)   | Bring standards in, write projects to them and show what a check holds a project to |
| [git](CLI-git)             | Commit ACDs with their exported tree, and diff routines as ladder                   |

## Reading the tree

| Command                | Purpose                                                                        |
| ---------------------- | ------------------------------------------------------------------------------ |
| [index](CLI-index)     | Project inventory and cross-reference index                                    |
| [search](CLI-search)   | Find names, rung text and comments                                             |
| [inspect](CLI-inspect) | Tag, type, AOI and module definitions and uses                                 |
| [rung](CLI-rung)       | Read a project reference, render SVG, or inspect a live rung with `rung state` |
| [changes](CLI-changes) | Compare objects or rungs against commits or the last load                      |

## Checks

| Command                        | Purpose                                                                               |
| ------------------------------ | ------------------------------------------------------------------------------------- |
| [validate](CLI-validate)       | Static findings and coverage                                                          |
| [check](CLI-check)             | Validate, changes, rules and specs as one report, journaled, with a pass or fail exit |
| [verify](CLI-verify)           | Compile through Studio and save the result                                            |
| [history](CLI-history)         | Query recorded runs, verifications, loads, sessions and reports                       |
| [report](CLI-report)           | Merge check reports produced by separate jobs                                         |
| [suppression](CLI-suppression) | Let a kind of finding stand at a place in one project, with its reason                |

## Testing and simulation

| Command                | Purpose                                                                                                                |
| ---------------------- | ---------------------------------------------------------------------------------------------------------------------- |
| [test](CLI-test)       | Validate, run, follow, cancel, rerun and compare tests                                                                 |
| [harness](CLI-harness) | Write the harness section of the workspace's logicly.yaml, check it alone, show its layouts and record its start state |
| [model](CLI-model)     | Scaffold a plant model from the simulation's mapping routine                                                           |
| [session](CLI-session) | Play the plant a step at a time, from a prompt or for an agent, and list, follow and stop sessions                     |
| [echo](CLI-echo)       | Create/remove Echo controllers, snapshots and clock controls                                                           |

## Controllers

| Command                  | Purpose                                                   |
| ------------------------ | --------------------------------------------------------- |
| [target](CLI-target)     | Register, probe, read/change mode, arm and disarm         |
| [tag](CLI-tag)           | Declare a project tag, or list/read/write/watch live tags |
| [routine](CLI-routine)   | Stream live operands and instruction states               |
| [download](CLI-download) | Load a project onto the target                            |
| [upload](CLI-upload)     | Compare the target's program with the workspace           |

## Viewer

| Command              | Purpose                                   |
| -------------------- | ----------------------------------------- |
| [show](CLI-show)     | Navigate connected viewers to a reference |
| [pin](CLI-pin)       | Saved references and notes                |
| [watch](CLI-watch)   | Saved viewer watch list                   |
| [events](CLI-events) | Follow viewer/navigation/reload events    |

## Setup and service

| Command                        | Purpose                                                                |
| ------------------------------ | ---------------------------------------------------------------------- |
| [start](CLI-start)             | Start or reuse the daemon and print the viewer URL                     |
| [stop](CLI-stop)               | Stop the daemon and wait for cleanup                                   |
| [restart](CLI-restart)         | Stop the daemon and start it again with its options                    |
| [status](CLI-status)           | Daemon, workspaces, engines and active operations                      |
| [engine](CLI-engine)           | Diagnose the local engine and capabilities                             |
| [updates](CLI-updates)         | Check availability and automatic-check preference                      |
| [upgrade](CLI-upgrade)         | Install a release or update the desktop app                            |
| [agent](CLI-agent)             | Enroll remote engines and install/manage their Windows service or task |
| [certificate](CLI-certificate) | Show, install or remove the HTTPS certificate                          |
| [skills](CLI-skills)           | Install the bundled coding-agent instructions                          |
| [scripting](CLI-scripting)     | Run scripts, and check or repair scripting                             |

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
