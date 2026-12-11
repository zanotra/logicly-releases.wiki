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

`add` prints a one-time token and a ready-to-use install command. Save that command privately. Removing the agent revokes its access.

Run `add`, `list`, `remove` and `upgrade` beside the running daemon, or with `LOGICLY_DAEMON` naming it.

`list` says where each agent stands. An agent on another release than the daemon is routed nothing, and `list` says which side is older and the one command that brings them level:

- An agent newer than the daemon: upgrade the daemon to the agent's release, on the daemon's machine, with `logicly upgrade --version <release>`.
- An agent older than the daemon that can take an upgrade from it: `logicly agent upgrade <name>`.
- An agent from before the daemon could upgrade agents: on its box, `logicly upgrade --version <the daemon's release>`, then `logicly agent install`.

An Echo controller a connected agent holds back after a restart is listed under it as `<controller> held back: <reason>`, and in `--json` as `echoHeld`, each with `controller`, `reason` and `stuck`. See [Echo controllers](Echo-controllers#after-the-echo-engine-restarts).

`status` and a command routed to that agent say the same. While an agent upgrades, `list` shows how far it has got, and a failed upgrade is shown with why until the agent is back on the daemon's release. A failed upgrade is no longer shown once the agent connects on the release it was for, however that release got there. `--json` gives each agent's `upgradable`, `upgradeBlocked` (what keeps it from taking an upgrade now, `null` where nothing does: `notConnected`, or the `work` it has in hand), `upgrade` (the last one the daemon offered it, with its `stage`, `bytes`, `total` and `error`), and for an agent on another release `skew` (`newer`, `older`, or `other` where the releases do not compare) and `level` (what brings them level).

Each piece of `work` has a `kind`, its `workspace` and `since`:

| `kind`      | What it is                                                 | Also carries                                                |
| ----------- | ---------------------------------------------------------- | ----------------------------------------------------------- |
| `hold`      | Everything one run, session or command holds on the engine | `by` (`run`, `session` or `command`), `holder`, `targets`   |
| `arm`       | An armed target                                            | `target`                                                    |
| `operation` | A Studio job                                               | `noun` (such as `verification`), `project` where it has one |

`upgrade` has the daemon offer the agent its own release, and follows the upgrade on stderr until the agent is back on that release, printing `upgraded <name> to Logicly <release>`, or fails saying why. The box fetches the release from the daemon, installs it and restarts its service or task. It is refused while the agent holds a target, is armed or runs a Studio job, naming that work, and for an agent that is not connected. An agent newer than the daemon is taken back to the daemon's release; to keep its release, upgrade the daemon instead. `--json` prints the agent as `list` gives it, once the upgrade is done.

Run `install`, `status` and `uninstall` on Windows. Install and uninstall require an elevated terminal.

`install` and `uninstall` ask the running engine first what its daemon has in hand through it, and
are refused while it has a hold, an arm or a Studio operation there, or does not answer. See
[Work the daemon has through the engine](Windows-engine#work-the-daemon-has-through-the-engine).

`install` runs the engine as the `LogiclyEngineAgent` service by default. The service uses LocalSystem unless `--account` selects an account. Its password is requested interactively.

With `--session`, `install` runs the engine as the `LogiclyEngineAgent` scheduled task instead, in your session or, with `--account`, another user's. The task starts the engine when that user signs in, and again within 5 minutes if it stops; the engine runs only while that user is signed in. No password is asked for. An installed service is kept, set to start only on demand, and `--service` moves the engine back to it and removes the task. `status` shows the task, its user and the service beside it.

Running install again updates what runs the engine, the service or the task, whichever is installed. Omitted daemon, token and CA values are retained on reinstall; a first install needs `--daemon` and `--token`. The engine is started again only if it was running, if `--start` is given, or if `--session` or `--service` moves it. When it is started, the new engine has 90 seconds to report itself connected on the new release; otherwise the previous engine and settings are put back and started, and install fails saying why. The service directory keeps a copy of `logicly.exe` beside the engine. `install` run from that copy, which is the `logicly` a terminal finds where the service directory is on `PATH`, leaves the engine and the copy as they are and changes only the settings; `uninstall` run from that copy moves it beside the service directory first, where Windows deletes it at the next restart, and `--json` names where in `moved`. The daemon and engine must use matching releases. See [Connect a Windows engine](Windows-engine).

The agent is `connecting`, `connected`, `disconnected` or `held`. `held` means the socket is open
but the daemon is another release, so it routes nothing to this box; `logicly status` on the
daemon's machine says which side is older and what brings them level.

## agent

```text
logicly agent [OPTIONS] <COMMAND>
```

### Commands

| Name        | Description                                                                                                                   |
| ----------- | ----------------------------------------------------------------------------------------------------------------------------- |
| `add`       | Enrol an engine agent with the daemon and print its token, once                                                               |
| `remove`    | Revoke an engine agent: its socket is cut and its token stops working                                                         |
| `list`      | The enrolled engine agents and where each one stands                                                                          |
| `upgrade`   | Upgrade an engine agent to the daemon's release, and follow it until it is back on that release or its upgrade fails          |
| `install`   | Put the engine agent on this Windows box, as the service or a task in a user's session, and start it, or upgrade the one here |
| `uninstall` | Stop and remove this box's engine agent service and task, and the files nothing else on it uses                               |
| `status`    | What the SCM and Task Scheduler say about this box's engine agent, and what it last wrote                                     |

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
