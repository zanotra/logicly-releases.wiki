# model

Scaffold a plant model from the simulation's mapping routine.

## Example

```sh
logicly model init --out tests/models/plant.py
```

## What to know

`init` reads the mapping routine of the simulation project the harness's specs resolve against, as its last `logicly project sim` built it, and writes a model whose `io` table holds each plain copy: one contact to one coil, a MOV or MOVE, or a COP of one element, between a `SIM_` member and one program tag. A system's harness gets one table per controller, its entries qualified by controller. Where the harness names one layout, the model plays it, and each signal of its parts and devices is listed for you to wire. See [Scaffold a model from the mapping routine](Plant-models#scaffold-a-model-from-the-mapping-routine).

Every other place that names a `SIM_` member is listed in the output, with the rung and why, and written as a comment, never put in the table: an inverted contact, a branch, a latch, structured text, a function block routine or an alias.

`--project` names the simulation project of a harness of one controller; without it, the harness's project is used, else the workspace's only simulation project. A system takes its controllers' projects, and refuses `--project`. `--out` is relative to the current directory. It refuses a file that already exists, naming it; a simulation whose mapping routine copies nothing plainly, naming what it lists instead; and a simulation built by a release before this one, naming the `logicly project sim` that builds it again.

It reads the checkout's files and needs no daemon.

## model

```text
logicly model [OPTIONS] <COMMAND>
```

### Commands

| Name   | Description                                                                                                                                                                                                                                                                                                                                 |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `init` | Write a model whose io is what the simulation's mapping routine copies, a table for each controller of a system, with the layout's signals to wire where the harness names one. Rungs that are not plain copies are listed, never put in the table. Hold the table against the I/O list; validate and every run then hold it to the routine |

## model init

```text
logicly model init [OPTIONS]
```

Write a model whose io is what the simulation's mapping routine copies, a table for each controller of a system, with the layout's signals to wire where the harness names one. Rungs that are not plain copies are listed, never put in the table. Hold the table against the I/O list; validate and every run then hold it to the routine

### Options

| Name                  | Description                                                                                                                                          |
| --------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| `--project <PROJECT>` | The simulation project of a harness of one controller (default: the harness's, else the only simulation registered). A system's are its controllers' |
| `--layout <LAYOUT>`   | The layout the model plays, as the harness names it (default: its only one)                                                                          |
| `--out <OUT>`         | Where to write the model; an existing file is refused [default: plant.py]                                                                            |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
