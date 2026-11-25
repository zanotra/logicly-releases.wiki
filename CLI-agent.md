# agent

Connect a Windows engine to the daemon, or manage its Windows service.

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

`status` and a command routed to that agent say the same. While an agent upgrades, `list` shows how far it has got, and a failed upgrade is shown with why until the agent is back on the daemon's release. `--json` gives each agent's `upgradable`, `upgradeBlocked` (what keeps it from taking an upgrade now: work in hand, or `not connected`), `upgrade` (the last one the daemon offered it, with its `stage`, `bytes`, `total` and `error`), and for an agent on another release `skew` (`newer`, `older`, or `other` where the releases do not compare) and `level` (what brings them level).

`upgrade` has the daemon offer the agent its own release, and follows the upgrade on stderr until the agent is back on that release, printing `upgraded <name> to Logicly <release>`, or fails saying why. The box fetches the release from the daemon, installs it and restarts its service. It is refused while the agent holds a target, is armed or runs a Studio job, naming that work, and for an agent that is not connected. An agent newer than the daemon is taken back to the daemon's release; to keep its release, upgrade the daemon instead. `--json` prints the agent as `list` gives it, once the upgrade is done.

Run `install`, `status` and `uninstall` on Windows. Install and uninstall require an elevated terminal. The service uses LocalSystem unless `--account` selects an account. Its password is requested interactively.

Running install again updates the service. Omitted daemon, token and CA values are retained on reinstall; a first install needs `--daemon` and `--token`. The service is started again only if it was running, or if `--start` is given. When it is started, the new engine has 90 seconds to report itself connected on the new release; otherwise the previous engine and settings are put back and started, and install fails saying why. The service directory keeps a copy of `logicly.exe` beside the engine; `uninstall` run from that copy moves it beside the service directory first, where Windows deletes it at the next restart, and `--json` names where in `moved`. The daemon and engine must use matching releases. See [Connect a Windows engine](Windows-engine).

## agent

```text
logicly agent [OPTIONS] <COMMAND>
```

### Commands

| Name        | Description                                                                                                          |
| ----------- | -------------------------------------------------------------------------------------------------------------------- |
| `add`       | Enrol an engine agent with the daemon and print its token, once                                                      |
| `remove`    | Revoke an engine agent: its socket is cut and its token stops working                                                |
| `list`      | The enrolled engine agents and where each one stands                                                                 |
| `upgrade`   | Upgrade an engine agent to the daemon's release, and follow it until it is back on that release or its upgrade fails |
| `install`   | Put the engine agent service on this Windows box and start it, or upgrade the one here                               |
| `uninstall` | Stop and remove this box's engine agent service, and the files nothing else on it uses                               |
| `status`    | What the SCM says about this box's engine agent service, and what the agent last wrote                               |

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

| Name     | Description                          |
| -------- | ------------------------------------ |
| `<NAME>` | Enrolled engine agent name to revoke |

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

Put the engine agent service on this Windows box and start it, or upgrade the one here

### Options

| Name                      | Description                                                                                                             |
| ------------------------- | ----------------------------------------------------------------------------------------------------------------------- |
| `--daemon <url>`          | The daemon base URL to dial, as LOGICLY_DAEMON spells it (default: the installed agent's)                               |
| `--token <token>`         | The agent token the daemon minted for this box (default: the installed agent's)                                         |
| `--ca <sha256>`           | The SHA-256 of the daemon's CA, which the agent trusts the daemon's own certificate by (default: the installed agent's) |
| `--account <DOMAIN\user>` | Run the service as this account rather than LocalSystem; its password is asked for at the terminal                      |
| `--start`                 | Start the service once installed, even where it was stopped when the install began                                      |

## agent uninstall

```text
logicly agent uninstall [OPTIONS]
```

Stop and remove this box's engine agent service, and the files nothing else on it uses

## agent status

```text
logicly agent status [OPTIONS]
```

What the SCM says about this box's engine agent service, and what the agent last wrote

The agent is `connecting`, `connected`, `disconnected` or `held`. `held` means the socket is open
but the daemon is another release, so it routes nothing to this box; `logicly status` on the
daemon's machine says which side is older and what brings them level.

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
