# Python automation

Use Python for repeatable project edits, live tag operations and plant models.
The managed environment includes the matching Logicly SDK, NumPy and PyYAML.

## Prepare Python

```sh
logicly python prepare
logicly python status
```

Or open **Settings > Python** and choose the preparation action.
For an offline machine, supply the matching release kit:

```sh
logicly python prepare --kit /path/to/logicly-python-linux-x64.tar
```

The kit must match the daemon's platform and Logicly release, and the file must be on that computer.

## Run a script

```sh
logicly python run rename_tag.py Conveyor
logicly python run -c "import logicly; print(logicly.__all__)"
logicly python run -m your_module
```

Arguments after `run` go to Python. `-` reads a script from standard input.
The command returns the script's exit code. It does not accept `--json`.
The first command uses the [downloadable rename example](Examples). Run it from the workspace containing the imported `Conveyor` tree and `rename_tag.py`.

The SDK is also available as a release wheel for a compatible CPython 3.12+ environment.
Choose the wheel for your OS and processor and install it with that environment's package installer.
Keep the SDK, CLI and daemon on the same release.
Logicly-hosted models use the managed environment.

## Make a checked project edit

```python
import logicly

with logicly.transform("Conveyor", dry_run=True) as tree:
    tree.tags.rename("LineRunning", "ConveyorRunning", scope="controller")

print(tree.report)
```

Run this from the workspace containing the Conveyor tree.
The dry run validates and reports proposed files without saving.
Inspect `unreached`, `discarded` and warnings as well as the file list.
Remove `dry_run=True` only when you intend to apply the edit.

Transforms run in process and need no daemon, engine or controller.
Validation errors and exceptions inside the block save nothing.
A file-save failure can be partial and reports the exact files written and not written.

## Read a live target

```python
import logicly

with logicly.connect() as workspace:
    target = workspace.target("echo")
    for reading in target.read(["Motor.Cmd.Start", "Motor.Sts.Running"]).values():
        print(reading)
```

`connect()` selects the current workspace and finds the daemon as the CLI does.
Pass a registered workspace name to select it explicitly.
It never arms a hardware target.

For a series of writes, use `with target.hold("run"):` to exclude other writers.
The hold is released when the block exits. It grants no hardware permission and restores no values.
Use YAML tests when you need a recorded verdict and automatic case restoration.

## API reference

| Area                                       | Reference                               |
| ------------------------------------------ | --------------------------------------- |
| Rungs, tags, types and checked file saves  | [Project API](Python-project-reference) |
| Sessions, reads, writes, watches and holds | [Target API](Python-target-reference)   |
| Plant models and offline model benches     | [Model API](Python-model-reference)     |
| Refusals, validation and partial outcomes  | [Errors](Python-errors)                 |

[Download scripts](Examples) · [Python command](CLI-python)
