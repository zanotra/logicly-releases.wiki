# restart

Stop the daemon and start it again on its release, with the options it was started with.

## Example

```sh
logicly restart
logicly restart --json
```

## What to know

Active holds, arms, engine operations, unfinished jobs or scripting preparation block a restart, as they block an upgrade. Finish that work first.

The daemon starts again on the same address, with the same `--host`, `--port` and `--require-auth`, its workspaces and its token. Open viewers reconnect.

Only a daemon started in the background by `logicly start` can restart this way. One run in the foreground (a terminal, systemd or launchd) is restarted where it runs, and the desktop app restarts its own daemon with itself: choose **Help > Restart** in the app. A daemon of another release is refused: use that release's `logicly`, or `logicly upgrade`.

With no daemon running, `restart` fails and says so; `logicly start` starts one.

In the viewer, **Help > Restart** asks the daemon to restart itself and reloads the tab once it is back.

## restart

```text
logicly restart [OPTIONS]
```

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
