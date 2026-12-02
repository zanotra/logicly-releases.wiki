# sim

Run the harness's models on a target for interactive use, or read simulation history.

## Example

```sh
logicly sim --target echo
logicly sim list
logicly sim follow <sim-id>
```

## What to know

The target must be an emulator, the harness must declare at least one model, and scripting must be ready. A [system of controllers](Files-and-configuration#a-system-of-controllers) binds each controller as `--target <controller>=<target>`; see [Run a system interactively](Plant-models#run-a-system-interactively). A simulation allows operator tag writes but excludes test runs and other simulations on that controller.

Ctrl+C stops a simulation started by `sim` and exits `0`. Ctrl+C in `sim follow` stops following without stopping the simulation. A viewer-started simulation continues after its page closes. Stop it from the target's simulation panel.

Completed reports survive daemon restarts. Logs are bounded and report omitted frames. A simulation has no test verdict and does not automatically restore tags. See [Plant models](Plant-models).

## sim

```text
logicly sim [OPTIONS]
logicly sim <COMMAND>
```

### Commands

| Name     | Description                                                                                  |
| -------- | -------------------------------------------------------------------------------------------- |
| `list`   | The workspace's sims: each one playing, and the last to end on each target with how it ended |
| `follow` | Follow a sim another client started, printing its lines as logicly sim does, until it ends   |

### Options

| Name                             | Description                                                                                                                                                                                              |
| -------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `--target <[CONTROLLER=]TARGET>` | Which registered target (default: the one registered); for a system, each controller's as &lt;controller&gt;=&lt;target&gt; (default: the target of the controller's own name)                           |
| `--plant`                        | Say each frame a model's line publishes, as the Plant view would draw it: one line per frame given, at most one per model per tick, then one of the tags the tick carries for its lamps, pairs and wires |

## sim list

```text
logicly sim list [OPTIONS]
```

The workspace's sims: each one playing, and the last to end on each target with how it ended

## sim follow

```text
logicly sim follow [OPTIONS] <ID>
```

Follow a sim another client started, printing its lines as logicly sim does, until it ends

### Arguments

| Name   | Description                        |
| ------ | ---------------------------------- |
| `<ID>` | The sim's id, as sim list names it |

### Options

| Name      | Description                                                                                                                                                                                              |
| --------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `--plant` | Say each frame a model's line publishes, as the Plant view would draw it: one line per frame given, at most one per model per tick, then one of the tags the tick carries for its lamps, pairs and wires |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
