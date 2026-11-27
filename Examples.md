# Downloadable examples

These are generic projects for learning Logicly.
Download each file using **Save link as**, preserving the folder layout shown below.
The examples target Logicly 0.20.0, including its Python SDK.

## Conveyor: browse and edit

- [Conveyor.L5X](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/examples/Conveyor.L5X)
- [rename_tag.py](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/examples/rename_tag.py)

Follow [First project](First-project) to import Conveyor.
It includes ladder, structured text, a UDT, an AOI, program tags and physical I/O mapping for browsing.
Its primary tags are `Motor.Start`, `Motor.Stop`, `LineRunning` and program-local `StartPressed`.

Preview a declaration-and-reference rename:

```sh
logicly scripting run rename_tag.py Conveyor
```

Add `--apply` to save it, then review Changes in the viewer.
The script renames `LineRunning` to `ConveyorRunning`; it is intended to be applied once to the original example.

## MotorBench: test behavior

- [MotorBench.L5X](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/examples/MotorBench.L5X)
- [motor-seal-in.yaml](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/examples/tests/specs/motor-seal-in.yaml)
- [motor-stop-priority.yaml](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/examples/tests/specs/motor-stop-priority.yaml)
- [motor-stopped.yaml fragment](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/examples/tests/fragments/motor-stopped.yaml)

```text
motor-tests/
  MotorBench/
  tests/
    specs/
      motor-seal-in.yaml
      motor-stop-priority.yaml
    fragments/
      motor-stopped.yaml
```

Import MotorBench into this workspace, then save the YAML files at the shown paths.
Its tags are `Motor.Cmd.Start`, `Motor.Cmd.Stop` and `Motor.Sts.Running`, which differ from Conveyor's tags.

```sh
logicly test validate tests/specs --project MotorBench
```

The first spec checks start, seal-in and stop.
The second uses a shared fragment and two `each` cases to check stop priority with Start both off and on.
Follow [Run tests](Run-tests) to load the project onto a compatible Echo controller and execute them.
They need no plant model.

## Motor feedback: model behavior

- [motor_feedback.py](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/examples/models/motor_feedback.py)
- [bench_feedback.py](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/examples/bench_feedback.py)

Save the model as `models/motor_feedback.py` and the bench script at the workspace root.

```sh
logicly scripting run bench_feedback.py
```

Expected output:

```text
Feedback delay and stop checked at t=0.4s; 5 writing turns
```

This checks a delayed feedback signal without a controller.
The model reads `Motor.Sts.Running` and writes its own `SIM_MotorFeedback` BOOL.
Use [Simulation projects](Simulation-projects) to add that owned tag to a derived MotorBench project before hosting the model on Echo.

## Line: a standard

[standard.yaml](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/examples/standards/line/standard.yaml) and [conventions.md](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/examples/standards/line/conventions.md) are a standard for the Conveyor project.
Save both in a folder named `line`, then add it to your library and apply it, as [Standards](Standards) describes.

## Editor schemas

- [Test spec v2 schema](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/examples/schemas/test-spec-v2.schema.json)
- [Fragment v2 schema](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/examples/schemas/test-spec-fragment-v2.schema.json)
- [Standard schema](https://raw.githubusercontent.com/wiki/zanotra/logicly-releases/examples/schemas/standard.schema.json)

The specs include public schema URLs for compatible YAML editors.
`logicly test validate` adds project-aware checks beyond schema validation.

## What was checked

The L5X files were imported, validated and exported with Logicly 0.20.0.
The specs were validated against MotorBench, including fragment expansion.
The rename and offline bench scripts were run with 0.20.0's scripting.
The Line standard was added to a library, applied to Conveyor and checked with `logicly check`.
These checks do not claim an Echo or physical-controller execution of the downloadable tests.

[Test spec reference](Test-spec-reference) · [Python automation](Python-automation)
