# upgrade

Install a verified release, or update the desktop app.

## Example

```sh
logicly upgrade
logicly upgrade --version 0.8.1
logicly upgrade --carry studio
logicly upgrade --desktop --install
```

## What to know

Active holds, arms, engine operations, unfinished jobs or scripting preparation block an upgrade. Finish that work first.

`--desktop` alone downloads and verifies the desktop app. `--install` installs it: on macOS and Windows it replaces the installed app, and on Linux apt-get installs the package once you authenticate. Without `--desktop`, an upgrade replaces a CLI and engine installed alone. An upgrade restarts a daemon it stopped.

The daemon of the new release prepares scripting for it by itself as it starts, from the kit the release carries. `logicly scripting status` says how that went.

`--carry <AGENT>` carries an engine agent of this daemon with the upgrade: once the new release is up, it offers the agent its release, as **Update to** in the viewer does. Repeat it for each agent. Each must be connected and carry no hold, arm or Studio operation, or the upgrade is refused before anything is installed, naming it. `logicly agent list` follows each agent's upgrade. `--json` lists them as `carried`.

On Windows, `logicly upgrade` updates a separate CLI installation and leaves the `LogiclyEngineAgent` service or task on its own release. The CLI in the agent's directory (usually `C:\Program Files\logicly`) refuses this command because replacing its files would replace the agent too. Run `logicly agent upgrade <name>` on the daemon computer to bring the agent to the daemon's release. For a stopped agent, run `logicly agent install` from a separate copy of that release in an elevated Windows terminal.

After a separate CLI upgrade, `--json` reports the agent as `agent`, with `runner` (`service` or `session`), and `version`, `state` and `lastError` from what the engine last wrote.

This command acts on the local installation and refuses a `LOGICLY_DAEMON` that names a daemon. An empty or blank `LOGICLY_DAEMON` counts as unset, as it does for every command. See [Install and update](Install-and-update).

## upgrade

```text
logicly upgrade [OPTIONS]
```

### Options

| Name                  | Description                                                                                                                                                           |
| --------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `--version <VERSION>` | A release to install, including a pre-release; otherwise the latest stable release                                                                                    |
| `--desktop`           | Download and verify the matching desktop app instead of replacing a CLI installed alone                                                                               |
| `--install`           | Install the verified desktop app, and start the daemon again once the installation ends                                                                               |
| `--carry <AGENT>`     | An engine agent of this daemon to carry to the new release: once it is up, it offers the agent its release. Repeat it for each agent; each must be connected and idle |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
