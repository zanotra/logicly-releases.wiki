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

This command acts on the local installation and refuses `LOGICLY_DAEMON`. See [Install and update](Install-and-update).

## upgrade

```text
logicly upgrade [OPTIONS]
```

### Options

| Name                  | Description                                                                                                    |
| --------------------- | -------------------------------------------------------------------------------------------------------------- |
| `--version <VERSION>` | A release to install, including a pre-release; otherwise the latest stable release                             |
| `--kit <FILE>`        | The offline Python kit to use when an existing managed set needs preparation                                   |
| `--desktop`           | Stage the matching desktop installer instead of replacing a standalone CLI installation                        |
| `--launch-installer`  | Install the staged desktop release through the platform, and start the daemon again once the installation ends |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
