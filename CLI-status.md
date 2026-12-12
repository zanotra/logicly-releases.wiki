# status

Show the daemon, workspaces, engines, active work and hardware arms.

## Example

```sh
logicly status
logicly status --json
```

## What to know

`status` never starts a daemon; a stopped daemon still exits `0` (scripts should inspect `running` in `--json`). Checkouts of a workspace's Git worktrees appear as `<workspace>@<checkout>` with `"checkoutOf"` set.

Key `--json` fields for degraded or active states:

| Field            | Scope           | Meaning                                                                                                                       |
| ---------------- | --------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| `running`        | Top-level       | Whether the daemon is running                                                                                                 |
| `targetsUnread`  | Workspace       | Present in place of `targets` when `.logicly/targets.json` failed to read (warning also printed to stderr)                    |
| `gitUnread`      | Workspace       | Present beside `git: null` when Git failed to read a repository (absent when there is no repo)                                |
| `projects`       | Workspace       | Source projects, their derived copies (`derived`, `parent`), and generated groups (`group`)                                   |
| `registerErrors` | Workspace       | Derived projects mistakenly listed in committed `.logicly/projects.json` (warning also printed to stderr)                     |
| `loadFailures`   | Workspace       | Projects whose trees failed to load (`unwatched: true` means watcher setup failed, e.g. inotify limit; retried automatically) |
| `holds`          | Top-level       | Active holds (`kind`: `run`/`session`/`command`, `target`, `holder`, `cases`, `stepsClock`)                                   |
| `busy`, `queued` | Engine          | Active work and queued Studio jobs (`id`, `askedAt`) in execution order                                                       |
| `held`           | Engine Echo SDK | Echo controllers held back after a restart (`controller`, `reason`, `stuck`)                                                  |

See [Workspaces and projects](Workspaces-and-projects), [Studio operations](Studio-operations#when-studio-is-busy), [Echo controllers](Echo-controllers#after-the-echo-engine-restarts), and [Troubleshooting](Troubleshooting).

## status

```text
logicly status [OPTIONS]
```

[All commands and common options](Command-reference) · [Troubleshooting](Troubleshooting)
