# Python automation

Use Python for repeatable project edits, live tag operations and plant models.
The managed environment includes the matching Logicly SDK, NumPy and PyYAML.

## Migrate from the 0.8.1 SDK

Logicly 0.9.0 replaced the SDK's root API with six namespaces: `logicly.project`,
`logicly.workspace`, `logicly.target`, `logicly.model`, `logicly.bench` and `logicly.errors`.
Scripts and models written for 0.8.1 do not run on 0.9.0 until they are migrated.

This is a breaking interface change. Operations take an explicit resource first, names and keyword
arguments use camelCase, and classes use PascalCase. Resource fields remain readable; Python
protocols and model callbacks such as `with`, iteration, `setup` and `tick` keep their spelling.
There are no compatibility aliases. Migrate scripts and their models together:

| Previous API                                       | Namespaced API                                                                                          |
| -------------------------------------------------- | ------------------------------------------------------------------------------------------------------- |
| Root `transform`, `connect`, `Model`, `bench`      | `logicly.project.transform`, `logicly.workspace.connect`, `logicly.model.Model`, `logicly.bench.create` |
| Workspace and target methods                       | `logicly.workspace.getTarget(workspace, name)` and `logicly.target.<operation>(target, ...)`            |
| Tree, routine, rung and declaration methods        | Resource-first functions in the [project reference](Python-project-reference)                           |
| Model `watch`, `tags`, `interval`, `tick_deadline` | `watchTags`, `ownedTags`, `intervalSeconds`, `tickDeadlineSeconds`                                      |
| `turn.write(tag, value)`                           | `logicly.model.write(turn, {tag: value})`                                                               |
| Bench `tags=`, `.set`, `.run_until`                | `initialValues=`, `logicly.bench.setValues`, `logicly.bench.runUntil`                                   |
| Root exceptions, `Findings`, `Unmet`               | `logicly.errors`, `ValidationFailed`, `ExpectationFailed`                                               |

CLI flags, YAML specs, project files and recorded run formats keep their existing spelling.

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

with logicly.project.transform("Conveyor", dryRun=True) as tree:
    logicly.project.renameTag(tree, "LineRunning", "ConveyorRunning", scope="controller")

print(tree.report)
```

Run this from the workspace containing the Conveyor tree.
The dry run validates and reports proposed files without saving.
Inspect `unreachedReferences`, `discardedValues` and warnings as well as `affectedFiles`.
Remove `dryRun=True` only when you intend to apply the edit.

Transforms run in process and need no daemon, engine or controller.
Validation errors and exceptions inside the block save nothing.
A file-save failure can be partial and reports the exact files written and not written.

## Read a live target

```python
import logicly

with logicly.workspace.connect() as workspace:
    target = logicly.workspace.getTarget(workspace, "echo")
    for reading in logicly.target.read(target, ["Motor.Cmd.Start", "Motor.Sts.Running"]).values():
        print(reading)
```

`logicly.workspace.connect()` selects the current workspace and finds the daemon as the CLI does.
Pass a registered workspace name to select it explicitly.
It never arms a hardware target.

For a series of writes, use `with logicly.target.hold(target, "run"):` to exclude other writers.
The hold is released when the block exits. It grants no hardware permission and restores no values.
Use YAML tests when you need a recorded verdict and automatic case restoration.

## API reference

| Area                                         | Reference                               |
| -------------------------------------------- | --------------------------------------- |
| Rungs, tags, types and checked file saves    | [Project API](Python-project-reference) |
| Workspaces, reads, writes, watches and holds | [Target API](Python-target-reference)   |
| Plant models and offline model benches       | [Model API](Python-model-reference)     |
| Refusals, validation and partial outcomes    | [Errors](Python-errors)                 |

[Download scripts](Examples) · [Python command](CLI-python)
