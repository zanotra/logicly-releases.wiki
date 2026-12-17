# scripting

Run your automation scripts with scripting, which also runs models and transforms, and check or repair it.

## Example

```sh
logicly scripting status
logicly scripting run rename_tag.py plc/Conveyor
logicly scripting run -c "import logicly; print(logicly.__all__)"
```

## What to know

The rename example runs from the root of a workspace holding Conveyor in `plc/Conveyor/` and the [downloaded script](Examples). It defaults to a dry run.

Logicly prepares scripting by itself: the daemon does it as it starts after an install or an update. It installs this release's Python interpreter and the Logicly SDK, nothing else, from the kit the installation carries, and downloads nothing. A test run, a session or a script's hold on a target started meanwhile waits for it.

`status` says whether it is ready and why the last prepare failed. `prepare` prepares it again, to repair it; it is refused during runs or sessions, and waits for a prepare already under way. `--kit` names another kit, a file on the daemon's machine for its platform and release.

`run` forwards arguments to Python. Use `-` for standard input, `-c` for a short command or `-m` for a module. It returns the script's exit code and refuses `--json`. Where this release has not prepared scripting yet, it starts the daemon to prepare it first. It leaves a broken set for `prepare`. With `LOGICLY_DAEMON` set it prepares nothing, since that daemon prepares its own machine: run `logicly scripting prepare` once with `LOGICLY_DAEMON` unset. See [Python automation](Python-automation).

`logicly python` was this command's name before; typing it says to use `logicly scripting`.

## scripting

```text
logicly scripting [OPTIONS] <COMMAND>
```

### Commands

| Name                            | Description                                                                                        |
| ------------------------------- | -------------------------------------------------------------------------------------------------- |
| [`status`](#scripting-status)   | Read whether scripting is ready on the daemon's machine, without preparing it                      |
| [`prepare`](#scripting-prepare) | Prepare scripting again: this release's Python interpreter and logicly, in Logicly's own directory |
| [`run`](#scripting-run)         | Run a script, or any interpreter arguments, with scripting's interpreter                           |

## scripting status

```text
logicly scripting status [OPTIONS]
```

Read whether scripting is ready on the daemon's machine, without preparing it

## scripting prepare

```text
logicly scripting prepare [OPTIONS]
```

Prepare scripting again: this release's Python interpreter and logicly, in Logicly's own directory

### Options

| Name           | Description                                                                                                    |
| -------------- | -------------------------------------------------------------------------------------------------------------- |
| `--kit <FILE>` | A kit for this machine and release, logicly-scripting-&lt;platform&gt;.tar, in place of the installation's own |

## scripting run

```text
logicly scripting run [OPTIONS] [ARGS]...
```

Run a script, or any interpreter arguments, with scripting's interpreter

### Arguments

| Name        | Description                                                                   |
| ----------- | ----------------------------------------------------------------------------- |
| `[ARGS]...` | What the interpreter is given: a script and its arguments, or its own options |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
