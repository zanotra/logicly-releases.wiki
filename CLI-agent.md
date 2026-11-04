# agent

Connect a Windows engine to the daemon, or manage its Windows service.

## Example

```sh
logicly agent add studio
logicly agent list
logicly agent status
```

## What to know

Run `add`, `list` and `remove` beside the running daemon. `add` prints a one-time token and a ready-to-use install command. Save that command privately. Removing the agent revokes its access.

`list` says where each agent stands. An agent on another release that can take an upgrade from the daemon is held to be upgraded to the daemon's release; while it upgrades, `list` shows how far it has got, and a failed upgrade is shown with why until the agent is back on the daemon's release. `--json` gives each agent's `upgradable`, `upgradeBlocked` (what keeps it from taking an upgrade now: work in hand, or `not connected`) and `upgrade` (the last one the daemon offered it, with its `stage`, `bytes`, `total` and `error`).

Run `install`, `status` and `uninstall` on Windows. Install and uninstall require an elevated terminal. The service uses LocalSystem unless `--account` selects an account. Its password is requested interactively.

Running install again updates the service. Omitted daemon, token and CA values are retained on reinstall; a first install needs `--daemon` and `--token`. The service is started again only if it was running, or if `--start` is given. When it is started, the new engine has 90 seconds to report itself connected on the new release; otherwise the previous engine and settings are put back and started, and install fails saying why. The service directory keeps a copy of `logicly.exe` beside the engine; `uninstall` run from that copy moves it beside the service directory first, where Windows deletes it at the next restart, and `--json` names where in `moved`. The daemon and engine must use matching releases. See [Connect a Windows engine](Windows-engine).

## agent

```text
logicly agent [OPTIONS] <COMMAND>
```

### Commands

| Name        | Description                                                                            |
| ----------- | -------------------------------------------------------------------------------------- |
| `add`       | Enrol an engine agent with the daemon and print its token, once                        |
| `remove`    | Revoke an engine agent: its socket is cut and its token stops working                  |
| `list`      | The enrolled engine agents and where each one stands                                   |
| `install`   | Put the engine agent service on this Windows box and start it, or upgrade the one here |
| `uninstall` | Stop and remove this box's engine agent service, and the files nothing else on it uses |
| `status`    | What the SCM says about this box's engine agent service, and what the agent last wrote |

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
but the daemon is another release, so it routes nothing to this box; update the engine from its
target in the viewer, or run `logicly upgrade --version <the daemon's release>` here.

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
