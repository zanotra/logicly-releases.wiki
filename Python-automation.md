# Python automation

Use Python for repeatable project edits, live tag operations and plant models.
Scripts run with **scripting**: Logicly's bundled CPython interpreter and matching `logicly` SDK alone (importing third-party packages raises `ModuleNotFoundError`).

## Check scripting

Logicly prepares scripting automatically on first start after an install or update, or when you run a script. It uses the bundled kit offline with no download; any test run or session started meanwhile waits for it.

```sh
logicly scripting status
```

If scripting is not ready, **Settings > General** shows its state (**Not prepared**, **Outdated**, **Needs repair**, or **Preparing**) with **Repair**, or run `logicly scripting prepare`.

## Run a script

```sh
logicly scripting run rename_tag.py plc/Conveyor
logicly scripting run -c "import logicly; print(logicly.__all__)"
logicly scripting run -m your_module
```

Arguments after `run` pass through to Python; `-` reads from standard input. The command returns the script's exit code and refuses `--json`.
The first example uses `rename_tag.py` from [Examples](Examples) from the root of a workspace with Conveyor imported to `plc/Conveyor/`.

A matching SDK wheel is also published for compatible CPython 3.15+ environments. Keep the SDK, CLI and daemon on the same release. Logicly-hosted plant models always run with built-in scripting.

## Make a checked project edit

```python
import logicly

with logicly.project.transform("plc/Conveyor", dryRun=True) as tree:
    logicly.project.renameTag(tree, "LineRunning", "ConveyorRunning", scope="controller")

print(tree.report)
```

A dry run validates and reports proposed changes without saving. Inspect `unreachedReferences`, `discardedValues`, warnings and `affectedFiles`, then remove `dryRun=True` to write the files.

Transforms run in process (no daemon, engine or controller needed). Validation errors or exceptions inside the block save nothing. A file-save failure can be partial and reports the exact files written and unwritten.

## Read a live target

```python
import logicly

with logicly.workspace.connect() as workspace:
    target = logicly.workspace.getTarget(workspace, "echo")
    for reading in logicly.target.read(target, ["Motor.Cmd.Start", "Motor.Sts.Running"]).values():
        print(reading)
```

`logicly.workspace.connect()` selects the current workspace (or pass a workspace name) and never arms a hardware target.

For a sequence of writes, wrap them in `with logicly.target.hold(target, "run"):` to block other writers while the block runs. A hold grants no hardware permission and restores no values; use YAML [test specs](Run-tests) when you need verdicts and automatic restoration.

## API reference

| Area                                         | Reference                               |
| -------------------------------------------- | --------------------------------------- |
| Rungs, tags, types and checked file saves    | [Project API](Python-project-reference) |
| Workspaces, reads, writes, watches and holds | [Target API](Python-target-reference)   |
| Plant models and offline model benches       | [Model API](Python-model-reference)     |
| Refusals, validation and partial outcomes    | [Errors](Python-errors)                 |

## Migrate from the 0.8.1 SDK

Logicly 0.9.0 replaced the flat root API with six namespaces (`logicly.project`, `logicly.workspace`, `logicly.target`, `logicly.model`, `logicly.bench` and `logicly.errors`). Operations take the resource first, names and keywords use `camelCase`, and classes use `PascalCase` (Python protocols and model callbacks like `setup` and `tick` keep their names). There are no compatibility aliases.

| Previous API                                       | Namespaced API                                                                                          |
| -------------------------------------------------- | ------------------------------------------------------------------------------------------------------- |
| Root `transform`, `connect`, `Model`, `bench`      | `logicly.project.transform`, `logicly.workspace.connect`, `logicly.model.Model`, `logicly.bench.create` |
| Workspace and target methods                       | `logicly.workspace.getTarget(workspace, name)` and `logicly.target.<operation>(target, ...)`            |
| Tree, routine, rung and declaration methods        | Resource-first functions in the [project reference](Python-project-reference)                           |
| Model `watch`, `tags`, `interval`, `tick_deadline` | `watchTags`, `ownedTags`, `intervalSeconds`, `tickDeadlineSeconds`                                      |
| `turn.write(tag, value)`                           | `logicly.model.write(turn, {tag: value})`                                                               |
| Bench `tags=`, `.set`, `.run_until`                | `initialValues=`, `logicly.bench.setValues`, `logicly.bench.runUntil`                                   |
| Root exceptions, `Findings`, `Unmet`               | `logicly.errors`, `ValidationFailed`, `ExpectationFailed`                                               |

CLI flags, YAML specs, project files and run records did not change.

[Download scripts](Examples) · [Scripting command](CLI-scripting)
