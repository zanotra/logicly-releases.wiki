# status

Show the daemon, workspaces, engines, active work and hardware arms.

## Example

```sh
logicly status
logicly status --json
```

## What to know

This does not start a daemon. No running daemon is a successful answer. Scripts should read the JSON `running` field.

A checkout the daemon has loaded is reported as a workspace of its own, named `<workspace>@<checkout>`, with `"checkoutOf"` naming its workspace in the JSON. See [Work in a git worktree](Workspaces-and-projects#work-in-a-git-worktree).

A held workspace whose `.logicly/targets.json` will not read is still reported. Its targets are left out rather than listed as none: the JSON has `targetsUnread` with the file's error in place of `targets`, and a warning goes to stderr. Fix the file. If it names models, run `logicly harness init`.

A held workspace whose git repository will not read is reported with git's reason: a `git cannot read its repository: <reason>` line under the workspace, and `gitUnread` beside a null `git` in the JSON. Nothing goes to stderr. A workspace no repository holds has a null `git` and no `gitUnread`. Run `git status` in the workspace's folder to see what git refuses.

Each workspace's `projects` lists the source projects first, each followed by the projects derived from it, then each script's generated projects; each has `derived`, a derived one `parent` where it is known, and a generated one, with what was made from it, `group`, the label it is listed under. A derived project registered in `.logicly/projects.json` is a register error, naming the command that registers it in `.logicly/derived/projects.json`: a `logicly: warning: <workspace>: ...` line on stderr, and an entry of the workspace's `registerErrors` in the JSON. See [A derived project in projects.json](Workspaces-and-projects#a-derived-project-in-projectsjson).

A registered project whose tree will not load is listed under the workspace's `loadFailures`, with the error and when it happened. One marked `"unwatched": true` has a tree the daemon could not watch yet: the error names the path and the OS error, and the daemon tries again every few seconds. See [Troubleshooting](Troubleshooting).

Each of `holds` names its `kind` (`run`, `session` or `command`), the `target`, the `holder` and its `cases`, and `stepsClock`: true for a session in lockstep, which refuses a person's change to the controller's clock, power, key, mode and Echo snapshots. See [Holds](Python-target-reference#holds).

Under each engine, `busy:` lines name what it is working on and `queued:` lines the Studio jobs waiting their turn behind it, in the order they will run. The JSON lists those as `busy` and `queued`, each `queued` entry with its job `id` and `askedAt`. See [Studio operations](Studio-operations#when-studio-is-busy).

An engine can support tag access while Studio or Echo operations are unavailable. Read the reason beside each capability. See [Troubleshooting](Troubleshooting).

An Echo controller the engine holds back after a restart is a `<controller> held back: <reason>` line under its Echo SDK. The JSON lists it in the capability's `held`, there only while one is held, with `controller`, `reason` and `stuck` (Echo cannot start it, so a person must act). See [Echo controllers](Echo-controllers#after-the-echo-engine-restarts).

## status

```text
logicly status [OPTIONS]
```

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
