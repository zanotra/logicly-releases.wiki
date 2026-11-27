# Connect a Windows engine

Use a Windows engine when Studio, Echo or the controller network is on another computer.
The engine connects out to your existing Logicly daemon. You keep using the same viewer and workspace.

## 1. Prepare Windows

Install the same Logicly release on both computers.
For the operations you need, install and activate:

- Studio 5000 and the Logix Designer SDK for ACD files, verification, conversion, mode changes, uploads and downloads.
- FactoryTalk Logix Echo and its SDK for Echo controller management, snapshots and clock controls.

Use `logicly engine` on Windows to inspect capabilities and their reported reasons.
An installed SDK is not enough if its activation or version is unavailable.

## 2. Enroll the engine

On the daemon computer:

```sh
logicly start --host 0.0.0.0
logicly agent add studio
```

If a local-only daemon is already running, finish its active work and stop it before changing the host.
Allow the Windows computer to reach the daemon's HTTPS port, normally 4680.

`agent add` prints a one-time token and an installation command.
Copy that exact command into an **elevated Windows terminal**.
Use a daemon hostname or address reachable from Windows, not `127.0.0.1`.

The command has this form:

```powershell
logicly agent install --daemon https://192.0.2.20:4680/ --token <token> --ca <fingerprint>
logicly agent status
```

Use the real URL, token and CA fingerprint from enrollment.
The token is private. The service pins the daemon CA using the supplied fingerprint.

## 3. Check the connection

Back on the daemon computer:

```sh
logicly agent list
logicly status
logicly target add echo 192.0.2.10 --via studio
```

**Settings > Engines** shows connected engines and each capability.
Controller operations follow the target's **Via** setting: each goes to the first engine listed
that can do it. They do not fall back to an engine the target does not list.
File operations such as verification select a capable engine, or the one supplied with `--agent`.

## Run the engine in your session

The service runs in session 0, where nobody is signed in, so Studio cannot show it anything.
Run the engine in a signed-in user's session instead when Studio needs that user:

- A FactoryTalk Security logon, which Studio asks for in a window.
- A Studio activation or setting that belongs to that user.

Otherwise keep the service: it runs whether or not anyone is signed in.

In an elevated Windows terminal, signed in as the user who runs Studio:

```powershell
logicly agent install --session
logicly agent status
```

This adds the `LogiclyEngineAgent` scheduled task, which starts the engine when that user signs in, in their session.
The user must be an administrator of the computer.
The engine runs only while the user is signed in; if it stops, the task starts it again within 5 minutes.
A console window for the engine opens in that session. Leave it open.

Add `--account <DOMAIN\user>` to name another user, who must sign in on the computer.
Over an installed service, `--session` moves the engine to the task and keeps the service, set to start only on demand.
To move the engine back to the service, run `logicly agent install --service`, which removes the task.

A scheduled task you made yourself to run the engine is not Logicly's, so an upgrade puts the engine on the service instead.
To move to Logicly's task, end and disable your task, run `logicly agent install --session`, check `logicly agent status`, then delete your task.

## Service account and upgrades

The Windows service is named `LogiclyEngineAgent` and defaults to LocalSystem.
Use `--account` when Studio activation or network access requires another account.
Installation asks for that account's password interactively.

The engine takes its daemon's release from that daemon, whether the service or the task runs it. Beside the daemon, `logicly agent upgrade studio` upgrades it to the daemon's release, and `logicly upgrade --carry studio` upgrades the daemon and then the engine with it.
When the two are on different releases, `logicly agent list` and `logicly status` say which is older and the command that brings them level.

`logicly upgrade` on the Windows computer replaces its CLI and leaves the engine on its release, saying which that is.
To move the engine to the CLI's release from there, once the daemon is on that release, run `logicly agent install` in an elevated Windows terminal.
It stops the engine, which ends any engine operation the daemon has routed through it, puts the new engine in place, and starts it again, under the service or the task, if it was running.
The new engine has 90 seconds to report itself connected; otherwise the previous engine is put back and started, and the command says so.
On reinstall, omitted daemon, token and CA settings are retained.
Run from the `logicly.exe` in the service's own directory (`C:\Program Files\logicly`), a reinstall keeps the engine there and changes only the settings, so a new token or CA needs no other copy of logicly on the computer.

Use `logicly agent status` for the service or task state and log location.
Use `logicly agent uninstall` in an elevated Windows terminal to remove the service and the task.
Use `logicly agent remove studio` beside the daemon to revoke its enrollment.

[Agent commands](CLI-agent) · [Network access](Network-access) · [Studio operations](Studio-operations)
