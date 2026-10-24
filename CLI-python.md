# python

Prepare the managed Python environment and run your automation scripts.

## Example

```sh
logicly python status
logicly python prepare
logicly python run rename_tag.py Conveyor
logicly python run -c "import logicly; print(logicly.__all__)"
```

## What to know

The rename example runs from the workspace containing the imported Conveyor tree and the [downloaded script](Examples). It defaults to a dry run.

Preparation installs this release's Python, Logicly SDK, NumPy and PyYAML. An offline kit must match the daemon machine's platform and release. `--kit` names a file on that machine.

`--if-present` skips a missing or ready installation. `--preserve-daemon` preserves whether the public daemon was running. Preparation is blocked during runs or simulations.

`run` forwards arguments to Python. Use `-` for standard input, `-c` for a short command or `-m` for a module. It returns the script's exit code and refuses `--json`. See [Python automation](Python-automation).

## python

```text
logicly python [OPTIONS] <COMMAND>
```

### Commands

| Name      | Description                                                                       |
| --------- | --------------------------------------------------------------------------------- |
| `status`  | Read the daemon's managed Python state without preparing it                       |
| `prepare` | Install this release's Python, SDK, numpy and pyyaml into Logicly's own directory |
| `run`     | Run a script, or any interpreter arguments, with the prepared Python              |

## python status

```text
logicly python status [OPTIONS]
```

Read the daemon's managed Python state without preparing it

## python prepare

```text
logicly python prepare [OPTIONS]
```

Install this release's Python, SDK, numpy and pyyaml into Logicly's own directory

### Options

| Name                | Description                                                                                                           |
| ------------------- | --------------------------------------------------------------------------------------------------------------------- |
| `--if-present`      | Re-prepare an existing managed set; leave a fresh installation Python-free, and a prepare already under way to finish |
| `--preserve-daemon` | Prepare without changing whether the public daemon is running (for installers)                                        |
| `--kit <FILE>`      | The release's offline kit for this machine, logicly-python-&lt;platform&gt;.tar, already here                         |

## python run

```text
logicly python run [OPTIONS] [ARGS]...
```

Run a script, or any interpreter arguments, with the prepared Python

### Arguments

| Name        | Description                                                                   |
| ----------- | ----------------------------------------------------------------------------- |
| `[ARGS]...` | What the interpreter is given: a script and its arguments, or its own options |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
