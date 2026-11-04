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

A consumed tag loses its producer when the copy removes the module that produces it, so the copy makes it an ordinary controller tag of the same type.
A model can own and write it in place of the other controller.

## Link two controllers

Two controllers that exchange produced and consumed tags can both run on one Echo box.
Register a target for each Echo controller, then keep each project's module for the other controller with `--link`:

```sh
logicly target add LineCtl 192.0.2.81 --via Echo-pc --via Studio-pc
logicly target add SkidCtl 192.0.2.82 --via Echo-pc --via Studio-pc
logicly project sim LineCtl --link SkidPeer=SkidCtl
logicly project sim SkidCtl --link LinePeer=LineCtl
```

Each linked module stays in the copy with the partner target's address and keying turned off, and the tags consumed through it stay consumed.
Load each copy onto its own target, and the two exchange data over Echo as the real controllers do.
A rebuild keeps the links and follows a target to its current address.

Only a controller module on one of the local controller's Ethernet ports can be linked.
The copy refuses a link together with `--processor` or `--revision`, and refuses a safety tag consumed through a link.

Supported retargeting families are CompactLogix 5380 and ControlLogix 5580, including the catalog forms accepted by the command.
Revision conversion cannot downgrade the parent.
Retargeting refuses safety logic, motion tags, redundancy and module-bound tasks.
It also refuses unsupported I/O references rather than leaving them connected to absent modules.

## Safety I/O

A safety controller keeps its safety task in the copy, and its CIP Safety modules are redirected like the others.
Safety logic cannot read a standard tag, and nothing outside the safety logic can write a safety tag, so each safety input gets two tags:

- `SIM_Local_1_I`, a standard tag that a test or model writes.
- `SIM_Local_1_I_Safety`, the safety tag the logic reads. The controller copies the standard tag into it through the safety tag map.

A safety output becomes the safety tag `SIM_Local_2_O`, which a test reads.

```sh
logicly tag write --target SkidCtl SIM_Local_1_I.Pt00.Data=1
logicly tag read --target SkidCtl SIM_Local_1_I_Safety.Pt00.Data SIM_Local_2_O.Pt00.Data
```

The copy's safety logic no longer matches the parent's safety signature.
So the copy clears its safety lock and signature, and the command says so; the parent is unchanged.
A controller that is still safety-locked accepts only a signed project and refuses the copy: unlock the controller in Studio before the download.

## Add model-owned tags

A model can declare tags that exist only in the simulation, such as a contactor feedback bit.
Set up scripting, then include each model:

```sh
logicly scripting prepare
logicly project sim MotorBench --name MotorBenchSim --model models/motor_feedback.py
```

The model's `tags` declarations become controller tags in the derived project.
They are not added to the parent project.
Declare the same model in the `harness` section of the workspace's `logicly.yaml` to run it on the emulator:

```yaml
version: 1
harness:
  project: MotorBenchSim
  models:
    - models/motor_feedback.py
```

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
