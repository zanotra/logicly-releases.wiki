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

## Service account and upgrades

The Windows service is named `LogiclyEngineAgent` and defaults to LocalSystem.
Use `--account` when Studio activation or network access requires another account.
Installation asks for that account's password interactively.

The engine takes its daemon's release from that daemon. Beside the daemon, `logicly agent upgrade studio` upgrades it to the daemon's release, and `logicly upgrade --carry studio` upgrades the daemon and then the engine with it.
When the two are on different releases, `logicly agent list` and `logicly status` say which is older and the command that brings them level.

`logicly upgrade` on the Windows computer replaces its CLI and leaves the service on its release, saying which that is.
To move the service to the CLI's release from there, once the daemon is on that release, run `logicly agent install` in an elevated Windows terminal.
It stops the service, which ends any engine operation the daemon has routed through it, reinstalls it with the new engine, and starts it again if it was running.
The new engine has 90 seconds to report itself connected; otherwise the previous engine is put back and started, and the command says so.
On reinstall, omitted daemon, token and CA settings are retained.

Use `logicly agent status` for the service state and log location.
Use `logicly agent uninstall` in an elevated Windows terminal to remove the service.
Use `logicly agent remove studio` beside the daemon to revoke its enrollment.

[Agent commands](CLI-agent) · [Network access](Network-access) · [Studio operations](Studio-operations)
