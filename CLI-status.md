# status

Show the daemon, workspaces, engines, active work and hardware arms.

## Example

```sh
logicly status
logicly status --json
```

## What to know

This does not start a daemon. No running daemon is a successful answer. Scripts should read the JSON `running` field.

A held workspace whose `.logicly/targets.json` will not read is still reported. Its targets are left out rather than listed as none: the JSON has `targetsUnread` with the file's error in place of `targets`, and a warning goes to stderr. Fix the file. If it names models, run `logicly harness init`.

A registered project whose tree will not load is listed under the workspace's `loadFailures`, with the error and when it happened. One marked `"unwatched": true` has a tree the daemon could not watch yet: the error names the path and the OS error, and the daemon tries again every few seconds. See [Troubleshooting](Troubleshooting).

Under each engine, `busy:` lines name what it is working on and `queued:` lines the Studio jobs waiting their turn behind it, in the order they will run. The JSON lists those as `busy` and `queued`, each `queued` entry with its job `id` and `askedAt`. See [Studio operations](Studio-operations#when-studio-is-busy).

An engine can support tag access while Studio or Echo operations are unavailable. Read the reason beside each capability. See [Troubleshooting](Troubleshooting).

An Echo controller the engine holds back after a restart is a `<controller> held back: <reason>` line under its Echo SDK. The JSON lists it in the capability's `held`, there only while one is held, with `controller`, `reason` and `stuck` (Echo cannot start it, so a person must act). See [Echo controllers](Echo-controllers#after-the-echo-engine-restarts).

## status

```text
logicly status [OPTIONS]
```

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
