# download

Load the workspace project onto a target through Studio.

## Example

```sh
logicly target mode --target echo --set program
logicly download --project ConveyorSim --target echo
logicly target mode --target echo --set run
```

## What to know

Progress goes to stderr: where the job waits its turn and each stage Studio reaches. See [When Studio is busy](Studio-operations#when-studio-is-busy).

Use a matching [simulation project](Simulation-projects) for the example above. Download requires a target in Program mode and a target engine with Studio download support. Hardware also requires a human arm.

`--agent` loads through another enrolled engine agent than the target's own: an Echo target served by the Echo box's agent loads through the Studio box's agent without being registered again. An arm lives on the engine it was made through, the target's own, so `--agent` naming another engine refuses a hardware target.

Validation runs first. A successful download is recorded and leaves the controller in Program mode. Starting it is a separate command. `--last` reads the latest load record instead.

Exit codes: `0` loaded, `1` project findings, `2` refused or unavailable, `130` cancelled. A failed or cancelled download records no successful load. See [Studio operations](Studio-operations).

## download

```text
logicly download [OPTIONS]
```

### Options

| Name                  | Description                                                                      |
| --------------------- | -------------------------------------------------------------------------------- |
| `--target <TARGET>`   | Which registered target to load onto                                             |
| `--project <PROJECT>` | Which registered project to load (default: the one implied)                      |
| `--last`              | Print the last recorded load instead of loading (with --target, for that target) |
| `--agent <AGENT>`     | Which enrolled engine agent to load through (default: the target's own)          |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
