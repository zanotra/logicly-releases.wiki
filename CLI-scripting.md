# scripting

Set up scripting, the add-on that runs models, scripts and transforms, and run your automation scripts with it.

## Example

```sh
logicly scripting status
logicly scripting prepare
logicly scripting run rename_tag.py Conveyor
logicly scripting run -c "import logicly; print(logicly.__all__)"
```

## What to know

The rename example runs from the workspace containing the imported Conveyor tree and the [downloaded script](Examples). It defaults to a dry run.

Preparation installs this release's Python interpreter and the Logicly SDK, nothing else. An offline kit must match the daemon machine's platform and release. `--kit` names a file on that machine.

`--if-present` skips a machine where scripting is missing or ready. `--preserve-daemon` preserves whether the public daemon was running. Preparation is blocked during runs or simulations.

`run` forwards arguments to Python. Use `-` for standard input, `-c` for a short command or `-m` for a module. It returns the script's exit code and refuses `--json`. See [Python automation](Python-automation).

`logicly python` was this command's name before; typing it says to use `logicly scripting`.

## scripting

```text
logicly scripting [OPTIONS] <COMMAND>
```

### Commands

| Name      | Description                                                                                 |
| --------- | ------------------------------------------------------------------------------------------- |
| `status`  | Read whether scripting is ready on the daemon's machine, without preparing it               |
| `prepare` | Set up scripting: this release's Python interpreter and logicly, in Logicly's own directory |
| `run`     | Run a script, or any interpreter arguments, with scripting's interpreter                    |

## scripting status

```text
logicly scripting status [OPTIONS]
```

Read whether scripting is ready on the daemon's machine, without preparing it

## scripting prepare

```text
logicly scripting prepare [OPTIONS]
```

Set up scripting: this release's Python interpreter and logicly, in Logicly's own directory

### Options

| Name                | Description                                                                                                               |
| ------------------- | ------------------------------------------------------------------------------------------------------------------------- |
| `--if-present`      | Re-prepare scripting where it is set up; leave a fresh installation without it, and a prepare already under way to finish |
| `--preserve-daemon` | Prepare without changing whether the public daemon is running (for installers)                                            |
| `--kit <FILE>`      | The release's offline kit for this machine, logicly-scripting-&lt;platform&gt;.tar, already here                          |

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
