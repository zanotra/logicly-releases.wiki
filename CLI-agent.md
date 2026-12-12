# agent

Connect a Windows engine to the daemon, or manage what runs it on Windows: the service, or a task in a user's session.

## Example

```sh
logicly agent add studio
logicly agent list
logicly agent upgrade studio
logicly agent status
```

## What to know

### Daemon-side commands (`add`, `list`, `remove`, `upgrade`)

Run beside the daemon (or with `LOGICLY_DAEMON` set). See [Windows engine](Windows-engine) for full setup and upgrade workflows.

- **`add` / `remove`:** `add` prints a one-time token and ready-to-run install command; save it privately. `remove` revokes the token and closes the socket.
- **Version skew (`list` / `upgrade`):** An engine on a different release than the daemon reports `state: "mismatch"` (`held` in local `agent status` on Windows) and receives no work. `list` reports `skew` and the command to align them: upgrade the daemon (`logicly upgrade --version <release>`) if the engine is newer, or run `logicly agent upgrade <name>` if the engine is older (legacy agents that cannot self-upgrade need `logicly upgrade --version <daemon-release>` then `logicly agent install` on the Windows host).
- **`upgrade`:** Offers the daemon's release to the agent and follows progress on stderr until it reconnects (printing `upgraded <name> to Logicly <release>`). Refused if disconnected or busy with active work. Downgrades a newer agent to the daemon's release if invoked directly.

`list --json` and `upgrade --json` expose these fields per agent:

| Field            | Meaning                                                                                                   |
| ---------------- | --------------------------------------------------------------------------------------------------------- |
| `state`          | `connecting`, `connected`, `disconnected`, or `mismatch` (connected on a different release)               |
| `upgradable`     | Whether the daemon can push an upgrade to this agent                                                      |
| `upgradeBlocked` | `null`, or `{ "notConnected": bool, "work": [...] }` listing blocking work (`kind`, `workspace`, `since`) |
| `upgrade`        | Last offered upgrade (`stage`, `bytes`, `total`, `error`); clears once the agent matches                  |
| `skew`, `level`  | Present on version mismatch: `newer`, `older`, or `other`, plus the command to align them                 |
| `echoHeld`       | Echo controllers held back after restart (`controller`, `reason`, `stuck`)                                |

Each `work` entry in `upgradeBlocked` has `kind`: `hold` (`by`: `run` | `session` | `command`, `holder`, `targets`), `arm` (`target`), or `operation` (`noun`, optional `project`).

### Windows host commands (`install`, `status`, `uninstall`)

Run on Windows; `install` and `uninstall` require an elevated terminal.

- **Active-work guard:** `install` and `uninstall` query the running engine first and refuse if the daemon has active holds, arms, or Studio jobs (or if an older engine cannot answer; see [Work the daemon has through the engine](Windows-engine#work-the-daemon-has-through-the-engine)).
- **Service vs. `--session` task:** By default `install` runs the `LogiclyEngineAgent` Windows service (LocalSystem unless `--account` is given, prompting for its password). `--session` runs a scheduled task in the user's signed-in session instead (auto-restarts within 5 min; no password prompt; disables service auto-start). `--service` switches back and removes the task.
- **Reinstall & rollback:** Re-running `install` updates whichever mode is installed and preserves omitted `--daemon`, `--token`, and CA settings. When restarted, the new engine must connect within 90 s or the previous binary and settings are restored automatically.
- **Running from the service directory:** Running `install` from the service folder's own `logicly.exe` updates settings in place; `uninstall` stages the executable beside the directory for deletion on next reboot (`moved` in `--json`).

## agent

```text
logicly agent [OPTIONS] <COMMAND>
```

### Commands

| Name                            | Description                                                                                                                   |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| [`add`](#agent-add)             | Enrol an engine agent with the daemon and print its token, once                                                               |
| [`remove`](#agent-remove)       | Revoke an engine agent: its socket is cut and its token stops working                                                         |
| [`list`](#agent-list)           | The enrolled engine agents and where each one stands                                                                          |
| [`upgrade`](#agent-upgrade)     | Upgrade an engine agent to the daemon's release, and follow it until it is back on that release or its upgrade fails          |
| [`install`](#agent-install)     | Put the engine agent on this Windows box, as the service or a task in a user's session, and start it, or upgrade the one here |
| [`uninstall`](#agent-uninstall) | Stop and remove this box's engine agent service and task, and the files nothing else on it uses                               |
| [`status`](#agent-status)       | What the SCM and Task Scheduler say about this box's engine agent, and what it last wrote                                     |

## agent add

```text
logicly agent add [OPTIONS] <NAME>
```

Enrol an engine agent with the daemon and print its token, once

### Arguments

| Name     | Description                                         |
| -------- | --------------------------------------------------- |
| `<NAME>` | What to call it, and what a target names in its via |

## agent remove

```text
logicly agent remove [OPTIONS] <NAME>
```

Revoke an engine agent: its socket is cut and its token stops working

### Arguments

| Name     | Description                                          |
| -------- | ---------------------------------------------------- |
| `<NAME>` | The engine agent to revoke, as `agent list` names it |

## agent list

```text
logicly agent list [OPTIONS]
```

The enrolled engine agents and where each one stands

## agent upgrade

```text
logicly agent upgrade [OPTIONS] <NAME>
```

Upgrade an engine agent to the daemon's release, and follow it until it is back on that release or its upgrade fails

### Arguments

| Name     | Description                                |
| -------- | ------------------------------------------ |
| `<NAME>` | The engine agent, as `agent list` names it |

## agent install

```text
logicly agent install [OPTIONS]
```

Put the engine agent on this Windows box, as the service or a task in a user's session, and start it, or upgrade the one here

### Options

| Name                      | Description                                                                                                                                                            |
| ------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `--daemon <url>`          | The daemon base URL to dial, as LOGICLY_DAEMON spells it (default: the installed agent's)                                                                              |
| `--token <token>`         | The agent token the daemon minted for this box (default: the installed agent's)                                                                                        |
| `--ca <sha256>`           | The SHA-256 of the daemon's CA, which the agent trusts the daemon's own certificate by (default: the installed agent's)                                                |
| `--account <DOMAIN\user>` | Run the service as this account rather than LocalSystem, its password asked for at the terminal; with --session, the user whose session runs the engine (default: you) |
| `--start`                 | Start the engine once installed, even where it was stopped when the install began                                                                                      |
| `--session`               | Run the engine as a scheduled task in a signed-in user's session, for Studio work that needs that user's session, rather than as the service                           |
| `--service`               | Run the engine as the service, moving it from the task that runs it in a user's session                                                                                |
| `--interrupt`             | Stop the engine even while its daemon has work in hand through it, or when it does not say, ending that work                                                           |

## agent uninstall

```text
logicly agent uninstall [OPTIONS]
```

Stop and remove this box's engine agent service and task, and the files nothing else on it uses

### Options

| Name          | Description                                                                                                  |
| ------------- | ------------------------------------------------------------------------------------------------------------ |
| `--interrupt` | Stop the engine even while its daemon has work in hand through it, or when it does not say, ending that work |

## agent status

```text
logicly agent status [OPTIONS]
```

What the SCM and Task Scheduler say about this box's engine agent, and what it last wrote

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
