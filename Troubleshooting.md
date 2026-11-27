# Troubleshooting

Start with the command's exact error and the named target, file or engine.
These commands separate installation, daemon and controller problems:

```sh
logicly --version
logicly status
logicly engine
logicly agent list
logicly target probe <target>
```

Run the last command inside the intended workspace.
`engine` diagnoses the local engine; `status` and `agent list` show remote connections.

## Installation and connection

| Symptom                            | Check or action                                                                                                                                                                                                                                                                                                  |
| ---------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `logicly` is not found             | Open a new terminal after installing. Check the platform's PATH instructions in [Install and update](Install-and-update)                                                                                                                                                                                         |
| CLI and daemon versions differ     | Finish active work, stop the old daemon, update both installations and restart. `status` and `stop` work across versions                                                                                                                                                                                         |
| Engine missing                     | Keep `Logicly.Engine` beside the CLI, or correct `LOGICLY_ENGINE`                                                                                                                                                                                                                                                |
| Remote viewer does not connect     | Check reachable host, port/firewall, HTTPS trust and token. The local `127.0.0.1` URL is not a remote address                                                                                                                                                                                                    |
| Certificate rejected               | Trust the downloaded daemon CA or install a valid site certificate. Check hostname and the file named by `NODE_EXTRA_CA_CERTS`                                                                                                                                                                                   |
| Agent disconnected                 | On Windows, run `logicly agent status` and read its log. Check outbound access, enrollment, CA fingerprint and matching release                                                                                                                                                                                  |
| Studio/Echo capability unavailable | Read that capability's reason in Settings > Engines or `logicly status`. A Logix Designer SDK Service that is stopped, disabled or missing is named there with the command that starts it; the capability returns on its own once it runs. Otherwise check installed version, SDK activation and service account |
| Scripting not prepared             | `logicly scripting status` or **Settings > General** says why; **Repair** there, or `logicly scripting prepare`, prepares it again from the kit the installation carries                                                                                                                                         |

## Workspace and project

| Symptom                           | Check or action                                                                                                    |
| --------------------------------- | ------------------------------------------------------------------------------------------------------------------ |
| Workspace unavailable             | Restore its drive/path, or remove its registration if no longer needed                                             |
| Command asks for a project        | Run inside its directory or add `--project <name>`                                                                 |
| Explode destination is not empty  | Choose a new empty destination. Import does not merge into an existing tree                                        |
| Explode refused: already exploded | The file is a newer backup of a registered project. Replace it: **Replace** in its menu, or `--replace`            |
| Project is not watched yet        | The warning names why. On Linux, close programs holding inotify instances or raise `fs.inotify.max_user_instances` |
| No Git comparison                 | Install Git, configure your identity and create a first commit. Read any Git warning from import                   |
| Changes appear clean unexpectedly | Check what the Review page or status bar shows, and the picker's reason. **Uncommitted changes** hides commits     |
| Ladder will not draw              | Read the parse error or open the text view. Resolve Git conflict markers in your editor                            |
| Routine or instruction `Not read` | It is source-protected. See [Source-protected logic](Browse-a-project#source-protected-logic)                      |
| Implode refused: source-protected | Export the project again with Dependencies (Logix Designer SDK 2.2 or later), then `logicly explode --replace` it  |
| Export/verify/download blocked    | Open Review, fix errors and validate again. Read coverage as well as the count                                     |
| Verification badge is stale       | The current tree differs from the verified hash. Verify the edited project again                                   |
| No tests in the Tests view        | Check `harness: specs` in `logicly.yaml`, or `tests/specs/` and `specs/`; keep fragments outside spec roots        |
| `harness.yaml is no longer read`  | Run `logicly harness init` to move it into `logicly.yaml`, then commit `logicly.yaml`                              |
| `logicly.yaml is refused`         | Fix the line each refusal names. A validation error cannot be overridden or suppressed: fix the rung               |
| `check` refuses a target          | Start the daemon with `logicly start`, or check without `--target` and `check.target`                              |

## Controller and tests

| Symptom                            | Check or action                                                                                                                                                                                                                                                       |
| ---------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `target_unreachable`               | Check address, slot and routing from the target's owning engine, not only from the browser computer. Through an engine with Echo, the refusal also says what Echo holds there: no controller (make one with `logicly echo create`) or one that is not answering       |
| `identity_mismatch`                | Confirm which controller answered. Follow the named pairing path only after verifying an intended replacement                                                                                                                                                         |
| `write_refused` on hardware        | A person must arm the correct target or configure the dedicated bench entry                                                                                                                                                                                           |
| Echo classified as hardware        | Read its reported identity. Unknown emulator identities are treated as hardware; report the probe rather than editing target class                                                                                                                                    |
| `write_hold` or controller busy    | Read the active operation in status. Finish or cancel it and wait for cleanup                                                                                                                                                                                         |
| Tag value changes back immediately | Running logic may overwrite it. A write is not a force; drive the program's intended buffered input                                                                                                                                                                   |
| Live values are stale or unknown   | Check connection and per-tag quality. Unknown does not mean false                                                                                                                                                                                                     |
| Test is `setup-failed`             | Read its requirement or first failed precondition; the intended starting state was not established                                                                                                                                                                    |
| Test is `error`                    | Read the operational reason, tag address or model traceback before changing the behavior assertion                                                                                                                                                                    |
| Test fails intermittently          | Check initial state, controller load, sampling interval, model overruns and timing assumptions                                                                                                                                                                        |
| Model refused on hardware          | Models are emulator-only. Use an emulator target for simulated plant response                                                                                                                                                                                         |
| Restore or clock cleanup failed    | Read the named controller and snapshot. Confirm controller state before starting another run. A restore Echo says `failed to restore` was already asked a second time                                                                                                 |
| `echo_held`, or `held back`        | The Echo engine restarted and has not put that controller back yet; it tries every 30 s and serves the rest. Where Echo cannot start it, power-cycle it in Echo, or remove and make it again. See [Echo controllers](Echo-controllers#after-the-echo-engine-restarts) |
| History has an unreadable row      | Inspect the named journal line and retain a copy before repairing it                                                                                                                                                                                                  |

## Report a problem

Choose **Help > Report an issue**, or open an issue in the [public releases repository](https://github.com/zanotra/logicly-releases/issues).
Include:

- Logicly release, operating system and processor architecture: **Help > About Logicly > Copy details** copies the viewer's and the server's releases, the server's build and platform, Python and every engine.
- The action or command, exact error and expected result.
- The relevant engine capability/status result.
- A small generic example or screenshot that reproduces it.

Remove login tokens and private project details from diagnostic material.
You do not need the private source repository to request help.

[Command reference](Command-reference) · [Results and history](Results-and-history)
