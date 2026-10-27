# upgrade

Install a verified release or prepare a desktop installer.

## Example

```sh
logicly upgrade
logicly upgrade --version 0.8.1
logicly upgrade --desktop --launch-installer
```

## What to know

Active holds, arms, engine operations, unfinished jobs or Python preparation block an upgrade. Finish that work first.

`--desktop` alone stages the installer. `--launch-installer` starts it. Standalone upgrades replace the local CLI and engine. An upgrade restarts a daemon it stopped.

An existing managed Python installation is prepared for the new release. If that preparation fails, the new binaries remain installed and the report gives recovery commands. `--kit` supplies an offline Python kit, not a CLI archive.

On a Windows computer with the `LogiclyEngineAgent` service, the upgrade updates the engine agent too. Run it in an elevated terminal. A running service is stopped first, which ends any engine operation the daemon has routed through it: at a terminal you are asked, a script passes `--yes`, and without either the upgrade refuses. After the CLI is replaced, the new release reinstalls the service over its existing settings and starts it again if it was running, waiting up to 90 seconds for the engine to report itself connected. If the engine does not connect, or a step fails after the stop, the previous engine is started again and the report gives the command to retry. `--json` reports this as `agent`, with `upgraded`, `started` and `error`.

This command acts on the local installation and refuses `LOGICLY_DAEMON`. See [Install and update](Install-and-update).

## upgrade

```text
logicly upgrade [OPTIONS]
```

### Options

| Name                  | Description                                                                                                                                                          |
| --------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `--version <VERSION>` | A release to install, including a pre-release; otherwise the latest stable release                                                                                   |
| `--kit <FILE>`        | The offline Python kit to use when an existing managed set needs preparation                                                                                         |
| `--desktop`           | Stage the matching desktop installer instead of replacing a standalone CLI installation                                                                              |
| `--launch-installer`  | Install the staged desktop release through the platform, and start the daemon again once the installation ends                                                       |
| `--yes`               | Stop this Windows box's engine agent service without asking: it is upgraded with the CLI, and stopping it ends any engine operation the daemon has routed through it |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
