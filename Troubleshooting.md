# Troubleshooting

Start with the command's exact error and the named target, file, or engine. Run these commands to isolate install, daemon, engine, and controller issues:

```sh
logicly --version
logicly status
logicly engine
logicly agent list
logicly target probe <target>
```

Run `target probe` inside the intended workspace. `engine` checks the local engine; `status` and `agent list` show remote engines.

## Installation and connection

| Symptom                              | Check or action                                                                                                                                                                                                                      |
| ------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `logicly` is not found               | Open a new terminal and verify PATH setup in [Install and update](Install-and-update)                                                                                                                                                |
| CLI and daemon versions differ       | Let active work finish, run `logicly stop` (works across versions), upgrade both, and restart                                                                                                                                        |
| Engine missing                       | Keep `Logicly.Engine` beside the CLI, or fix `LOGICLY_ENGINE`                                                                                                                                                                        |
| Tag read refused naming `libplctag`  | Reinstall Logicly (install script, `apt`, `logicly upgrade --version <ver>`, or `logicly agent install` on Windows); if `Permission denied` / `Access is denied`, grant the daemon account read/execute permission on the named file |
| Remote viewer does not connect       | Check reachable host, firewall/port, HTTPS trust, and token (`127.0.0.1` is loopback-only)                                                                                                                                           |
| Certificate rejected                 | Trust the downloaded daemon CA or install a valid site certificate; verify hostname and `NODE_EXTRA_CA_CERTS`                                                                                                                        |
| Agent disconnected                   | On Windows, run `logicly agent status` and check its log, outbound access, token, CA fingerprint, and matching release                                                                                                               |
| Studio/Echo capability unavailable   | Read the reason in **Settings > Engines** or `logicly status` (if Logix Designer SDK Service is stopped, start it as named; otherwise check SDK version, activation, and service account)                                            |
| Studio cannot sign in to FactoryTalk | If running as LocalSystem, switch to [user-session mode](Windows-engine#run-the-engine-in-your-session); if `RxSEC_E_CANT_LOGIN`, check FactoryTalk Security on the Studio host                                                      |
| Scripting not prepared               | Check `logicly scripting status` or **Settings > General**, then click **Repair** or run `logicly scripting prepare`                                                                                                                 |

### Viewer updates stopped

The viewer retries a lost connection after one second. If a run stops updating before its
result arrives, the viewer reconnects to that run automatically. You can leave the tab open.
Live watches resume when the engine reconnects, even if you stay on the same target.
In **Review**, you can still read the current report if updates from outside checks stop.

If the daemon refuses the request permanently or the viewer cannot read an answer, follow the displayed
reason and reload the page after fixing the problem. If prompted, sign in again.

## Workspace and project

| Symptom                           | Check or action                                                                                             |
| --------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| Workspace unavailable             | Restore its drive/path, or remove its registration if no longer needed                                      |
| Command asks for a project        | Run inside its directory or add `--project <name>`                                                          |
| Explode destination is not empty  | Choose a new empty destination; import does not merge into an existing tree                                 |
| Explode refused: already exploded | Use **Replace** in the project menu or `logicly explode --replace` for a newer backup                       |
| Project is not watched yet        | On Linux, close programs holding inotify instances or raise `fs.inotify.max_user_instances`                 |
| No Git comparison                 | Install Git, configure `user.name`/`user.email`, and create an initial commit                               |
| Status bar says **Git unread**    | Hover it or run `logicly status` for the error, then check `git status` in the workspace                    |
| Changes appear clean unexpectedly | Check the Review baseline picker (**Uncommitted changes** hides committed edits)                            |
| Ladder will not draw              | Read the parse error or open **Text** view; resolve any Git conflict markers                                |
| Routine or instruction `Not read` | Source-protected logic; see [Source-protected logic](Browse-a-project#source-protected-logic)               |
| Implode refused: source-protected | Re-export with Dependencies (Logix Designer SDK 2.2+) and run `logicly explode --replace`                   |
| Export/verify/download blocked    | Open Review, fix validation errors, and re-validate                                                         |
| Verification badge is stale       | Tree changed since last verification; run Verify again                                                      |
| No tests in the Tests view        | Check `harness.specs` in `logicly.yaml` (or `tests/specs/` / `specs/`); keep fragments outside spec roots   |
| `harness.yaml is no longer read`  | Run `logicly harness init` to migrate into `logicly.yaml`, then commit `logicly.yaml`                       |
| `harness.project` not built here  | Run the `logicly project sim` command printed; record it in `harness.build` for future clones               |
| Derived project in projects.json  | Run the `logicly project add` or `project sim` command in the warning, then commit `.logicly/projects.json` |
| `logicly.yaml is refused`         | Fix the named line (validation errors cannot be overridden or suppressed)                                   |
| `check` refuses a target          | Start the daemon with `logicly start`, or run `logicly check --skip test`                                   |

## Controller and tests

| Symptom                               | Check or action                                                                                                                                                                                                         |
| ------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `target_unreachable`                  | Check IP, slot, and network path from the target's engine (on Echo, verify the controller exists with `logicly echo list` or create it)                                                                                 |
| `emulator_exited`                     | An Echo controller's emulator has exited. Run `logicly echo start <target>`, then reload or reset what the run needs ([Echo controllers](Echo-controllers))                                                             |
| `identity_mismatch`                   | Confirm the controller is the intended replacement, then run `logicly target repair <name>`                                                                                                                             |
| `write_refused` on hardware           | Arm the target interactively or configure a dedicated bench entry ([Hardware writes](Hardware-writes))                                                                                                                  |
| Echo classified as hardware           | Unknown emulator identities default to hardware for safety; report the `target probe` output                                                                                                                            |
| `write_hold` or `controller_busy`     | Check `logicly status` for active work or an Echo restore finishing after a stopped run/session, and wait for cleanup                                                                                                   |
| `Stopping: waits for ...`             | The `stopping` JSON event names the same wait in `waiting`. See [Holds and stopping](CLI-session#holds-and-stopping).                                                                                                   |
| Wall-clock session models stand still | Prompt says `stopped answering` or `stopped running its logic` (`still` in JSON). See `logicly session list`. Models resume when the controller answers in Run mode within [5 to 30 s](CLI-session#clocks-and-startup). |
| Write reverted after a session gap    | A restart turn rewrites model-owned tags after key turns, power cycles, or network gaps ([Restarts](Python-model-reference#restarts)); write again afterwards or let the model own the tag                              |
| Tag value changes back immediately    | Running ladder is overwriting it; a write is not a force, so drive the buffered input tag                                                                                                                               |
| Live values are stale or unknown      | Check connection and per-tag quality (`unknown` does not mean `false`)                                                                                                                                                  |
| Test is `setup-failed`                | Inspect `require`, the first failed precondition or the link the report names; starting state was not reached                                                                                                           |
| Test is `error`                       | Check the operational cause, tag address, or model traceback before editing assertions                                                                                                                                  |
| Test fails intermittently             | Check start state, loaded tree, poll interval, model overruns, and timing windows ([When Echo runs part](Results-and-history#when-two-runs-on-an-echo-controller-part))                                                 |
| Model refused on hardware             | Plant models require an emulator target                                                                                                                                                                                 |
| Restore or clock cleanup failed       | Check the named controller/snapshot state before starting another run (a failed Echo restore was already retried once)                                                                                                  |
| `echo_held` or `held back`            | Engine is retrying controller recovery every 30 s; if stuck, power-cycle or recreate it in Echo ([After restart](Echo-controllers#after-the-echo-engine-restarts))                                                      |
| History has an unreadable row         | Back up the named journal file before repairing the malformed line                                                                                                                                                      |

### A session ended when the daemon died

Unlike `logicly stop` (which cleanly records every active session as faulted), a daemon crash or kill ends active sessions immediately:

- **Segment & recording:** The active segment is not journaled and any active recording produces no draft (`history list` shows `unfinished` if an earlier segment ended in Reset). Earlier segments keep their records, and the trace remains readable to its last whole tick via `logicly session trace <id>`.
- **Controller cleanup:** Holds drop with the daemon. In lockstep, the controller stays paused until the local engine (or reconnecting remote agent) releases it to PC time and deletes its temporary snapshot (start-state snapshots are never deleted). On the wall clock, written tag values remain in the controller. Start a new session from the start state to resume cleanly.

## Report a problem

Open **Help > Report an issue** or file an issue in [zanotra/logicly-releases](https://github.com/zanotra/logicly-releases/issues) with:

- **Help > About Logicly > Copy details** (versions, OS/arch, Python, and engines).
- The exact command/action, error output, and expected behavior.
- Relevant `logicly status` output and a small generic reproduction (remove tokens and private project details).

[Command reference](Command-reference) · [Results and history](Results-and-history)
