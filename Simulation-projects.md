# Simulation projects

A simulation project is a generated copy of a production project for Echo.
It removes physical I/O modules and replaces supported module references with controller tags that a test or model can drive.

## Create the copy

From the workspace containing Conveyor:

```sh
logicly project sim Conveyor --name ConveyorSim --processor controllogix-5580 --revision 38.11
```

Choose a processor and revision supported by your Echo installation.
The command registers `ConveyorSim` in `.logicly/derived/projects.json`, which stays on your machine so the build never changes the committed register, creates its tree under `.logicly/derived/`, exports its L5X and reports added, changed and removed file counts. `logicly project sim ConveyorSim` rebuilds it as it was built.
A fresh clone does not have it until it is built. Where `logicly.yaml`'s `harness.project` names it, record the build in [`harness.build`](Files-and-configuration#build-the-harness-project), and a clone is told the whole command.
Inspect the generated tags and I/O mapping before loading the copy:

```sh
logicly rung MainProgram/IOMap --project ConveyorSim
```

In this example, the input reference `Local:1:I.Data.0` becomes `SIM_Local_1_I.Data.0`, and the output becomes `SIM_Local_2_O.Data.0`.
These are controller tags in the generated project, available for simulated I/O.

A card in a rack-optimized adapter's image keeps its slot: Studio's alias `Rack:1:I` for `Rack:I.Data[1]` becomes the alias `SIM_Rack_1_I` for `SIM_Rack_I.Data[1]`.
Trend pens follow the tags they name.

An add-on instruction parameter, tag or data type member of a removed card's module-defined type gets the controller tag's type instead.
So an add-on instruction that takes the card's data as an InOut still takes `SIM_Rack_3_I` exactly.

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
A link works with `--processor` and `--revision` too, so a parent Echo cannot run as it is, such as one at revision 30, can still be linked: a linked module on an Ethernet port the new controller lacks moves to its first one.
The copy refuses a safety tag consumed through a link.

## Retargeting, GSV/SSV and Studio rules

Supported retargeting families are CompactLogix 5380 and ControlLogix 5580.
A family keeps the parent's own catalog when Echo emulates it, so the copy has the memory the parent was sized for; a parent from another family gets the largest catalog, `5069-L3100ERM` or `1756-L85E`.
Name a catalog, such as `--processor 5069-L340ER`, to choose one.
Revision conversion cannot downgrade the parent.
Retargeting refuses safety logic, motion tags, redundancy and module-bound tasks.

A GSV of a removed module's `MODULE` object reads a tag standing for the attribute, and an SSV of its `Mode` writes one, so a model can drive what the logic reads of a module:

- `GSV(Module,M910,EntryStatus,M910_COM)` becomes `MOVE(SIM_M910_EntryStatus,M910_COM)`, and in structured text `M910_COM := SIM_M910_EntryStatus;`.
- `SIM_M910_EntryStatus` is an `INT` that starts at `16#4000`, Running, so the module reads as running until a model writes it.
- The other attributes a tag can stand for are `FaultCode`, `FaultInfo`, `FirmwareSupervisorStatus`, `ForceStatus`, `Instance` and `Mode`, each of the type Studio's help gives it, starting at 0.

`Local` and a linked module keep their GSV and SSV.

A project at revision 36 or later is built with the current spelling of every instruction Logix renamed, `EQ` for `EQU` and `MOVE` for `MOV` among them, since Studio 36 and later refuses the old ones in an L5X; the build says how many it respelled (`renamed_instructions` and `renamed_rungs` in JSON).

The copy refuses I/O references it cannot redirect rather than leaving them connected to absent modules: a GSV of a module's `Path`, an SSV of any attribute but `Mode`, a module reference in a task, a data log or an alarm definition, or a module layout it cannot read.
It lists every one it finds in one refusal, a line each with the file or rung it is in.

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
Include each model:

```sh
logicly project sim MotorBench --name MotorBenchSim --model tests/models/motor_feedback.py
```

The model's `tags` declarations become controller tags in the derived project.
They are not added to the parent project.
Declare the same model in the `harness` section of the workspace's `logicly.yaml` to run it on the emulator:

```yaml
version: 1
harness:
  project: MotorBenchSim
  models:
    - tests/models/motor_feedback.py
```

The [Examples](Examples) page provides the model and explains which project to use.

In a [system of controllers](Files-and-configuration#a-system-of-controllers), a model names each owned tag with its controller's name, such as `line/SIM_Faults`.
Build each controller's simulation under the project name its controller names; each build declares only the tags owned for its controller.

## Rebuild after parent edits

Run the same `project sim` command again after changing the parent or model declarations.
A build also records which tag stands for each removed module, which [`logicly model init`](Plant-models#scaffold-a-model-from-the-mapping-routine) and the check of a model's `io` read. A simulation built by an earlier release has no such record: build it again before using either.
Treat the derived copy as generated output: make persistent changes in the parent or model instead.
Derivation or validation refusals leave the previous generated copy intact.
An error after installation, such as failure to restart file watching, can leave the new build in place.
Read the named tree/export and recovery message before relying on the resulting copy; a nonzero exit does not always mean the previous build remains installed.

Validate, verify and download the generated project as you would any other project.
Creating a simulation copy does not create an Echo controller or download it.

[Project command](CLI-project) · [Plant models](Plant-models) · [Studio operations](Studio-operations)
