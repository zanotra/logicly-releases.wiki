# start

Start the background service and print the viewer URL.

## Example

```sh
logicly start
logicly start --host 127.0.0.1
```

## What to know

An explicit `logicly start` defaults to `0.0.0.0`. Remote access uses HTTPS and a token. Use `127.0.0.1` for local-only access.

When a CLI command or the Python SDK starts a daemon automatically, it listens only on `127.0.0.1` and requires a token. Commands that start together share one daemon. If a previous daemon is still stopping, retry the command after it exits.

If a daemon already runs, `start` reuses it. Stop it before changing its host or port. `--foreground` keeps it attached to the terminal. Its output omits the token.
After a crash, start normally: `start` replaces the crashed daemon's record, never a running daemon's.

On macOS, a daemon `start` detaches also gets your login shell's PATH, so the tools Git runs, such as Git LFS, are found when the desktop app starts it. A `--foreground` daemon keeps the PATH it was started with.

See [Network access](Network-access) and [Desktop app](Desktop-app).

## start

```text
logicly start [OPTIONS] [DIRS]...
```

### Arguments

| Name        | Description                                  |
| ----------- | -------------------------------------------- |
| `[DIRS]...` | Workspaces to hold, beside those held before |

### Options

| Name             | Description                                                                                                                                                                                           |
| ---------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `--foreground`   | Run in this terminal rather than detaching                                                                                                                                                            |
| `--host <HOST>`  | What to bind: every interface by default, serving HTTPS to other machines and plain HTTP on loopback, the token demanded on both. 127.0.0.1 keeps the daemon to this machine, open [default: 0.0.0.0] |
| `--port <PORT>`  | [default: 4680]                                                                                                                                                                                       |
| `--require-auth` | Demand the token on loopback too                                                                                                                                                                      |
| `--new-token`    | Mint a new token, invalidating the old one                                                                                                                                                            |

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
