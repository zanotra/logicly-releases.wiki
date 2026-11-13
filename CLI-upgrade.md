# upgrade

Install a verified release, or update the desktop app.

## Example

```sh
logicly upgrade
logicly upgrade --version 0.8.1
logicly upgrade --desktop --install
```

## What to know

Active holds, arms, engine operations, unfinished jobs or scripting preparation block an upgrade. Finish that work first.

`--desktop` alone downloads and verifies the desktop app. `--install` installs it: on macOS and Windows it replaces the installed app, and on Linux apt-get installs the package once you authenticate. Without `--desktop`, an upgrade replaces a CLI and engine installed alone. An upgrade restarts a daemon it stopped.

Scripting, where it is set up, is prepared for the new release. If that preparation fails, the new binaries remain installed and the report gives recovery commands. `--kit` supplies an offline scripting kit, not a CLI archive.

On a Windows computer with the `LogiclyEngineAgent` service, an upgrade of the CLI installed alone updates the engine agent too; the desktop app's update leaves the service as it is, to take its daemon's release from **Update to** in that daemon's **Settings > Engines**. Run it in an elevated terminal. A running service is stopped first, which ends any engine operation the daemon has routed through it: at a terminal you are asked, a script passes `--yes`, and without either the upgrade refuses. After the CLI is replaced, the new release reinstalls the service over its existing settings and starts it again if it was running, waiting up to 90 seconds for the engine to report itself connected. If the engine does not connect, or a step fails after the stop, the previous engine is started again and the report gives the command to retry. `--json` reports this as `agent`, with `upgraded`, `started` and `error`.

This command acts on the local installation and refuses a `LOGICLY_DAEMON` that names a daemon. An empty or blank `LOGICLY_DAEMON` counts as unset, as it does for every command. See [Install and update](Install-and-update).

## upgrade

```text
logicly upgrade [OPTIONS]
```

### Options

| Name                  | Description                                                                                                                                                          |
| --------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `--version <VERSION>` | A release to install, including a pre-release; otherwise the latest stable release                                                                                   |
| `--kit <FILE>`        | The offline scripting kit to use when scripting is set up and needs preparing again                                                                                  |
| `--desktop`           | Download and verify the matching desktop app instead of replacing a CLI installed alone                                                                              |
| `--install`           | Install the verified desktop app, and start the daemon again once the installation ends                                                                              |
| `--yes`               | Stop this Windows box's engine agent service without asking: it is upgraded with the CLI, and stopping it ends any engine operation the daemon has routed through it |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
