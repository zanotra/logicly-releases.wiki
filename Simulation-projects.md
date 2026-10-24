# Simulation projects

A simulation project is a generated copy of a production project for Echo.
It removes physical I/O modules and replaces supported module references with controller tags that a test or model can drive.

## Create the copy

From the workspace containing Conveyor:

```sh
logicly project sim Conveyor --name ConveyorSim --processor controllogix-5580 --revision 38.11
```

Choose a processor and revision supported by your Echo installation.
The command registers `ConveyorSim`, creates its tree under `.logicly/derived/`, exports its L5X and reports added, changed and removed file counts.
Inspect the generated tags and I/O mapping before loading the copy:

```sh
logicly rung MainProgram/IOMap --project ConveyorSim
```

In this example, the input reference `Local:1:I.Data.0` becomes `SIM_Local_1_I.Data.0`, and the output becomes `SIM_Local_2_O.Data.0`.
These are controller tags in the generated project, available for simulated I/O.

Supported retargeting families are CompactLogix 5380 and ControlLogix 5580, including the catalog forms accepted by the command.
Revision conversion cannot downgrade the parent.
Retargeting refuses safety logic, motion tags, redundancy and module-bound tasks.
It also refuses unsupported I/O references rather than leaving them connected to absent modules.

## Add model-owned tags

A model can declare tags that exist only in the simulation, such as a contactor feedback bit.
Prepare Python, then include each model:

```sh
logicly python prepare
logicly project sim MotorBench --name MotorBenchSim --model tests/models/motor_feedback.py
```

The model's `tags` declarations become controller tags in the derived project.
They are not added to the parent project.
Register the same model on the emulator target to run it:

```sh
logicly target add echo 192.0.2.10 --via studio --model tests/models/motor_feedback.py
```

This replaces the target entry, so include all its intended settings.
The [Examples](Examples) page provides the model and explains which project to use.

## Rebuild after parent edits

Run the same `project sim` command again after changing the parent or model declarations.
Treat the derived copy as generated output: make persistent changes in the parent or model instead.
Derivation or validation refusals leave the previous generated copy intact.
An error after installation, such as failure to restart file watching, can leave the new build in place.
Read the named tree/export and recovery message before relying on the resulting copy; a nonzero exit does not always mean the previous build remains installed.

Validate, verify and download the generated project as you would any other project.
Creating a simulation copy does not create an Echo controller or download it.

[Project command](CLI-project) · [Plant models](Plant-models) · [Studio operations](Studio-operations)
